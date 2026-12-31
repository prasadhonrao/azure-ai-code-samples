"""Minimal Flask MCP server with made-up order data. No authentication: local only.

Run: python 01-generative-ai/04-mcp/02-local/server/server.py
"""

import json

from flask import Flask, abort, jsonify, request
from mcp.types import (
    CallToolRequestParams,
    InitializeRequestParams,
    JSONRPCMessage,
    JSONRPCRequest,
)
from werkzeug.exceptions import BadRequest

app = Flask(__name__)
app.config["TRUSTED_HOSTS"] = ["127.0.0.1", "localhost"]
PROTOCOL_VERSION = "2025-06-18"

# Made-up data and the one tool this server offers.
ORDERS = {
    "GL-1001": {"status": "shipped", "estimated_delivery": "2026-12-28"},
    "GL-1002": {"status": "processing", "estimated_delivery": "not yet available"},
}

ORDER_TOOL = {
    "name": "get_order_status",
    "description": "Look up an order's shipping status and estimated delivery date.",
    "inputSchema": {
        "type": "object",
        "properties": {
            "order_id": {
                "type": "string",
                "minLength": 1,
                "description": "An order ID, for example GL-1001.",
            }
        },
        "required": ["order_id"],
        "additionalProperties": False,
    },
}


@app.before_request
def reject_browser_origins() -> None:
    # Block browser-based requests to this local server.
    if "Origin" in request.headers:
        abort(403, description="Browser origins are not allowed.")


def rpc_error(request_id: str | int | None, code: int, message: str):
    app.logger.warning("MCP error %s: %s", code, message)
    return jsonify(
        jsonrpc="2.0", id=request_id, error={"code": code, "message": message}
    )


# Handles the MCP JSON-RPC messages.
@app.post("/mcp")
def mcp_endpoint():
    if not all(
        content_type in request.accept_mimetypes
        for content_type in ("application/json", "text/event-stream")
    ):
        abort(406, description="Accept must include application/json and text/event-stream.")

    try:
        body = request.get_json()
    except BadRequest:
        return rpc_error(None, -32700, "Invalid JSON"), 400

    try:
        message = JSONRPCMessage.model_validate(body).root
    except ValueError:
        return rpc_error(None, -32600, "Invalid JSON-RPC message"), 400

    if not isinstance(message, JSONRPCRequest):
        return "", 202

    version = request.headers.get("MCP-Protocol-Version")
    if message.method != "initialize" and version not in (
        None,
        "2025-03-26",
        PROTOCOL_VERSION,
    ):
        abort(400, description="Unsupported MCP protocol version.")

    if message.method == "initialize":
        try:
            initialize_params = InitializeRequestParams.model_validate(message.params)
        except ValueError:
            return rpc_error(message.id, -32602, "Invalid initialize parameters")
        result = {
            "protocolVersion": (
                initialize_params.protocolVersion
                if initialize_params.protocolVersion in ("2025-03-26", PROTOCOL_VERSION)
                else PROTOCOL_VERSION
            ),
            "capabilities": {"tools": {"listChanged": False}},
            "serverInfo": {"name": "local-orders", "version": "1.0.0"},
        }
    elif message.method == "ping":
        result = {}
    elif message.method == "tools/list":
        result = {"tools": [ORDER_TOOL]}
    elif message.method == "tools/call":
        try:
            call_params = CallToolRequestParams.model_validate(message.params)
        except ValueError:
            return rpc_error(message.id, -32602, "Invalid tool call parameters")
        if call_params.name != ORDER_TOOL["name"]:
            return rpc_error(message.id, -32602, f"Unknown tool: {call_params.name}")
        arguments = call_params.arguments
        if (
            not isinstance(arguments, dict)
            or set(arguments) != {"order_id"}
            or not isinstance(arguments["order_id"], str)
            or not arguments["order_id"].strip()
        ):
            return rpc_error(message.id, -32602, "Provide one nonempty string: order_id")
        order_id = arguments["order_id"].strip().upper()
        order = ORDERS.get(order_id)
        text = (
            json.dumps({"order_id": order_id, **order})
            if order is not None
            else f"Order {order_id} not found. Sample orders: GL-1001 and GL-1002."
        )
        result = {
            "content": [{"type": "text", "text": text}],
            "isError": order is None,
        }
    else:
        return rpc_error(message.id, -32601, f"Method not found: {message.method}")

    return jsonify(jsonrpc="2.0", id=message.id, result=result)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, debug=False)

"""Minimal Flask MCP server for Zynsys IT support. No authentication: local only.

Run: python 01-generative-ai/04-mcp/02-local/server/server.py
"""

from flask import Flask, abort, jsonify, request
from jsonschema import ValidationError, validate
from mcp.types import (
    CallToolRequestParams,
    InitializeRequestParams,
    JSONRPCMessage,
    JSONRPCRequest,
)
from werkzeug.exceptions import BadRequest

from tools import FUNCTIONS, TOOLS

app = Flask(__name__)
app.config["TRUSTED_HOSTS"] = ["127.0.0.1", "localhost"]
PROTOCOL_VERSION = "2025-06-18"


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
            "serverInfo": {"name": "zynsys-it-support", "version": "1.0.0"},
        }
    elif message.method == "ping":
        result = {}
    elif message.method == "tools/list":
        result = {"tools": TOOLS}
    elif message.method == "tools/call":
        try:
            call_params = CallToolRequestParams.model_validate(message.params)
        except ValueError:
            return rpc_error(message.id, -32602, "Invalid tool call parameters")
        tool = next((tool for tool in TOOLS if tool["name"] == call_params.name), None)
        if tool is None:
            return rpc_error(message.id, -32602, f"Unknown tool: {call_params.name}")
        arguments = call_params.arguments or {}
        try:
            validate(arguments, tool["inputSchema"])
        except ValidationError as error:
            return rpc_error(message.id, -32602, error.message)
        try:
            text, failed = FUNCTIONS[call_params.name](**arguments), False
        except OSError as error:
            # The model sees the error and can tell the user about it.
            text, failed = f"The tool failed: {error}", True
        result = {"content": [{"type": "text", "text": text}], "isError": failed}
    else:
        return rpc_error(message.id, -32601, f"Method not found: {message.method}")

    return jsonify(jsonrpc="2.0", id=message.id, result=result)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, debug=False)

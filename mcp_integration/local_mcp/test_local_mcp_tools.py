import asyncio
import contextlib
import io
import json
import os
import threading
import unittest
from unittest.mock import patch

import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client
from openai import AsyncOpenAI
from werkzeug.serving import make_server

import local_mcp_tools as agent
from server import app

HEADERS = {"Accept": "application/json, text/event-stream"}


class FlaskProtocolTests(unittest.TestCase):
    def test_invalid_tool_calls_return_protocol_errors(self):
        client = app.test_client()
        for name, arguments in (
            ("missing_tool", {"order_id": "GL-1001"}),
            ("get_order_status", {}),
            ("get_order_status", {"order_id": 123}),
            ("get_order_status", {"order_id": "   "}),
            ("get_order_status", {"order_id": "GL-1001", "extra": True}),
        ):
            with self.subTest(name=name, arguments=arguments):
                response = client.post(
                    "/mcp",
                    headers=HEADERS,
                    json={
                        "jsonrpc": "2.0",
                        "id": 1,
                        "method": "tools/call",
                        "params": {"name": name, "arguments": arguments},
                    },
                )
                self.assertEqual(response.json["error"]["code"], -32602)

    def test_local_endpoint_rejects_browser_origins_and_untrusted_hosts(self):
        client = app.test_client()
        message = {"jsonrpc": "2.0", "id": 1, "method": "ping"}
        response = client.post(
            "/mcp",
            headers={**HEADERS, "Origin": "https://example.com"},
            json=message,
        )
        self.assertEqual(response.status_code, 403)
        response = client.post(
            "/mcp", headers={**HEADERS, "Host": "example.com"}, json=message
        )
        self.assertEqual(response.status_code, 400)

    def test_invalid_json_and_unknown_methods_are_explicit_errors(self):
        client = app.test_client()
        response = client.post(
            "/mcp", headers=HEADERS, data="{", content_type="application/json"
        )
        self.assertEqual(response.json["error"]["code"], -32700)
        response = client.post(
            "/mcp",
            headers=HEADERS,
            json={"jsonrpc": "2.0", "id": 2, "method": "missing_method"},
        )
        self.assertEqual(response.json["error"]["code"], -32601)


class LocalIntegrationTests(unittest.IsolatedAsyncioTestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = make_server("127.0.0.1", 0, app, threaded=True)
        cls.url = f"http://127.0.0.1:{cls.server.server_port}/mcp"
        cls.thread = threading.Thread(target=cls.server.serve_forever)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=5)
        if cls.thread.is_alive():
            raise RuntimeError("The test MCP server did not stop.")

    async def test_sdk_discovers_and_calls_flask_tool(self):
        async with streamable_http_client(self.url) as (read, write, _):
            async with ClientSession(read, write) as session:
                await session.initialize()
                discovered = await session.list_tools()
                self.assertEqual([tool.name for tool in discovered.tools], ["get_order_status"])
                result = await session.call_tool(
                    "get_order_status", {"order_id": " gl-1001 "}
                )
                self.assertFalse(result.isError)
                self.assertEqual(json.loads(result.content[0].text)["status"], "shipped")
                result = await session.call_tool(
                    "get_order_status", {"order_id": "GL-9999"}
                )
                self.assertTrue(result.isError)
                self.assertIn("not found", result.content[0].text)

    async def test_interactive_agent_bridges_multiple_calls_and_followups(self):
        requests = []

        def handler(request):
            requests.append(json.loads(request.content))
            turn = len(requests)
            if turn in (1, 2, 4):
                order_id = "GL-9999" if turn == 4 else f"GL-100{turn}"
                output = [{
                    "type": "function_call",
                    "id": f"fc_{turn}",
                    "call_id": f"call_{turn}",
                    "name": "get_order_status",
                    "arguments": json.dumps({"order_id": order_id}),
                }]
            else:
                output = [{
                    "type": "message",
                    "id": f"msg_{turn}",
                    "role": "assistant",
                    "status": "completed",
                    "content": [{
                        "type": "output_text",
                        "text": "Orders compared." if turn == 3 else "Order not found.",
                        "annotations": [],
                    }],
                }]
            return httpx.Response(200, json={
                "id": f"resp_{turn}",
                "object": "response",
                "created_at": 0,
                "model": "sample-model",
                "status": "completed",
                "output": output,
                "parallel_tool_calls": True,
                "tool_choice": "auto",
                "tools": [],
            })

        async def token():
            return "offline-test"

        client = AsyncOpenAI(
            api_key=token,
            base_url="https://example.invalid/openai/v1/",
            http_client=httpx.AsyncClient(transport=httpx.MockTransport(handler)),
        )
        captured = io.StringIO()
        with (
            patch.dict(os.environ, {
                "FOUNDRY_OPENAI_ENDPOINT": "https://example.invalid/openai/v1/",
                "MODEL_DEPLOYMENT_NAME": "sample-model",
            }),
            patch.object(agent, "load_dotenv"),
            patch.object(agent, "MCP_SERVER_URL", self.url),
            patch.object(agent, "AsyncOpenAI", return_value=client),
            patch.object(agent, "get_bearer_token_provider", return_value=token),
            patch("builtins.input", side_effect=[
                "Compare GL-1001 and GL-1002", "What about GL-9999?", "exit"
            ]),
            contextlib.redirect_stdout(captured),
        ):
            await asyncio.wait_for(agent.main(), timeout=20)

        self.assertEqual(len(requests), 5)
        self.assertEqual(
            [request["previous_response_id"] for request in requests],
            [None, "resp_1", "resp_2", "resp_3", "resp_4"],
        )
        self.assertEqual(requests[0]["tools"][0]["name"], "get_order_status")
        for index, expected_status in ((1, "shipped"), (2, "processing")):
            tool_output = json.loads(requests[index]["input"][0]["output"])
            order = json.loads(tool_output["content"][0]["text"])
            self.assertEqual(order["status"], expected_status)
        error_output = json.loads(requests[4]["input"][0]["output"])
        self.assertTrue(error_output["isError"])
        self.assertIn("MCP error:", captured.getvalue())
        self.assertIn("Answer:\nOrder not found.", captured.getvalue())


if __name__ == "__main__":
    unittest.main()

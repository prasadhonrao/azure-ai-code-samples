"""
Let a model use tools from a local Flask MCP server through a Python MCP client.

See this folder's README for setup and usage.
"""

import asyncio
import json
import os
import sys

from azure.identity.aio import DefaultAzureCredential, get_bearer_token_provider
from dotenv import load_dotenv
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client
from openai import AsyncOpenAI
from openai.types.responses import ResponseInputParam, ToolParam

TOKEN_SCOPE = "https://cognitiveservices.azure.com/.default"
MCP_SERVER_URL = "http://127.0.0.1:8000/mcp"
INSTRUCTIONS = (
    "You are an order support assistant. Use get_order_status for order facts; "
    "do not invent order data. If a tool reports an error, explain it to the user."
)


async def answer_question(
    client: AsyncOpenAI,
    session: ClientSession,
    deployment: str,
    tools: list[ToolParam],
    question: str,
    previous_id: str | None,
) -> str:
    model_input: str | ResponseInputParam = question
    allowed_names = {tool["name"] for tool in tools if tool["type"] == "function"}
    for _ in range(10):
        response = await client.responses.create(
            model=deployment,
            instructions=INSTRUCTIONS,
            input=model_input,
            tools=tools,
            previous_response_id=previous_id,
        )
        if response.status != "completed":
            raise RuntimeError(
                f"Response did not complete: {response.status} "
                f"({response.error or response.incomplete_details})"
            )

        calls = [item for item in response.output if item.type == "function_call"]
        if not calls:
            if not response.output_text:
                raise RuntimeError("The response did not contain an answer.")
            print(f"\nAnswer:\n{response.output_text}")
            return response.id

        results: ResponseInputParam = []
        for call in calls:
            if call.name not in allowed_names:
                raise RuntimeError(f"The model requested an unadvertised tool: {call.name}")
            print(f"MCP call: {call.name}({call.arguments})")
            arguments = json.loads(call.arguments)
            if not isinstance(arguments, dict):
                raise ValueError("Tool arguments must be a JSON object.")
            result = await session.call_tool(call.name, arguments)
            output = result.model_dump_json(by_alias=True, exclude_none=True)
            print(f"MCP {'error' if result.isError else 'result'}: {output}")
            results.append(
                {
                    "type": "function_call_output",
                    "call_id": call.call_id,
                    "output": output,
                }
            )

        model_input = results
        previous_id = response.id

    raise RuntimeError("The model exceeded 10 rounds of tool use for one question.")


async def main() -> None:
    load_dotenv()
    endpoint = os.getenv("FOUNDRY_OPENAI_ENDPOINT")
    deployment = os.getenv("MODEL_DEPLOYMENT_NAME")
    if not endpoint or not deployment:
        sys.exit(
            "Missing configuration. Set FOUNDRY_OPENAI_ENDPOINT and "
            "MODEL_DEPLOYMENT_NAME in .env or your environment."
        )

    async with streamable_http_client(MCP_SERVER_URL) as (read, write, _):
        async with ClientSession(read, write) as session:
            await session.initialize()
            discovered = await session.list_tools()
            tools: list[ToolParam] = [
                {
                    "type": "function",
                    "name": tool.name,
                    "description": tool.description or "",
                    "parameters": tool.inputSchema,
                    "strict": False,
                }
                for tool in discovered.tools
            ]
            if not tools:
                raise RuntimeError("The local MCP server did not advertise any tools.")

            print(f"Connected to local MCP server: {MCP_SERVER_URL}")
            print("Ask about sample orders GL-1001 and GL-1002.")
            print("Type 'quit' or 'exit', or press Enter on an empty line to stop.")

            async with DefaultAzureCredential() as credential:
                token_provider = get_bearer_token_provider(credential, TOKEN_SCOPE)
                async with AsyncOpenAI(
                    api_key=token_provider, base_url=endpoint
                ) as client:
                    previous_id = None
                    while True:
                        try:
                            question = (await asyncio.to_thread(input, "\n> ")).strip()
                        except EOFError:
                            break
                        if question.lower() in ("", "quit", "exit"):
                            break
                        previous_id = await answer_question(
                            client, session, deployment, tools, question, previous_id
                        )


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print()

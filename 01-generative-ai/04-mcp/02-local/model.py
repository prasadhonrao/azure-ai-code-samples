"""Bridge a model to the tools of a local MCP server (Azure can't reach localhost).

Run, in two terminals:
    python 01-generative-ai/04-mcp/02-local/server/server.py
    python 01-generative-ai/04-mcp/02-local/model.py
"""

import asyncio
import json
import os

from azure.identity.aio import DefaultAzureCredential, get_bearer_token_provider
from dotenv import load_dotenv
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client
from openai import AsyncOpenAI, omit

load_dotenv()

azure_openai_endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
model_deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]
api_key = os.environ.get("API_KEY")
instructions = (
    "You are an IT support assistant for Zynsys, an IT company."
    " Use your tools to answer, and say so if they don't have the answer."
)


async def chat(client: AsyncOpenAI) -> None:
    async with (
        streamable_http_client("http://127.0.0.1:8000/mcp") as (read, write, _),
        ClientSession(read, write) as session,
    ):
        await session.initialize()
        # Describe the server's tools to the model as functions.
        tools = [
            {
                "type": "function",
                "name": tool.name,
                "description": tool.description or "",
                "parameters": tool.inputSchema,
                "strict": False,
            }
            for tool in (await session.list_tools()).tools
        ]

        # Chat until the user types 'exit'.
        previous_response_id = omit
        print("Tools found:", ", ".join(tool['name'] for tool in tools))
        print(
            "Try: What's happening with ticket INC-1001, and how do I fix my VPN?"
            " (type 'exit' to quit)"
        )
        # input() runs in a thread so the MCP session stays responsive.
        while (prompt := (await asyncio.to_thread(input, "\nYou: ")).strip()).lower() != "exit":
            if not prompt:
                continue

            # 1. Send the question with the server's tools.
            response = await client.responses.create(
                model=model_deployment_name,
                instructions=instructions,
                input=prompt,
                tools=tools,
                previous_response_id=previous_response_id,
            )

            # 2. While the model asks for tools, run them on the MCP server.
            while calls := [i for i in response.output if i.type == "function_call"]:
                results = []
                for item in calls:
                    print(f"MCP call: {item.name}({item.arguments})")
                    result = await session.call_tool(item.name, json.loads(item.arguments))
                    results.append(
                        {
                            "type": "function_call_output",
                            "call_id": item.call_id,
                            "output": result.content[0].text,
                        }
                    )
                response = await client.responses.create(
                    model=model_deployment_name,
                    instructions=instructions,
                    input=results,
                    tools=tools,
                    previous_response_id=response.id,
                )

            # 3. Print the final answer.
            previous_response_id = response.id
            print(response.output_text)


async def main() -> None:
    async with DefaultAzureCredential() as credential:
        # Use the API key if set, otherwise Entra ID.
        token_provider = get_bearer_token_provider(
            credential, "https://ai.azure.com/.default"
        )
        async with AsyncOpenAI(
            base_url=azure_openai_endpoint, api_key=api_key or token_provider
        ) as client:
            await chat(client)


asyncio.run(main())

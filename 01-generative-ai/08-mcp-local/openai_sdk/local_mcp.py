"""Bridge a model to the tools of a local MCP server (Azure can't reach localhost).

Run, in two terminals:
    python 01-generative-ai/08-mcp-local/server/server.py
    python 01-generative-ai/08-mcp-local/openai_sdk/local_mcp.py
"""

import asyncio
import json
import logging
import os

from azure.core.exceptions import ClientAuthenticationError
from azure.identity.aio import DefaultAzureCredential, get_bearer_token_provider
from dotenv import load_dotenv
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client
from openai import AsyncOpenAI, OpenAIError

load_dotenv()

# Log which credential DefaultAzureCredential uses.
logging.basicConfig()
logging.getLogger("azure.identity").setLevel(logging.INFO)

foundry_openai_endpoint = os.environ["FOUNDRY_OPENAI_ENDPOINT"]
model_deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]
foundry_api_key = os.environ.get("FOUNDRY_API_KEY")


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
        previous_response_id = None
        print("Try: Where is order GL-1001? (type 'exit' to quit)")
        # input() runs in a thread so the MCP session stays responsive.
        while (prompt := (await asyncio.to_thread(input, "\nYou: ")).strip()).lower() != "exit":
            if not prompt:
                continue

            # 1. Send the question with the server's tools.
            response = await client.responses.create(
                model=model_deployment_name,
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
                    input=results,
                    tools=tools,
                    previous_response_id=response.id,
                )

            # 3. Print the final answer.
            previous_response_id = response.id
            print(response.output_text)


async def main() -> None:
    if foundry_api_key:
        print("Using API key authentication.")
        async with AsyncOpenAI(base_url=foundry_openai_endpoint, api_key=foundry_api_key) as client:
            try:
                # List models so an invalid key fails before the chat starts.
                await client.models.list()
            except OpenAIError as error:
                raise SystemExit(f"API key check failed: {error}")
            await chat(client)
    else:
        print("Using Entra ID authentication.")
        async with DefaultAzureCredential() as credential:
            token_provider = get_bearer_token_provider(
                credential, "https://ai.azure.com/.default"
            )
            try:
                # Fetch a token now so sign-in errors appear before the chat starts.
                await token_provider()
            except ClientAuthenticationError:
                raise SystemExit("Entra ID sign-in failed. Run 'az login' and try again.")
            async with AsyncOpenAI(base_url=foundry_openai_endpoint, api_key=token_provider) as client:
                await chat(client)


asyncio.run(main())

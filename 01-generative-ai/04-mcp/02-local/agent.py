"""Bridge an agent to the tools of a local MCP server (Azure can't reach localhost).

Run, in two terminals:
    python 01-generative-ai/04-mcp/02-local/server/server.py
    python 01-generative-ai/04-mcp/02-local/agent.py
"""

import asyncio
import json
import os

from azure.ai.projects.aio import AIProjectClient
from azure.ai.projects.models import FunctionTool, PromptAgentDefinition
from azure.identity.aio import DefaultAzureCredential
from dotenv import load_dotenv
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client
from openai import omit

load_dotenv()

project_endpoint = os.environ["PROJECT_ENDPOINT"]
model_deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]
foundry_agent_name = os.environ["FOUNDRY_AGENT_NAME"]


async def main() -> None:
    async with streamable_http_client("http://127.0.0.1:8000/mcp") as (read, write, _):
        async with ClientSession(read, write) as session:
            await session.initialize()
            # The server's tools are saved in the agent as functions.
            tools = [
                FunctionTool(
                    name=tool.name,
                    description=tool.description or "",
                    parameters=tool.inputSchema,
                    strict=False,
                )
                for tool in (await session.list_tools()).tools
            ]

            async with DefaultAzureCredential() as credential:
                # Create the AIProjectClient to interact with the Foundry project.
                async with AIProjectClient(
                    endpoint=project_endpoint,
                    credential=credential,
                    allow_preview=True,
                ) as project:
                    agent = await project.agents.create_version(
                        agent_name=foundry_agent_name,
                        definition=PromptAgentDefinition(
                            model=model_deployment_name,
                            instructions=(
                                "You are an IT support assistant for Zynsys, an IT company."
                                " Use your tools to answer, and say so if they don't have the answer."
                            ),
                            tools=tools,
                        ),
                    )
                    async with project.get_openai_client(agent_name=agent.name) as client:
                        # Chat until the user types 'exit'.
                        previous_response_id = omit
                        print("Tools found:", ", ".join(tool.name for tool in tools))
                        print(
                            "Try: What's happening with ticket INC-1001, and how do I fix my VPN?"
                            " (type 'exit' to quit)"
                        )
                        # input() runs in a thread so the MCP session stays responsive.
                        while (prompt := (await asyncio.to_thread(input, "\nYou: ")).strip()).lower() != "exit":
                            if not prompt:
                                continue

                            # 1. Send the question.
                            response = await client.responses.create(
                                input=prompt,
                                previous_response_id=previous_response_id,
                            )

                            # 2. While the agent asks for tools, run them on the MCP server.
                            while calls := [i for i in response.output if i.type == "function_call"]:
                                results = []
                                for item in calls:
                                    print(f"MCP call: {item.name}({item.arguments})")
                                    result = await session.call_tool(
                                        item.name, json.loads(item.arguments)
                                    )
                                    results.append(
                                        {
                                            "type": "function_call_output",
                                            "call_id": item.call_id,
                                            "output": result.content[0].text,
                                        }
                                    )
                                response = await client.responses.create(
                                    input=results, previous_response_id=response.id
                                )

                            # 3. Print the final answer.
                            previous_response_id = response.id
                            print(response.output_text)


asyncio.run(main())

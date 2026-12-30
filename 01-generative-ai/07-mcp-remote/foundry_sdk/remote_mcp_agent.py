"""An agent that uses the public Microsoft Learn MCP server.

Azure runs the tool calls. Don't send secrets: they can reach the server.

Run: python 01-generative-ai/07-mcp-remote/foundry_sdk/remote_mcp_agent.py
"""

import logging
import os

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import MCPTool, PromptAgentDefinition
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv

load_dotenv()

# Log which credential DefaultAzureCredential uses.
logging.basicConfig()
logging.getLogger("azure.identity").setLevel(logging.INFO)

foundry_project_endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"]
model_deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]
foundry_agent_name = os.environ["FOUNDRY_AGENT_NAME"]

# Create the AIProjectClient to interact with the Foundry project.
project = AIProjectClient(
    endpoint=foundry_project_endpoint,
    credential=DefaultAzureCredential(),
    allow_preview=True,
)

# Save an agent with the remote MCP server as a tool.
agent = project.agents.create_version(
    agent_name=foundry_agent_name,
    definition=PromptAgentDefinition(
        model=model_deployment_name,
        instructions="Use Microsoft Learn documentation and include source links.",
        tools=[
            MCPTool(
                server_label="microsoft_learn",
                server_url="https://learn.microsoft.com/api/mcp",
                allowed_tools=["microsoft_docs_search", "microsoft_docs_fetch"],
                # Only auto-approve servers you trust.
                require_approval="never",
            )
        ],
    ),
)

client = project.get_openai_client(agent_name=agent.name)

# Chat until the user types 'exit'. The response ID carries the conversation.
previous_response_id = None
print("Try: How do Azure Functions managed identities work? (type 'exit' to quit)")
while (prompt := input("\nYou: ").strip()).lower() != "exit":
    if not prompt:
        continue
    response = client.responses.create(
        input=prompt, previous_response_id=previous_response_id
    )
    previous_response_id = response.id
    print(response.output_text)

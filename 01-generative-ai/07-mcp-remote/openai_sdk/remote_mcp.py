"""Answer questions using the public Microsoft Learn MCP server.

Azure runs the tool calls. Don't send secrets: they can reach the server.

Run: python 01-generative-ai/07-mcp-remote/openai_sdk/remote_mcp.py
"""

import os

from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

azure_openai_endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
model_deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]
api_key = os.environ.get("API_KEY")

# Use the API key if set, otherwise Entra ID.
token_provider = get_bearer_token_provider(
    DefaultAzureCredential(), "https://ai.azure.com/.default"
)
client = OpenAI(base_url=azure_openai_endpoint, api_key=api_key or token_provider)

# Azure connects to the MCP server and runs its tools.
tools = [
    {
        "type": "mcp",
        "server_label": "microsoft_learn",
        "server_url": "https://learn.microsoft.com/api/mcp",
        "allowed_tools": ["microsoft_docs_search", "microsoft_docs_fetch"],
        # Only auto-approve servers you trust.
        "require_approval": "never",
    }
]

# Chat until the user types 'exit'. The response ID carries the conversation.
previous_response_id = None
print(
    "Try: How do Azure Functions managed identities work? Include source links."
    " (type 'exit' to quit)"
)
while (prompt := input("\nYou: ").strip()).lower() != "exit":
    if not prompt:
        continue
    response = client.responses.create(
        model=model_deployment_name,
        input=prompt,
        tools=tools,
        previous_response_id=previous_response_id,
    )
    previous_response_id = response.id
    print(response.output_text)

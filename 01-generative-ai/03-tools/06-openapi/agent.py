"""An agent that calls a public REST API, described by an OpenAPI file.

Run: python 01-generative-ai/03-tools/06-openapi/agent.py
"""

import json
import os
from pathlib import Path

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import (
    OpenApiFunctionDefinition,
    OpenApiProjectConnectionAuthDetails,
    OpenApiProjectConnectionSecurityScheme,
    OpenApiTool,
    PromptAgentDefinition,
)
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv
from openai import omit

load_dotenv()

project_endpoint = os.environ["PROJECT_ENDPOINT"]
model_deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]
foundry_agent_name = os.environ["FOUNDRY_AGENT_NAME"]
openapi_connection_name = os.environ["OPENAPI_CONNECTION_NAME"]

# Create the AIProjectClient to interact with the Foundry project.
project = AIProjectClient(
    endpoint=project_endpoint,
    credential=DefaultAzureCredential(),
    allow_preview=True,
)

# The connection says how to sign in to the API. This API needs no sign-in.
connection = project.connections.get(openapi_connection_name)

# The OpenAPI file describes the API's address, operations and parameters.
spec = json.loads(
    (Path(__file__).parent / "product_lifecycle.json").read_text(encoding="utf-8")
)

# Save an agent that can call the API (or add a new version).
agent = project.agents.create_version(
    agent_name=foundry_agent_name,
    definition=PromptAgentDefinition(
        model=model_deployment_name,
        instructions=(
            "You are an IT support assistant for Zynsys, an IT company."
            " Look up support end dates with the product lifecycle API."
        ),
        tools=[
            OpenApiTool(
                openapi=OpenApiFunctionDefinition(
                    name="product_lifecycle",
                    description="Look up when software versions stop being supported.",
                    spec=spec,
                    auth=OpenApiProjectConnectionAuthDetails(
                        security_scheme=OpenApiProjectConnectionSecurityScheme(
                            project_connection_id=connection.id
                        )
                    ),
                )
            )
        ],
    ),
)

client = project.get_openai_client(agent_name=agent.name)

# Chat until the user types 'exit'. The response ID carries the conversation.
previous_response_id = omit
print("Try: When does support end for Windows Server 2016? (type 'exit' to quit)")
while (prompt := input("\nYou: ").strip()).lower() != "exit":
    if not prompt:
        continue
    response = client.responses.create(
        input=prompt, previous_response_id=previous_response_id
    )
    previous_response_id = response.id
    print(response.output_text)

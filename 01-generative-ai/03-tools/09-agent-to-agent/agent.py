"""An agent that asks the Zynsys security agent for help, using the A2A protocol.

Run create_security_agent.py first.

Run: python 01-generative-ai/03-tools/09-agent-to-agent/agent.py
"""

import os

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import (
    A2AProtocolVersion,
    A2ATool,
    PromptAgentDefinition,
)
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv
from openai import omit

load_dotenv()

project_endpoint = os.environ["PROJECT_ENDPOINT"]
model_deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]
foundry_agent_name = os.environ["FOUNDRY_AGENT_NAME"]
a2a_connection_name = os.environ["A2A_CONNECTION_NAME"]

# Create the AIProjectClient to interact with the Foundry project.
project = AIProjectClient(
    endpoint=project_endpoint,
    credential=DefaultAzureCredential(),
    allow_preview=True,
)

# The project connection holds the security agent's address and sign-in method.
connection = project.connections.get(a2a_connection_name)

# Save an agent that can call the security agent (or add a new version).
agent = project.agents.create_version(
    agent_name=foundry_agent_name,
    definition=PromptAgentDefinition(
        model=model_deployment_name,
        instructions=(
            "You are an IT support assistant for Zynsys, an IT company."
            " Ask the security agent about anything related to security."
        ),
        tools=[
            A2ATool(
                a2a_version=A2AProtocolVersion.V1_0,
                project_connection_id=connection.id,
            )
        ],
    ),
)

client = project.get_openai_client(agent_name=agent.name)

# Chat until the user types 'exit'. The response ID carries the conversation.
previous_response_id = omit
print("Try: I clicked a link in a strange email. What now? (type 'exit' to quit)")
while (prompt := input("\nYou: ").strip()).lower() != "exit":
    if not prompt:
        continue
    response = client.responses.create(
        input=prompt, previous_response_id=previous_response_id
    )
    previous_response_id = response.id
    print(response.output_text)

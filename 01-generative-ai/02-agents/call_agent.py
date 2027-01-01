"""Chat with an agent that already exists in your Foundry project.

Run: python 01-generative-ai/02-agents/call_agent.py
"""

import os

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv
from openai import omit

load_dotenv()

project_endpoint = os.environ["PROJECT_ENDPOINT"]
foundry_agent_name = os.environ["FOUNDRY_AGENT_NAME"]

# Create the AIProjectClient to interact with the Foundry project.
project = AIProjectClient(
    endpoint=project_endpoint,
    credential=DefaultAzureCredential(),
    allow_preview=True,
)

# Fails here, before the chat starts, if the agent doesn't exist.
agent = project.agents.get(agent_name=foundry_agent_name)
print(f"Connected to agent '{agent.name}'.")

# get_openai_client doesn't validate that the agent exists.
client = project.get_openai_client(agent_name=agent.name)

# Chat until the user types 'exit'. The response ID carries the conversation.
previous_response_id = omit
print("Try: How do I reset my password? (type 'exit' to quit)")
while (prompt := input("\nYou: ").strip()).lower() != "exit":
    if not prompt:
        continue
    # No model or instructions: the agent supplies both.
    response = client.responses.create(
        input=prompt, previous_response_id=previous_response_id
    )
    previous_response_id = response.id
    print(response.output_text)

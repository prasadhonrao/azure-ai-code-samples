"""An agent with the code interpreter tool. Billed beyond token usage.

Run: python 01-generative-ai/03-tools-code-interpreter/foundry_sdk/code_interpreter_agent.py
"""

import logging
import os

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import (
    AutoCodeInterpreterToolParam,
    CodeInterpreterTool,
    PromptAgentDefinition,
)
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

# Save an agent with the code interpreter tool (or add a new version).
agent = project.agents.create_version(
    agent_name=foundry_agent_name,
    definition=PromptAgentDefinition(
        model=model_deployment_name,
        instructions="Use Python for calculations.",
        tools=[CodeInterpreterTool(container=AutoCodeInterpreterToolParam())],
    ),
)

client = project.get_openai_client(agent_name=agent.name)

# Chat until the user types 'exit'. The response ID carries the conversation.
previous_response_id = None
print(
    "Try: Find the mean and median of [12, 19, 23, 25, 30, 42, 55]."
    " (type 'exit' to quit)"
)
while (prompt := input("\nYou: ").strip()).lower() != "exit":
    if not prompt:
        continue
    # The tool is saved in the agent, so the request only sends the prompt.
    response = client.responses.create(
        input=prompt, previous_response_id=previous_response_id
    )
    previous_response_id = response.id

    # Show the code the agent ran, then its answer.
    for item in response.output:
        if item.type == "code_interpreter_call":
            print(f"Generated Python:\n{item.code}\n")
    print(response.output_text)

"""An agent with the code interpreter tool. Billed beyond token usage.

Run: python 01-generative-ai/03-tools/01-code-interpreter/agent.py
"""

import os

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import (
    AutoCodeInterpreterToolParam,
    CodeInterpreterTool,
    PromptAgentDefinition,
)
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv
from openai import omit

load_dotenv()

project_endpoint = os.environ["PROJECT_ENDPOINT"]
model_deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]
foundry_agent_name = os.environ["FOUNDRY_AGENT_NAME"]

# Create the AIProjectClient to interact with the Foundry project.
project = AIProjectClient(
    endpoint=project_endpoint,
    credential=DefaultAzureCredential(),
    allow_preview=True,
)

# Save an agent with the code interpreter tool (or add a new version).
agent = project.agents.create_version(
    agent_name=foundry_agent_name,
    definition=PromptAgentDefinition(
        model=model_deployment_name,
        instructions=(
            "You are an IT support assistant for Zynsys, an IT company."
            " Use Python for calculations."
        ),
        tools=[CodeInterpreterTool(container=AutoCodeInterpreterToolParam())],
    ),
)

client = project.get_openai_client(agent_name=agent.name)

# Chat until the user types 'exit'. The response ID carries the conversation.
previous_response_id = omit
print(
    "Try: These are ticket resolution times in hours: [12, 19, 23, 25, 30, 42, 55]."
    " Find the mean and median. (type 'exit' to quit)"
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

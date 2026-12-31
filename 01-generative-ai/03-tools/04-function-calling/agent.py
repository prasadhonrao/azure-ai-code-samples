"""An agent asks for a function and this script runs it.

Run: python 01-generative-ai/03-tools/04-function-calling/agent.py
"""

import json
import os

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import FunctionTool, PromptAgentDefinition
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv
from openai import omit

load_dotenv()

project_endpoint = os.environ["PROJECT_ENDPOINT"]
model_deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]
foundry_agent_name = os.environ["FOUNDRY_AGENT_NAME"]


# The function your code runs.
def get_ticket_status(ticket_id: str) -> str:
    tickets = {
        "INC-1001": "in progress, assigned to the network team",
        "INC-1002": "resolved, waiting for you to confirm",
    }
    return tickets.get(ticket_id, "ticket not found")


# The description of the function that the model sees.
ticket_tool = FunctionTool(
    name="get_ticket_status",
    description="Look up the status of a support ticket by its ticket ID.",
    parameters={
        "type": "object",
        "properties": {"ticket_id": {"type": "string"}},
        "required": ["ticket_id"],
        "additionalProperties": False,
    },
    strict=True,
)

# Create the AIProjectClient to interact with the Foundry project.
project = AIProjectClient(
    endpoint=project_endpoint,
    credential=DefaultAzureCredential(),
    allow_preview=True,
)

# Save an agent with the function in its definition.
agent = project.agents.create_version(
    agent_name=foundry_agent_name,
    definition=PromptAgentDefinition(
        model=model_deployment_name,
        instructions=(
            "You are an IT support assistant for Zynsys, an IT company."
            " Use get_ticket_status to answer questions about tickets."
        ),
        tools=[ticket_tool],
    ),
)
client = project.get_openai_client(agent_name=agent.name)

# Chat until the user types 'exit'. The response ID carries the conversation.
previous_response_id = omit
print("Try: What's happening with ticket INC-1001? (type 'exit' to quit)")
while (prompt := input("\nYou: ").strip()).lower() != "exit":
    if not prompt:
        continue

    # 1. Send the question.
    response = client.responses.create(
        input=prompt, previous_response_id=previous_response_id
    )

    # 2. While the agent asks for functions, run them and send back the results.
    while calls := [item for item in response.output if item.type == "function_call"]:
        results = [
            {
                "type": "function_call_output",
                "call_id": item.call_id,
                "output": get_ticket_status(**json.loads(item.arguments)),
            }
            for item in calls
        ]
        response = client.responses.create(
            input=results, previous_response_id=response.id
        )

    # 3. Print the final answer.
    previous_response_id = response.id
    print(response.output_text)

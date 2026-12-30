"""An agent asks for a function and this script runs it.

Run: python 01-generative-ai/06-tools-function-calling/foundry_sdk/function_calling_agent.py
"""

import json
import logging
import os

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import FunctionTool, PromptAgentDefinition
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv

load_dotenv()

# Log which credential DefaultAzureCredential uses.
logging.basicConfig()
logging.getLogger("azure.identity").setLevel(logging.INFO)

foundry_project_endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"]
model_deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]
foundry_agent_name = os.environ["FOUNDRY_AGENT_NAME"]


# The function your code runs.
def get_order_status(order_id: str) -> str:
    orders = {"GL-1001": "shipped, arriving 2026-12-28", "GL-1002": "processing"}
    return orders.get(order_id, "order not found")


# The description of the function that the model sees.
order_tool = FunctionTool(
    name="get_order_status",
    description="Look up the shipping status of an order by its order ID.",
    parameters={
        "type": "object",
        "properties": {"order_id": {"type": "string"}},
        "required": ["order_id"],
        "additionalProperties": False,
    },
    strict=True,
)

# Create the AIProjectClient to interact with the Foundry project.
project = AIProjectClient(
    endpoint=foundry_project_endpoint,
    credential=DefaultAzureCredential(),
    allow_preview=True,
)

# Save an agent with the function in its definition.
agent = project.agents.create_version(
    agent_name=foundry_agent_name,
    definition=PromptAgentDefinition(
        model=model_deployment_name,
        instructions="Use get_order_status to answer questions about orders.",
        tools=[order_tool],
    ),
)
client = project.get_openai_client(agent_name=agent.name)

# Chat until the user types 'exit'. The response ID carries the conversation.
previous_response_id = None
print("Try: Where is order GL-1001? (type 'exit' to quit)")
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
                "output": get_order_status(**json.loads(item.arguments)),
            }
            for item in calls
        ]
        response = client.responses.create(
            input=results, previous_response_id=response.id
        )

    # 3. Print the final answer.
    previous_response_id = response.id
    print(response.output_text)

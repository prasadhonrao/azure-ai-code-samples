"""Function calling: the model asks for a function and this script runs it.

Run: python 01-generative-ai/03-tools/04-function-calling/model.py
"""

import json
import os

from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from dotenv import load_dotenv
from openai import OpenAI, omit

load_dotenv()

azure_openai_endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
model_deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]
api_key = os.environ.get("API_KEY")
instructions = (
    "You are an IT support assistant for Zynsys, an IT company."
    " Use get_ticket_status to answer questions about tickets."
)


# The function your code runs.
def get_ticket_status(ticket_id: str) -> str:
    tickets = {
        "INC-1001": "in progress, assigned to the network team",
        "INC-1002": "resolved, waiting for you to confirm",
    }
    return tickets.get(ticket_id, "ticket not found")


# The description of the function that the model sees.
tools = [
    {
        "type": "function",
        "name": "get_ticket_status",
        "description": "Look up the status of a support ticket by its ticket ID.",
        "parameters": {
            "type": "object",
            "properties": {"ticket_id": {"type": "string"}},
            "required": ["ticket_id"],
            "additionalProperties": False,
        },
        "strict": True,
    }
]

# Use the API key if set, otherwise Entra ID.
token_provider = get_bearer_token_provider(
    DefaultAzureCredential(), "https://ai.azure.com/.default"
)
client = OpenAI(base_url=azure_openai_endpoint, api_key=api_key or token_provider)

# Chat until the user types 'exit'. The response ID carries the conversation.
previous_response_id = omit
print("Try: What's happening with ticket INC-1001? (type 'exit' to quit)")
while (prompt := input("\nYou: ").strip()).lower() != "exit":
    if not prompt:
        continue

    # 1. Send the question.
    response = client.responses.create(
        model=model_deployment_name,
        instructions=instructions,
        input=prompt,
        tools=tools,
        previous_response_id=previous_response_id,
    )

    # 2. While the model asks for functions, run them and send back the results.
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
            model=model_deployment_name,
            instructions=instructions,
            input=results,
            tools=tools,
            previous_response_id=response.id,
        )

    # 3. Print the final answer.
    previous_response_id = response.id
    print(response.output_text)

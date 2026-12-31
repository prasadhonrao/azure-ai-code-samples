"""Function calling: the model asks for a function and this script runs it.

Run: python 01-generative-ai/06-tools-function-calling/openai_sdk/function_calling.py
"""

import json
import os

from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

azure_openai_endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
model_deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]
api_key = os.environ.get("API_KEY")


# The function your code runs.
def get_order_status(order_id: str) -> str:
    orders = {"GL-1001": "shipped, arriving 2026-12-28", "GL-1002": "processing"}
    return orders.get(order_id, "order not found")


# The description of the function that the model sees.
tools = [
    {
        "type": "function",
        "name": "get_order_status",
        "description": "Look up the shipping status of an order by its order ID.",
        "parameters": {
            "type": "object",
            "properties": {"order_id": {"type": "string"}},
            "required": ["order_id"],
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
previous_response_id = None
print("Try: Where is order GL-1001? (type 'exit' to quit)")
while (prompt := input("\nYou: ").strip()).lower() != "exit":
    if not prompt:
        continue

    # 1. Send the question.
    response = client.responses.create(
        model=model_deployment_name,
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
                "output": get_order_status(**json.loads(item.arguments)),
            }
            for item in calls
        ]
        response = client.responses.create(
            model=model_deployment_name,
            input=results,
            tools=tools,
            previous_response_id=response.id,
        )

    # 3. Print the final answer.
    previous_response_id = response.id
    print(response.output_text)

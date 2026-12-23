"""
Let the model call your own Python functions (function calling).

The model never runs code itself. It asks for a function by name with JSON
arguments, this script runs the function, and the result is sent back so the
model can write the final answer.

See the repository README for setup and usage.
"""

import json
import os
import sys

from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from dotenv import load_dotenv
from openai import OpenAI

TOKEN_SCOPE = "https://cognitiveservices.azure.com/.default"
MAX_TOOL_ROUNDS = 5

INSTRUCTIONS = (
    "You are a support assistant for Globomantics, a company that sells "
    "outdoor equipment. Use the provided functions to look up order status "
    "and stock levels instead of guessing. Answer in two sentences or fewer."
)

# Made-up data standing in for a real order system.
ORDERS = {
    "GL-1001": {"status": "shipped", "carrier": "UPS", "arrives": "2026-12-28"},
    "GL-1002": {"status": "processing", "carrier": None, "arrives": None},
}
STOCK = {
    "summit x2 backpack": 12,
    "trailblazer tent": 0,
}


def get_order_status(order_id: str) -> dict:
    order = ORDERS.get(order_id.upper())
    return order or {"error": f"No order found with ID {order_id}."}


def get_stock_level(product_name: str) -> dict:
    units = STOCK.get(product_name.lower())
    if units is None:
        return {"error": f"Unknown product: {product_name}."}
    return {"product": product_name, "units_in_stock": units}


# The model chooses a function by name, so map each name to its Python function.
FUNCTIONS = {
    "get_order_status": get_order_status,
    "get_stock_level": get_stock_level,
}

# These JSON schemas are all the model sees. Clear descriptions help it pick
# the right function and fill in the arguments correctly.
TOOLS = [
    {
        "type": "function",
        "name": "get_order_status",
        "description": "Look up the shipping status of an order by its order ID.",
        "parameters": {
            "type": "object",
            "properties": {
                "order_id": {
                    "type": "string",
                    "description": "The order ID, for example GL-1001.",
                }
            },
            "required": ["order_id"],
            "additionalProperties": False,
        },
        "strict": True,
    },
    {
        "type": "function",
        "name": "get_stock_level",
        "description": "Check how many units of a product are in stock.",
        "parameters": {
            "type": "object",
            "properties": {
                "product_name": {
                    "type": "string",
                    "description": "The product name, for example Summit X2 backpack.",
                }
            },
            "required": ["product_name"],
            "additionalProperties": False,
        },
        "strict": True,
    },
]


def run_function(call) -> dict:
    """Run the function the model asked for and wrap the result for the API."""
    print(f"  [function] {call.name}({call.arguments})")
    try:
        result = FUNCTIONS[call.name](**json.loads(call.arguments))
    except Exception as error:
        # Return the error as data so the model can explain it or retry.
        result = {"error": str(error)}

    return {
        "type": "function_call_output",
        "call_id": call.call_id,
        "output": json.dumps(result),
    }


def chat_turn(client: OpenAI, deployment: str, question: str, previous_id):
    """Answer one question, running any functions the model requests."""

    def create(input_items, previous_response_id):
        # `instructions` and `tools` must be resent on every request.
        return client.responses.create(
            model=deployment,
            instructions=INSTRUCTIONS,
            input=input_items,
            tools=TOOLS,
            previous_response_id=previous_response_id,
        )

    response = create(question, previous_id)
    for _ in range(MAX_TOOL_ROUNDS):
        if response.status != "completed":
            print(f"\nResponse did not complete: {response.status}\n")
            return None

        calls = [item for item in response.output if item.type == "function_call"]
        if not calls:
            return response

        # Send every result back in one request, linked to the response that
        # asked for them.
        results = [run_function(call) for call in calls]
        response = create(results, response.id)

    print("\nThe model kept requesting functions; stopping this turn.\n")
    return None


def main() -> None:
    load_dotenv()
    endpoint = os.getenv("FOUNDRY_OPENAI_ENDPOINT")
    deployment = os.getenv("MODEL_DEPLOYMENT_NAME")
    if not endpoint or not deployment:
        sys.exit(
            "Missing configuration. Set FOUNDRY_OPENAI_ENDPOINT and "
            "MODEL_DEPLOYMENT_NAME in .env or your environment."
        )

    token_provider = get_bearer_token_provider(
        DefaultAzureCredential(), TOKEN_SCOPE
    )
    with OpenAI(api_key=token_provider, base_url=endpoint) as client:
        print("Ask about orders or stock. 'reset' starts over, 'quit' exits.")
        print("Try: Where is order GL-1001? Is the Trailblazer tent in stock?\n")

        previous_id = None
        while True:
            try:
                question = input("you > ").strip()
            except (EOFError, KeyboardInterrupt):
                print()
                break

            if not question:
                continue
            if question.lower() in {"quit", "exit"}:
                break
            if question.lower() == "reset":
                previous_id = None
                print("\n-- context cleared --\n")
                continue

            response = chat_turn(client, deployment, question, previous_id)
            if response is None:
                continue

            print(f"\nmodel > {response.output_text}\n")
            previous_id = response.id


if __name__ == "__main__":
    main()

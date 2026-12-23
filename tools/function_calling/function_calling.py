"""
Let the model call your own Python function (function calling).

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


def get_order_status(order_id: str) -> str:
    # Made-up data standing in for a real order system.
    orders = {"GL-1001": "shipped, arriving 2026-12-28", "GL-1002": "processing"}
    return orders.get(order_id.upper(), "order not found")


# The model never sees your code, only this description of it.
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
    }
]


def main() -> None:
    load_dotenv()
    endpoint = os.getenv("FOUNDRY_OPENAI_ENDPOINT")
    deployment = os.getenv("MODEL_DEPLOYMENT_NAME")
    if not endpoint or not deployment:
        sys.exit(
            "Missing configuration. Set FOUNDRY_OPENAI_ENDPOINT and "
            "MODEL_DEPLOYMENT_NAME in .env or your environment."
        )

    print("Ask about an order. The sample orders are GL-1001 and GL-1002.")
    print("For example: Where is order GL-1001?")
    print("Type 'quit' or press Enter on an empty line to stop.")

    token_provider = get_bearer_token_provider(
        DefaultAzureCredential(), TOKEN_SCOPE
    )
    with OpenAI(api_key=token_provider, base_url=endpoint) as client:
        previous_id = None
        while (question := input("\n> ").strip()) not in ("", "quit"):
            # 1. Send the question and tell the model which function it can use.
            response = client.responses.create(
                model=deployment,
                input=question,
                tools=TOOLS,
                previous_response_id=previous_id,
            )

            # 2. Run the function the model asked for.
            results = []
            for item in response.output:
                if item.type == "function_call":
                    print(f"Function call: {item.name}({item.arguments})")
                    arguments = json.loads(item.arguments)
                    results.append(
                        {
                            "type": "function_call_output",
                            "call_id": item.call_id,
                            "output": get_order_status(**arguments),
                        }
                    )

            # 3. Send the result back so the model can write the answer. If it
            #    did not need the function, the first response is the answer.
            if results:
                response = client.responses.create(
                    model=deployment,
                    input=results,
                    tools=TOOLS,
                    previous_response_id=response.id,
                )

            print(f"Answer:\n{response.output_text}")
            # Link the next question to this answer so follow-ups work.
            previous_id = response.id


if __name__ == "__main__":
    main()

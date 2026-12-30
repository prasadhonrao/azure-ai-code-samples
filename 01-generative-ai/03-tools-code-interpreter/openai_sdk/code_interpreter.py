"""The model writes and runs Python in a sandbox. Billed beyond token usage.

Run: python 01-generative-ai/03-tools-code-interpreter/openai_sdk/code_interpreter.py
"""

import logging
import os

from azure.core.exceptions import ClientAuthenticationError
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from dotenv import load_dotenv
from openai import OpenAI, OpenAIError

load_dotenv()

# Log which credential DefaultAzureCredential uses.
logging.basicConfig()
logging.getLogger("azure.identity").setLevel(logging.INFO)

foundry_openai_endpoint = os.environ["FOUNDRY_OPENAI_ENDPOINT"]
model_deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]
foundry_api_key = os.environ.get("FOUNDRY_API_KEY")

if foundry_api_key:
    print("Using API key authentication.")
    client = OpenAI(base_url=foundry_openai_endpoint, api_key=foundry_api_key)
    try:
        # List models so an invalid key fails before the chat starts.
        client.models.list()
    except OpenAIError as error:
        raise SystemExit(f"API key check failed: {error}")
else:
    print("Using Entra ID authentication.")
    token_provider = get_bearer_token_provider(
        DefaultAzureCredential(), "https://ai.azure.com/.default"
    )
    try:
        # Fetch a token now so sign-in errors appear before the chat starts.
        token_provider()
    except ClientAuthenticationError:
        raise SystemExit("Entra ID sign-in failed. Run 'az login' and try again.")
    client = OpenAI(base_url=foundry_openai_endpoint, api_key=token_provider)

# Chat until the user types 'exit'. The response ID carries the conversation.
previous_response_id = None
print(
    "Try: Use Python to find the mean and median of [12, 19, 23, 25, 30, 42, 55]."
    " (type 'exit' to quit)"
)
while (prompt := input("\nYou: ").strip()).lower() != "exit":
    if not prompt:
        continue
    # The code interpreter tool is attached to each request.
    response = client.responses.create(
        model=model_deployment_name,
        input=prompt,
        tools=[{"type": "code_interpreter", "container": {"type": "auto"}}],
        previous_response_id=previous_response_id,
    )
    previous_response_id = response.id

    # Show the code the model ran, then its answer.
    for item in response.output:
        if item.type == "code_interpreter_call":
            print(f"Generated Python:\n{item.code}\n")
    print(response.output_text)

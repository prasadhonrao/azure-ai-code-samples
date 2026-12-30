"""Chat with a model using the Responses API.

Run: python 01-generative-ai/01-model-calls/openai_sdk/responses.py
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
print("Try: How do I connect to the company VPN? (type 'exit' to quit)")
while (prompt := input("\nYou: ").strip()).lower() != "exit":
    if not prompt:
        continue
    response = client.responses.create(
        model=model_deployment_name,
        instructions="You are an IT support assistant for Zynsys, an IT company.",
        input=prompt,
        previous_response_id=previous_response_id,
    )
    previous_response_id = response.id
    print(response.output_text)

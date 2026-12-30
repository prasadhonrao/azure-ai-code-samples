"""Chat with a model through a Foundry project, without an agent.

Run: python 01-generative-ai/01-model-calls/foundry_sdk/responses.py
"""

import logging
import os

from azure.ai.projects import AIProjectClient
from azure.core.exceptions import ClientAuthenticationError
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv
from openai import OpenAIError

load_dotenv()

# Log which credential DefaultAzureCredential uses.
logging.basicConfig()
logging.getLogger("azure.identity").setLevel(logging.INFO)

foundry_project_endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"]
model_deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]
foundry_api_key = os.environ.get("FOUNDRY_API_KEY")

# Create the AIProjectClient to interact with the Foundry project.
credential = DefaultAzureCredential()
project = AIProjectClient(
    endpoint=foundry_project_endpoint,
    credential=credential,
)
# The project supplies an authenticated OpenAI client.
client = project.get_openai_client()
if foundry_api_key:
    print("Using API key authentication.")
    client = client.with_options(api_key=foundry_api_key)
    try:
        # List models so an invalid key fails before the chat starts.
        client.models.list()
    except OpenAIError as error:
        raise SystemExit(f"API key check failed: {error}")
else:
    print("Using Entra ID authentication.")
    try:
        # Fetch a token now so sign-in errors appear before the chat starts.
        credential.get_token("https://ai.azure.com/.default")
    except ClientAuthenticationError:
        raise SystemExit("Entra ID sign-in failed. Run 'az login' and try again.")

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

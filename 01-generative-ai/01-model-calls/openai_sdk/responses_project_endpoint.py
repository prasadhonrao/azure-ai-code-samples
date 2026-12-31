"""Chat with a model through a Foundry project, using only the OpenAI SDK.

Run: python 01-generative-ai/01-model-calls/openai_sdk/responses_project_endpoint.py
"""

import os

from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

project_endpoint = os.environ["PROJECT_ENDPOINT"]
model_deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]

# The Foundry SDK's get_openai_client() does this setup for you.
token_provider = get_bearer_token_provider(
    DefaultAzureCredential(), "https://ai.azure.com/.default"
)
client = OpenAI(
    base_url=f"{project_endpoint.rstrip('/')}/openai/v1",
    api_key=token_provider,
)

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

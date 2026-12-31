"""Chat with a model through a Foundry project, using the Foundry SDK.

Run: python 01-generative-ai/01-model-calls/responses_foundry_sdk.py
"""

import os

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv
from openai import omit

load_dotenv()

project_endpoint = os.environ["PROJECT_ENDPOINT"]
model_deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]

# Create the AIProjectClient to interact with the Foundry project.
project = AIProjectClient(
    endpoint=project_endpoint,
    credential=DefaultAzureCredential(),
)
# The project supplies an OpenAI client, signed in with Entra ID.
client = project.get_openai_client()

# Chat until the user types 'exit'. The response ID carries the conversation.
previous_response_id = omit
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

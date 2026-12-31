"""Chat with a model using the Chat Completions API.

Run: python 01-generative-ai/01-model-calls/openai_sdk/chat_completions.py
"""

import os

from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

azure_openai_endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
model_deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]
api_key = os.environ.get("API_KEY")

# Use the API key if set, otherwise Entra ID.
token_provider = get_bearer_token_provider(
    DefaultAzureCredential(), "https://ai.azure.com/.default"
)
client = OpenAI(base_url=azure_openai_endpoint, api_key=api_key or token_provider)

# This API is stateless, so the script keeps the conversation and resends it.
messages = [
    {
        "role": "system",
        "content": "You are an IT support assistant for Zynsys, an IT company.",
    }
]

# Chat until the user types 'exit'.
print("Try: How do I connect to the company VPN? (type 'exit' to quit)")
while (prompt := input("\nYou: ").strip()).lower() != "exit":
    if not prompt:
        continue
    messages.append({"role": "user", "content": prompt})
    completion = client.chat.completions.create(
        model=model_deployment_name,
        messages=messages,
    )
    answer = completion.choices[0].message.content
    messages.append({"role": "assistant", "content": answer})
    print(answer)

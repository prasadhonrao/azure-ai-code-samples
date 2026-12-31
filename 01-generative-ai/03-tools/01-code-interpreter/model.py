"""The model writes and runs Python in a sandbox. Billed beyond token usage.

Run: python 01-generative-ai/03-tools/01-code-interpreter/model.py
"""

import os

from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from dotenv import load_dotenv
from openai import OpenAI, omit

load_dotenv()

azure_openai_endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
model_deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]
api_key = os.environ.get("API_KEY")

# Use the API key if set, otherwise Entra ID.
token_provider = get_bearer_token_provider(
    DefaultAzureCredential(), "https://ai.azure.com/.default"
)
client = OpenAI(base_url=azure_openai_endpoint, api_key=api_key or token_provider)

# Chat until the user types 'exit'. The response ID carries the conversation.
previous_response_id = omit
print(
    "Try: These are ticket resolution times in hours: [12, 19, 23, 25, 30, 42, 55]."
    " Find the mean and median. (type 'exit' to quit)"
)
while (prompt := input("\nYou: ").strip()).lower() != "exit":
    if not prompt:
        continue
    # The code interpreter tool is attached to each request.
    response = client.responses.create(
        model=model_deployment_name,
        instructions=(
            "You are an IT support assistant for Zynsys, an IT company."
            " Use Python for calculations."
        ),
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

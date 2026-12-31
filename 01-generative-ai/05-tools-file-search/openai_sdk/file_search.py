"""Answer questions from the documents in the policies folder.

File search is billed beyond token usage.

Run: python 01-generative-ai/05-tools-file-search/openai_sdk/file_search.py
"""

import logging
import os
from pathlib import Path

from azure.core.exceptions import ClientAuthenticationError
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from dotenv import load_dotenv
from openai import OpenAI, OpenAIError

load_dotenv()

# Log which credential DefaultAzureCredential uses.
logging.basicConfig()
logging.getLogger("azure.identity").setLevel(logging.INFO)

azure_openai_endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
model_deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]
api_key = os.environ.get("API_KEY")

if api_key:
    print("Using API key authentication.")
    client = OpenAI(base_url=azure_openai_endpoint, api_key=api_key)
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
    client = OpenAI(base_url=azure_openai_endpoint, api_key=token_provider)

# Upload the policy files into a vector store.
store = client.vector_stores.create(name="zynsys-policies")
files = []
for path in sorted((Path(__file__).parents[1] / "policies").iterdir()):
    file = client.vector_stores.files.upload_and_poll(vector_store_id=store.id, file=path)
    files.append(file)
    print(f"{path.name}: {file.status}")

try:
    # Chat until the user types 'exit'; the model searches the store.
    previous_response_id = None
    print("Try: How long do I have to return a Zynsys ProBook X2 laptop? (type 'exit' to quit)")
    while (prompt := input("\nYou: ").strip()).lower() != "exit":
        if not prompt:
            continue
        response = client.responses.create(
            model=model_deployment_name,
            input=prompt,
            tools=[{"type": "file_search", "vector_store_ids": [store.id]}],
            previous_response_id=previous_response_id,
        )
        previous_response_id = response.id
        print(response.output_text)
finally:
    # Deleting the store does not delete the uploaded files.
    client.vector_stores.delete(store.id)
    for file in files:
        client.files.delete(file.id)

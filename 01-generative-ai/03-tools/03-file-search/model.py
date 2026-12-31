"""Answer questions from the documents in the policies folder.

File search is billed beyond token usage.

Run: python 01-generative-ai/03-tools/03-file-search/model.py
"""

import os
from pathlib import Path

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

# Upload the policy files into a vector store.
store = client.vector_stores.create(name="zynsys-policies")
files = []
for path in sorted((Path(__file__).parent / "policies").iterdir()):
    file = client.vector_stores.files.upload_and_poll(vector_store_id=store.id, file=path)
    files.append(file)
    print(f"{path.name}: {file.status}")

try:
    # Chat until the user types 'exit'; the model searches the store.
    previous_response_id = omit
    print("Try: How long do I have to return a Zynsys ProBook X2 laptop? (type 'exit' to quit)")
    while (prompt := input("\nYou: ").strip()).lower() != "exit":
        if not prompt:
            continue
        response = client.responses.create(
            model=model_deployment_name,
            instructions=(
                "You are an IT support assistant for Zynsys, an IT company."
                " Answer from the policy documents."
            ),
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

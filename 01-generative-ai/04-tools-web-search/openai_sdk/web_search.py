"""Answer from current web results, with citations.

Searches can incur charges and send data outside Azure's compliance boundary.

Run: python 01-generative-ai/04-tools-web-search/openai_sdk/web_search.py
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
    "Try: Summarize three recent developments in cloud security."
    " (type 'exit' to quit)"
)
while (prompt := input("\nYou: ").strip()).lower() != "exit":
    if not prompt:
        continue
    # The web search tool is attached to each request.
    response = client.responses.create(
        model=model_deployment_name,
        input=prompt,
        tools=[{"type": "web_search"}],
        previous_response_id=previous_response_id,
    )
    previous_response_id = response.id
    print(response.output_text)

    # Citations are attached to the answer text.
    citations = [
        citation
        for item in response.output
        if item.type == "message"
        for part in item.content
        for citation in part.annotations
    ]
    if citations:
        print("\nSources:")
        for citation in citations:
            print(f"- {citation.title}: {citation.url}")

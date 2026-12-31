"""Answer from current web results, with citations.

Searches can incur charges and send data outside Azure's compliance boundary.

Run: python 01-generative-ai/03-tools/02-web-search/model.py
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
print("Try: What are the latest known issues in Windows 11? (type 'exit' to quit)")
while (prompt := input("\nYou: ").strip()).lower() != "exit":
    if not prompt:
        continue
    # The web search tool is attached to each request.
    response = client.responses.create(
        model=model_deployment_name,
        instructions=(
            "You are an IT support assistant for Zynsys, an IT company."
            " Search the web and cite your sources."
        ),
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

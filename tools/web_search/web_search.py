"""
Use Foundry's web search tool to ground an answer in current information.

See the repository README for setup and usage.
"""

import os
import sys

from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from dotenv import load_dotenv
from openai import OpenAI

TOKEN_SCOPE = "https://cognitiveservices.azure.com/.default"


def main() -> None:
    load_dotenv()
    endpoint = os.getenv("FOUNDRY_OPENAI_ENDPOINT")
    deployment = os.getenv("MODEL_DEPLOYMENT_NAME")
    if not endpoint or not deployment:
        sys.exit(
            "Missing configuration. Set FOUNDRY_OPENAI_ENDPOINT and "
            "MODEL_DEPLOYMENT_NAME in .env or your environment."
        )

    token_provider = get_bearer_token_provider(
        DefaultAzureCredential(), TOKEN_SCOPE
    )
    with OpenAI(api_key=token_provider, base_url=endpoint) as client:
        response = client.responses.create(
            model=deployment,
            input=(
                "Search the web for recent developments in renewable energy. "
                "Summarize three developments and cite your sources."
            ),
            tools=[{"type": "web_search"}],
        )

    if response.status != "completed":
        sys.exit(
            f"Response did not complete: {response.status} "
            f"({response.error or response.incomplete_details})"
        )
    if not any(
        item.type == "web_search_call" and item.status == "completed"
        for item in response.output
    ):
        sys.exit("The model did not complete a web search; try running again.")
    if not response.output_text:
        sys.exit("The response did not contain an answer.")

    print(f"Answer:\n{response.output_text}")

    # Citations are annotations on text parts inside response messages.
    messages = [item for item in response.output if item.type == "message"]
    text_parts = []
    for message in messages:
        text_parts.extend(
            [part for part in message.content if part.type == "output_text"]
        )

    citations = {}
    for part in text_parts:
        for annotation in part.annotations:
            if annotation.type == "url_citation":
                citations[annotation.url] = annotation.title

    if citations:
        print("\nSources:")
        for url, title in citations.items():
            print(f"- {title}: {url}")
    else:
        print("\nNo URL citations were returned.")


if __name__ == "__main__":
    main()

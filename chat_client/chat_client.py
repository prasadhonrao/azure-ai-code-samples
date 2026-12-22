"""
Module 2 - a minimal chat client using Foundry's OpenAI-compatible API.

Multi-turn state is handled server-side: each turn passes only the new
message plus the previous response ID, and the service reconstructs the
prior context.

Before running:
    pip install -r requirements.txt
    Copy .env.example to .env and add your Azure OpenAI endpoint (ending in
    /openai/v1) and model deployment name.
    Sign in with `az login`. The signed-in identity needs the "Azure AI User"
    (or "Cognitive Services OpenAI User") role on the Foundry resource.
"""

import os
import sys

from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

OPENAI_ENDPOINT = os.getenv("FOUNDRY_OPENAI_ENDPOINT")
MODEL_DEPLOYMENT = os.getenv("MODEL_DEPLOYMENT_NAME")
TOKEN_SCOPE = "https://cognitiveservices.azure.com/.default"

INSTRUCTIONS = (
    "You are a support assistant for Globomantics, a company that sells "
    "outdoor equipment. Answer in two sentences or fewer. If you do not know "
    "the answer, say so rather than guessing."
)


def main() -> None:
    # Fail early and legibly if there is a configuration issue.
    if not OPENAI_ENDPOINT or not MODEL_DEPLOYMENT:
        sys.exit(
            "Missing configuration. Copy .env.example to .env and fill in "
            "FOUNDRY_OPENAI_ENDPOINT and MODEL_DEPLOYMENT_NAME."
        )

    # Key auth is disabled, so authenticate with Microsoft Entra ID. The
    # OpenAI SDK accepts a callable for api_key and calls it per request, so
    # tokens are refreshed automatically.
    # The OpenAI-compatible v1 route does not use an api-version query
    # parameter. The OpenAI SDK adds /responses to this base URL.
    token_provider = get_bearer_token_provider(
        DefaultAzureCredential(), TOKEN_SCOPE
    )
    client = OpenAI(
        api_key=token_provider,
        base_url=OPENAI_ENDPOINT,
    )

    print(f"Connected. Model deployment: {MODEL_DEPLOYMENT}")
    print("Ask a question. 'reset' starts a new thread, 'quit' exits.\n")

    # The only state we hold is a handle to the last response. The service
    # stores the transcript (store defaults to true).
    previous_id = None

    while True:
        try:
            user_input = input("you > ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if not user_input:
            continue
        if user_input.lower() in {"quit", "exit"}:
            break
        if user_input.lower() == "reset":
            previous_id = None
            print("\n-- context cleared --\n")
            continue

        # `model=` takes the DEPLOYMENT name, not the model name.
        #
        # `instructions` must be resent every turn: previous_response_id
        # carries the message history forward, but NOT the top-level
        # instructions from the earlier response.
        #
        # `input` is only the new message. Passing the whole transcript here
        # as well would duplicate context the service already has.
        response = client.responses.create(
            model=MODEL_DEPLOYMENT,
            instructions=INSTRUCTIONS,
            input=user_input,
            previous_response_id=previous_id,
        )

        # Responses API returns .output_text.
        # Chat Completions would be response.choices[0].message.content
        print(f"\nmodel > {response.output_text}\n")

        # Carry the handle, not the transcript.
        previous_id = response.id


if __name__ == "__main__":
    main()

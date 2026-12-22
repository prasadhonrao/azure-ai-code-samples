"""
Module 2 - async version of the minimal chat client using Foundry's
OpenAI-compatible API.

Same behavior as chat_client.py, but built on AsyncOpenAI and the async
Azure Identity classes (azure.identity.aio) so the calls can be awaited.

Before running:
    pip install -r requirements.txt
    Copy .env.example to .env and add your Azure OpenAI endpoint (ending in
    /openai/v1) and model deployment name.
    Sign in with `az login`. The signed-in identity needs the "Azure AI User"
    (or "Cognitive Services OpenAI User") role on the Foundry resource.
"""

import asyncio
import os
import sys

from azure.identity.aio import DefaultAzureCredential, get_bearer_token_provider
from dotenv import load_dotenv
from openai import AsyncOpenAI

load_dotenv()

OPENAI_ENDPOINT = os.getenv("FOUNDRY_OPENAI_ENDPOINT")
MODEL_DEPLOYMENT = os.getenv("MODEL_DEPLOYMENT_NAME")
TOKEN_SCOPE = "https://cognitiveservices.azure.com/.default"

INSTRUCTIONS = (
    "You are a support assistant for Globomantics, a company that sells "
    "outdoor equipment. Answer in two sentences or fewer. If you do not know "
    "the answer, say so rather than guessing."
)


async def main() -> None:
    # Fail early and legibly if there is a configuration issue.
    if not OPENAI_ENDPOINT or not MODEL_DEPLOYMENT:
        sys.exit(
            "Missing configuration. Copy .env.example to .env and fill in "
            "FOUNDRY_OPENAI_ENDPOINT and MODEL_DEPLOYMENT_NAME."
        )

    # AsyncOpenAI needs an async token provider, so the credential comes from
    # azure.identity.aio. Both objects are async context managers so their
    # connections are closed cleanly on exit.
    async with DefaultAzureCredential() as credential:
        token_provider = get_bearer_token_provider(credential, TOKEN_SCOPE)
        async with AsyncOpenAI(
            api_key=token_provider,
            base_url=OPENAI_ENDPOINT,
        ) as client:
            await chat_loop(client)


async def chat_loop(client: AsyncOpenAI) -> None:
    print(f"Connected. Model deployment: {MODEL_DEPLOYMENT}")
    print("Ask a question. 'reset' starts a new thread, 'quit' exits.\n")

    # The only state we hold is a handle to the last response. The service
    # stores the transcript (store defaults to true).
    previous_id = None

    while True:
        try:
            # input() blocks, so run it in a worker thread to keep the event
            # loop free.
            user_input = (await asyncio.to_thread(input, "you > ")).strip()
        except EOFError:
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

        # `instructions` must be resent every turn: previous_response_id
        # carries the message history forward, but NOT the top-level
        # instructions from the earlier response.
        response = await client.responses.create(
            model=MODEL_DEPLOYMENT,
            instructions=INSTRUCTIONS,
            input=user_input,
            previous_response_id=previous_id,
        )

        print(f"\nmodel > {response.output_text}\n")

        # Carry the handle, not the transcript.
        previous_id = response.id


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print()

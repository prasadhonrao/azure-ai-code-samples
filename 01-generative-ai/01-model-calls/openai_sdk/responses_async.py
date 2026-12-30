"""Async version of responses.py.

Run: python 01-generative-ai/01-model-calls/openai_sdk/responses_async.py
"""

import asyncio
import logging
import os

from azure.core.exceptions import ClientAuthenticationError
from azure.identity.aio import DefaultAzureCredential, get_bearer_token_provider
from dotenv import load_dotenv
from openai import AsyncOpenAI, OpenAIError

load_dotenv()

# Log which credential DefaultAzureCredential uses.
logging.basicConfig()
logging.getLogger("azure.identity").setLevel(logging.INFO)

foundry_openai_endpoint = os.environ["FOUNDRY_OPENAI_ENDPOINT"]
model_deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]
foundry_api_key = os.environ.get("FOUNDRY_API_KEY")


async def chat(client: AsyncOpenAI) -> None:
    # Chat until the user types 'exit'. The response ID carries the conversation.
    previous_response_id = None
    print("Try: How do I connect to the company VPN? (type 'exit' to quit)")
    # input() runs in a thread so it doesn't block the event loop.
    while (prompt := (await asyncio.to_thread(input, "\nYou: ")).strip()).lower() != "exit":
        if not prompt:
            continue
        response = await client.responses.create(
            model=model_deployment_name,
            instructions="You are an IT support assistant for Zynsys, an IT company.",
            input=prompt,
            previous_response_id=previous_response_id,
        )
        previous_response_id = response.id
        print(response.output_text)


async def main() -> None:
    if foundry_api_key:
        print("Using API key authentication.")
        async with AsyncOpenAI(base_url=foundry_openai_endpoint, api_key=foundry_api_key) as client:
            try:
                # List models so an invalid key fails before the chat starts.
                await client.models.list()
            except OpenAIError as error:
                raise SystemExit(f"API key check failed: {error}")
            await chat(client)
    else:
        print("Using Entra ID authentication.")
        async with DefaultAzureCredential() as credential:
            token_provider = get_bearer_token_provider(
                credential, "https://ai.azure.com/.default"
            )
            try:
                # Fetch a token now so sign-in errors appear before the chat starts.
                await token_provider()
            except ClientAuthenticationError:
                raise SystemExit("Entra ID sign-in failed. Run 'az login' and try again.")
            async with AsyncOpenAI(base_url=foundry_openai_endpoint, api_key=token_provider) as client:
                await chat(client)


asyncio.run(main())

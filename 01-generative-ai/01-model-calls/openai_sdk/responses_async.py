"""Async version of responses.py.

Run: python 01-generative-ai/01-model-calls/openai_sdk/responses_async.py
"""

import asyncio
import os

from azure.identity.aio import DefaultAzureCredential, get_bearer_token_provider
from dotenv import load_dotenv
from openai import AsyncOpenAI

load_dotenv()

azure_openai_endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
model_deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]
api_key = os.environ.get("API_KEY")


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
    async with DefaultAzureCredential() as credential:
        # Use the API key if set, otherwise Entra ID.
        token_provider = get_bearer_token_provider(
            credential, "https://ai.azure.com/.default"
        )
        async with AsyncOpenAI(
            base_url=azure_openai_endpoint, api_key=api_key or token_provider
        ) as client:
            await chat(client)


asyncio.run(main())

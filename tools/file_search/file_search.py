"""
Ask questions about your own documents with Foundry's file search tool.

Every file in the policies folder is uploaded to a vector store. You then
type questions and the model answers from those files.

See the repository README for setup and usage.
"""

import os
import sys
from pathlib import Path

from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from dotenv import load_dotenv
from openai import OpenAI

TOKEN_SCOPE = "https://cognitiveservices.azure.com/.default"
POLICIES_DIR = Path(__file__).parent / "policies"


def upload_policies(client: OpenAI, vector_store_id: str, uploaded: list[str]) -> None:
    """Upload every file in the policies folder, recording file IDs in `uploaded`."""
    policy_files = sorted(p for p in POLICIES_DIR.iterdir() if p.is_file())
    if not policy_files:
        sys.exit(f"No policy files found in {POLICIES_DIR}.")

    for path in policy_files:
        # Uploads the file, adds it to the store, and waits for indexing.
        vector_store_file = client.vector_stores.files.upload_and_poll(
            vector_store_id=vector_store_id,
            file=path,
        )
        uploaded.append(vector_store_file.id)
        if vector_store_file.status != "completed":
            sys.exit(f"Indexing {path.name} failed: {vector_store_file.status}")
        print(f"Indexed {path.name}")


def ask(client: OpenAI, deployment: str, vector_store_id: str, question: str) -> None:
    response = client.responses.create(
        model=deployment,
        input=question,
        tools=[{"type": "file_search", "vector_store_ids": [vector_store_id]}],
    )

    if response.status != "completed":
        print(
            f"\nResponse did not complete: {response.status} "
            f"({response.error or response.incomplete_details})\n"
        )
        return

    print(f"\nanswer > {response.output_text}")

    # Citations are annotations on text parts inside response messages.
    messages = [item for item in response.output if item.type == "message"]
    text_parts = []
    for message in messages:
        text_parts.extend(
            [part for part in message.content if part.type == "output_text"]
        )

    sources = set()
    for part in text_parts:
        for annotation in part.annotations:
            if annotation.type == "file_citation":
                sources.add(annotation.filename)

    if sources:
        print(f"sources > {', '.join(sorted(sources))}\n")
    else:
        print("sources > none (the answer was not drawn from your files)\n")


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
        # The vector store indexes uploaded files for file search.
        vector_store = client.vector_stores.create(name="globomantics-policies")
        uploaded_file_ids: list[str] = []
        try:
            upload_policies(client, vector_store.id, uploaded_file_ids)

            print("\nAsk about the policies. 'quit' exits.")
            print("Try: How long do I have to return a Summit X2 backpack?\n")
            while True:
                try:
                    question = input("you > ").strip()
                except (EOFError, KeyboardInterrupt):
                    print()
                    break

                if not question:
                    continue
                if question.lower() in {"quit", "exit"}:
                    break
                ask(client, deployment, vector_store.id, question)
        finally:
            # Deleting the store does not delete the uploaded files.
            client.vector_stores.delete(vector_store.id)
            for file_id in uploaded_file_ids:
                client.files.delete(file_id)


if __name__ == "__main__":
    main()

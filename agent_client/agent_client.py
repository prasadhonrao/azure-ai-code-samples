"""Talk to a Foundry prompt agent from a client application.

Connects by name to a saved agent in your Foundry project, opens a conversation,
and sends turns against it from a prompt loop. The agent supplies the model,
instructions, and tools, so each request carries only the new message.

Agents are project resources, so this uses the project endpoint rather than the
resource-level OpenAI endpoint that chat_client.py uses.

Before running:
    pip install -r requirements.txt
    Set FOUNDRY_PROJECT_ENDPOINT in .env, in the form
    https://<resource>.services.ai.azure.com/api/projects/<project>.
    Optionally set FOUNDRY_AGENT_NAME (default it-support-agent).
    Sign in with `az login`. Your identity needs access to the Foundry project.
"""

import os
import sys

import openai
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv

load_dotenv()

PROJECT_ENDPOINT = os.getenv("FOUNDRY_PROJECT_ENDPOINT")
AGENT_NAME = os.getenv("FOUNDRY_AGENT_NAME", "it-support-agent")


def main() -> None:
    # Fail early and legibly if there is a configuration issue.
    if not PROJECT_ENDPOINT:
        sys.exit(
            "Missing configuration. Set FOUNDRY_PROJECT_ENDPOINT in .env "
            "(a line starting with # is ignored), in the form "
            "https://<resource>.services.ai.azure.com/api/projects/<project>."
        )

    # DefaultAzureCredential picks up the `az login` session. The project
    # client only accepts a token credential, so there is no key path.
    project = AIProjectClient(
        endpoint=PROJECT_ENDPOINT, credential=DefaultAzureCredential()
    )

    # Passing agent_name points the client at that agent's endpoint, so calls
    # run against the agent's instructions, model, and tools.
    client = project.get_openai_client(agent_name=AGENT_NAME)

    # A conversation is a durable, server-side container for the exchange.
    try:
        conversation = client.conversations.create()
    except openai.APIError as error:
        sys.exit(
            f"Could not start a conversation with agent '{AGENT_NAME}': {error}\n"
            "Check the agent name, the project endpoint, and your access to the project."
        )

    print(f"Connected to agent: {AGENT_NAME}")
    print(f"Conversation: {conversation.id}")
    print("Ask a question. 'reset' starts a new conversation, 'quit' exits.\n")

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
            conversation = client.conversations.create()
            print(f"\n-- new conversation: {conversation.id} --\n")
            continue

        # Compare this to the chat client. No model, no instructions - the
        # agent owns both. Only the conversation id and the new message.
        try:
            response = client.responses.create(
                conversation=conversation.id,
                input=user_input,
            )
        except openai.APIError as error:
            print(f"\nRequest failed: {error}\n")
            continue

        print(f"\nagent > {response.output_text}\n")


if __name__ == "__main__":
    main()

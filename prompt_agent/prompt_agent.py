"""Create a Foundry prompt agent and chat with it."""

import os
import sys

import openai
from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv

load_dotenv()

PROJECT_ENDPOINT = os.getenv("FOUNDRY_PROJECT_ENDPOINT")
MODEL_DEPLOYMENT = os.getenv("MODEL_DEPLOYMENT_NAME")
AGENT_NAME = os.getenv("FOUNDRY_AGENT_NAME", "it-support-agent")

INSTRUCTIONS = (
    "You are an IT support assistant for a company. Help users with password "
    "resets, VPN issues, and software installation. Give clear, step-by-step "
    "answers. If a question is outside IT support, politely say so."
)


def main() -> None:
    if not PROJECT_ENDPOINT or not MODEL_DEPLOYMENT:
        sys.exit(
            "Missing configuration. Set FOUNDRY_PROJECT_ENDPOINT and "
            "MODEL_DEPLOYMENT_NAME in .env."
        )

    with DefaultAzureCredential() as credential:
        with AIProjectClient(
            endpoint=PROJECT_ENDPOINT,
            credential=credential,
            allow_preview=True,
        ) as project:
            # Re-running with this name creates a new agent version.
            agent = project.agents.create_version(
                agent_name=AGENT_NAME,
                definition=PromptAgentDefinition(
                    model=MODEL_DEPLOYMENT,
                    instructions=INSTRUCTIONS,
                ),
            )
            print(
                f"Agent created: {agent.name} "
                f"(id: {agent.id}, version: {agent.version})"
            )

            # Agent-bound OpenAI clients require preview opt-in in the SDK.
            with project.get_openai_client(agent_name=AGENT_NAME) as client:
                try:
                    conversation = client.conversations.create()
                except openai.APIError as error:
                    sys.exit(f"Could not start a conversation: {error}")

                print(
                    "Ask a question. 'reset' starts a new conversation, "
                    "'quit' exits.\n"
                )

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

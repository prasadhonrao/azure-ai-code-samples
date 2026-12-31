"""An agent that remembers facts about you across conversations (preview).

Run: python 01-generative-ai/03-tools/08-memory/agent.py
"""

import os

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import (
    MemorySearchPreviewTool,
    MemoryStoreDefaultDefinition,
    MemoryStoreDefaultOptions,
    PromptAgentDefinition,
)
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv
from openai import omit

load_dotenv()

project_endpoint = os.environ["PROJECT_ENDPOINT"]
model_deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]
foundry_agent_name = os.environ["FOUNDRY_AGENT_NAME"]
embedding_deployment_name = os.environ["EMBEDDING_DEPLOYMENT_NAME"]
memory_store_name = os.environ["MEMORY_STORE_NAME"]

# Create the AIProjectClient to interact with the Foundry project.
project = AIProjectClient(
    endpoint=project_endpoint,
    credential=DefaultAzureCredential(),
    allow_preview=True,
)

# Create the memory store the first time. Later runs reuse it and its memories.
if memory_store_name not in [s.name for s in project.beta.memory_stores.list()]:
    project.beta.memory_stores.create(
        name=memory_store_name,
        description="What Zynsys IT support remembers about each person.",
        definition=MemoryStoreDefaultDefinition(
            chat_model=model_deployment_name,
            embedding_model=embedding_deployment_name,
            options=MemoryStoreDefaultOptions(
                user_profile_enabled=True,
                user_profile_details="Devices and software. Never store passwords.",
                chat_summary_enabled=True,
            ),
        ),
    )

# Save an agent that uses the memory store (or add a new version).
agent = project.agents.create_version(
    agent_name=foundry_agent_name,
    definition=PromptAgentDefinition(
        model=model_deployment_name,
        instructions=(
            "You are an IT support assistant for Zynsys, an IT company."
            " Use what you remember about the user's devices."
        ),
        tools=[
            MemorySearchPreviewTool(
                memory_store_name=memory_store_name,
                # Keeps each signed-in user's memories separate.
                scope="{{$userId}}",
            )
        ],
    ),
)

client = project.get_openai_client(agent_name=agent.name)

# Chat until the user types 'exit'. The response ID carries the conversation.
previous_response_id = omit
print(
    "Try: Remember that I use a ProBook X2 with Windows 11."
    " Then type 'new' and ask: Which laptop do I have? (type 'exit' to quit)"
)
while (prompt := input("\nYou: ").strip()).lower() != "exit":
    if not prompt:
        continue
    # A new conversation has no history, so only memory carries over.
    if prompt.lower() == "new":
        previous_response_id = omit
        print("Started a new conversation.")
        continue
    response = client.responses.create(
        input=prompt, previous_response_id=previous_response_id
    )
    previous_response_id = response.id
    print(response.output_text)

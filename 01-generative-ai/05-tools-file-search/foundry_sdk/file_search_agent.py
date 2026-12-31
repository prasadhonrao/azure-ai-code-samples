"""An agent with the file search tool over the policies folder.

File search is billed beyond token usage.

Run: python 01-generative-ai/05-tools-file-search/foundry_sdk/file_search_agent.py
"""

import logging
import os
from pathlib import Path

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import FileSearchTool, PromptAgentDefinition
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv

load_dotenv()

# Log which credential DefaultAzureCredential uses.
logging.basicConfig()
logging.getLogger("azure.identity").setLevel(logging.INFO)

project_endpoint = os.environ["PROJECT_ENDPOINT"]
model_deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]
foundry_agent_name = os.environ["FOUNDRY_AGENT_NAME"]

# Create the AIProjectClient to interact with the Foundry project.
project = AIProjectClient(
    endpoint=project_endpoint,
    credential=DefaultAzureCredential(),
    allow_preview=True,
)

# Upload the policy files into a vector store.
openai_client = project.get_openai_client()
store = openai_client.vector_stores.create(name="zynsys-policies")
files = []
for path in sorted((Path(__file__).parents[1] / "policies").iterdir()):
    file = openai_client.vector_stores.files.upload_and_poll(
        vector_store_id=store.id, file=path
    )
    files.append(file)
    print(f"{path.name}: {file.status}")

# Save an agent that searches that store.
agent = project.agents.create_version(
    agent_name=foundry_agent_name,
    definition=PromptAgentDefinition(
        model=model_deployment_name,
        instructions="Answer from the policy documents.",
        tools=[FileSearchTool(vector_store_ids=[store.id])],
    ),
)

client = project.get_openai_client(agent_name=agent.name)

try:
    # Chat until the user types 'exit'. The response ID carries the conversation.
    previous_response_id = None
    print("Try: How long do I have to return a Zynsys ProBook X2 laptop? (type 'exit' to quit)")
    while (prompt := input("\nYou: ").strip()).lower() != "exit":
        if not prompt:
            continue
        response = client.responses.create(
            input=prompt, previous_response_id=previous_response_id
        )
        previous_response_id = response.id
        print(response.output_text)
finally:
    # This agent version depends on the files, so remove it along with them.
    project.agents.delete_version(agent_name=agent.name, agent_version=agent.version)
    openai_client.vector_stores.delete(store.id)
    for file in files:
        openai_client.files.delete(file.id)

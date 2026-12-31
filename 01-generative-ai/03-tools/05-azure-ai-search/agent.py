"""An agent that answers from an Azure AI Search index, with citations.

Run create_index.py first.

Run: python 01-generative-ai/03-tools/05-azure-ai-search/agent.py
"""

import os

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import (
    AISearchIndexResource,
    AzureAISearchQueryType,
    AzureAISearchTool,
    AzureAISearchToolResource,
    PromptAgentDefinition,
)
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv
from openai import omit

load_dotenv()

project_endpoint = os.environ["PROJECT_ENDPOINT"]
model_deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]
foundry_agent_name = os.environ["FOUNDRY_AGENT_NAME"]
search_connection_name = os.environ["SEARCH_CONNECTION_NAME"]
search_index_name = os.environ["SEARCH_INDEX_NAME"]

# Create the AIProjectClient to interact with the Foundry project.
project = AIProjectClient(
    endpoint=project_endpoint,
    credential=DefaultAzureCredential(),
    allow_preview=True,
)

# The project connection tells the agent how to reach the search service.
connection = project.connections.get(search_connection_name)

# Save an agent that searches the index (or add a new version).
agent = project.agents.create_version(
    agent_name=foundry_agent_name,
    definition=PromptAgentDefinition(
        model=model_deployment_name,
        instructions=(
            "You are an IT support assistant for Zynsys, an IT company."
            " Answer from the help articles and cite them."
        ),
        tools=[
            AzureAISearchTool(
                azure_ai_search=AzureAISearchToolResource(
                    indexes=[
                        AISearchIndexResource(
                            project_connection_id=connection.id,
                            index_name=search_index_name,
                            # Keyword search. See the README for the other types.
                            query_type=AzureAISearchQueryType.SIMPLE,
                            top_k=3,
                        )
                    ]
                )
            )
        ],
    ),
)

client = project.get_openai_client(agent_name=agent.name)

# Chat until the user types 'exit'. The response ID carries the conversation.
previous_response_id = omit
print("Try: My VPN keeps disconnecting. What should I do? (type 'exit' to quit)")
while (prompt := input("\nYou: ").strip()).lower() != "exit":
    if not prompt:
        continue
    response = client.responses.create(
        input=prompt, previous_response_id=previous_response_id
    )
    previous_response_id = response.id
    print(response.output_text)

    # Citations are attached to the answer text.
    citations = [
        citation
        for item in response.output
        if item.type == "message"
        for part in item.content
        for citation in part.annotations
        if citation.type == "url_citation"
    ]
    if citations:
        print("\nSources:")
        for citation in citations:
            print(f"- {citation.title}: {citation.url}")

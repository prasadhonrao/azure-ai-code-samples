"""An agent with the web search tool, answering with citations.

Searches can incur charges and send data outside Azure's compliance boundary.

Run: python 01-generative-ai/03-tools/02-web-search/agent.py
"""

import os

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition, WebSearchTool
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv
from openai import omit

load_dotenv()

project_endpoint = os.environ["PROJECT_ENDPOINT"]
model_deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]
foundry_agent_name = os.environ["FOUNDRY_AGENT_NAME"]

# Create the AIProjectClient to interact with the Foundry project.
project = AIProjectClient(
    endpoint=project_endpoint,
    credential=DefaultAzureCredential(),
    allow_preview=True,
)

# Save an agent with the web search tool in the project (or add a new version).
agent = project.agents.create_version(
    agent_name=foundry_agent_name,
    definition=PromptAgentDefinition(
        model=model_deployment_name,
        instructions=(
            "You are an IT support assistant for Zynsys, an IT company."
            " Search the web and cite your sources."
        ),
        tools=[WebSearchTool()],
    ),
)

client = project.get_openai_client(agent_name=agent.name)

# Chat until the user types 'exit'. The response ID carries the conversation.
previous_response_id = omit
print("Try: What are the latest known issues in Windows 11? (type 'exit' to quit)")
while (prompt := input("\nYou: ").strip()).lower() != "exit":
    if not prompt:
        continue
    # Call the agent: it already has the model, instructions and tool.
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
    ]
    if citations:
        print("\nSources:")
        for citation in citations:
            print(f"- {citation.title}: {citation.url}")

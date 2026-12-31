"""Create the security agent and let other agents call it, using the A2A protocol.

Run: python 01-generative-ai/03-tools/09-agent-to-agent/create_security_agent.py
"""

import os

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import (
    A2AProtocolConfiguration,
    AgentCard,
    AgentCardSkill,
    AgentEndpointConfig,
    PromptAgentDefinition,
    ProtocolConfiguration,
    ResponsesProtocolConfiguration,
)
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv

load_dotenv()

project_endpoint = os.environ["PROJECT_ENDPOINT"]
model_deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]
security_agent_name = os.environ["SECURITY_AGENT_NAME"]

# Create the AIProjectClient to interact with the Foundry project.
project = AIProjectClient(
    endpoint=project_endpoint,
    credential=DefaultAzureCredential(),
    allow_preview=True,
)

# Save the security agent in the project (or add a new version).
agent = project.agents.create_version(
    agent_name=security_agent_name,
    definition=PromptAgentDefinition(
        model=model_deployment_name,
        instructions=(
            "You are a security specialist for Zynsys, an IT company."
            " Phishing: disconnect from the network, change your password from another"
            " device, and forward the email to phishing@zynsys.example."
            " Lost devices: report them to the service desk within 1 hour."
        ),
    ),
)

# Turn on A2A. The agent card tells other agents what this one can do.
project.agents.update_details(
    agent_name=agent.name,
    agent_endpoint=AgentEndpointConfig(
        protocol_configuration=ProtocolConfiguration(
            responses=ResponsesProtocolConfiguration(),
            a2a=A2AProtocolConfiguration(),
        )
    ),
    agent_card=AgentCard(
        version="1.0",
        description="Answers security questions for Zynsys staff.",
        skills=[
            AgentCardSkill(
                id="security-incidents",
                name="Security incidents",
                description="What to do about phishing, malware and lost devices.",
            )
        ],
    ),
)

print(f"Created {agent.name} (version {agent.version}). Its A2A address is:")
print(f"{project_endpoint.rstrip('/')}/agents/{agent.name}/endpoint/protocols/a2a")

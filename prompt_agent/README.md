# Prompt Agent

[prompt_agent.py](prompt_agent.py) creates a saved Microsoft Foundry prompt
agent from Python, then opens a conversation and chats with it using the
Responses API. The agent's model and instructions are saved with the agent, so
chat requests only need the conversation ID and the new message.

The default agent name is `it-support-agent`, which also matches the default
used by [agent_client](../agent_client). Each run creates a new version of that
agent name; choose a different `FOUNDRY_AGENT_NAME` if you don't want to update
an existing agent.

## Prerequisites

- A Microsoft Foundry project with a deployed model that supports prompt agents.
- Python 3.10 or later and the Azure CLI.
- Access to the Foundry project for the identity you sign in with.

## Setup

From the repository root:

1. Install dependencies: `pip install -r prompt_agent/requirements.txt`.
2. Copy `.env.example` to `.env` and set:
   - `FOUNDRY_PROJECT_ENDPOINT`: the project endpoint in the form
     `https://<resource>.services.ai.azure.com/api/projects/<project-name>`.
   - `MODEL_DEPLOYMENT_NAME`: the name of the model deployment in that project.
   - `FOUNDRY_AGENT_NAME` (optional): the saved agent name. Defaults to
     `it-support-agent`.
3. Sign in with `az login`.

## Run

```text
python prompt_agent/prompt_agent.py
```

The script creates or versions the agent, then prompts for a question. Type
`reset` to start a fresh conversation or `quit`/`exit` to stop.

## How it works

1. `AIProjectClient` authenticates to the Foundry project with Microsoft Entra
   ID.
2. `project.agents.create_version(...)` saves the prompt-agent definition.
   The model deployment must already exist in the project.
3. `project.get_openai_client(agent_name=...)` binds the Responses API client
   to that saved agent. The sample opts into the SDK's preview agent endpoint.
4. A server-side conversation keeps the history between turns.

To chat with an agent that has already been created, use
[agent_client](../agent_client) instead; it does not create or version the
agent.

## Learn more

- [Quickstart: Create a prompt agent](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
- [Azure AI Projects Python SDK](https://learn.microsoft.com/python/api/overview/azure/ai-projects-readme?view=azure-python)

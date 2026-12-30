# azure-ai-code-samples

Code samples for building with Microsoft Foundry. Each script is self-contained,
with a short note at the top saying what it does and how to run it.

## Samples

Each folder with a `requirements.txt` is a separate project, grouped by what it
demonstrates. It has its own README, dependencies and `.env.example`.

- `openai_sdk` folders and files use the OpenAI SDK with a Foundry resource's
  OpenAI-compatible endpoint.
- `foundry_sdk`, `foundry_agent.py` and `agents/` use `azure-ai-projects` with a
  Foundry project endpoint.

All samples call the Responses API, except where noted.

### Model calls

| Script                                                                       | What it shows                                |
| ---------------------------------------------------------------------------- | -------------------------------------------- |
| [openai_sdk/responses.py](model_calls/openai_sdk/responses.py)               | A chat with a model.                         |
| [openai_sdk/responses_async.py](model_calls/openai_sdk/responses_async.py)   | The same, async.                             |
| [openai_sdk/chat_completions.py](model_calls/openai_sdk/chat_completions.py) | The same chat with the Chat Completions API. |
| [foundry_sdk/responses.py](model_calls/foundry_sdk/responses.py)             | A chat through a project, without an agent.  |

### Agents

| Script                                    | What it shows                               |
| ----------------------------------------- | ------------------------------------------- |
| [create_agent.py](agents/create_agent.py) | Creates a prompt agent, then chats with it. |
| [call_agent.py](agents/call_agent.py)     | Chats with an agent that already exists.    |

### Tools

| What it shows                                                                  | OpenAI SDK                                            | Foundry agent                                               |
| ------------------------------------------------------------------------------ | ----------------------------------------------------- | ----------------------------------------------------------- |
| Writing and running Python in a sandbox.                                       | [openai_sdk.py](tools/code_interpreter/openai_sdk.py) | [foundry_agent.py](tools/code_interpreter/foundry_agent.py) |
| Questions about your own documents, in [policies](tools/file_search/policies). | [openai_sdk.py](tools/file_search/openai_sdk.py)      | [foundry_agent.py](tools/file_search/foundry_agent.py)      |
| Calling your Python function.                                                  | [openai_sdk.py](tools/function_calling/openai_sdk.py) | [foundry_agent.py](tools/function_calling/foundry_agent.py) |
| Answers from current web results, with citations.                              | [openai_sdk.py](tools/web_search/openai_sdk.py)       | [foundry_agent.py](tools/web_search/foundry_agent.py)       |

### MCP integration

| What it shows                                              | OpenAI SDK                                            | Foundry agent                                               |
| ---------------------------------------------------------- | ----------------------------------------------------- | ----------------------------------------------------------- |
| Microsoft Learn documentation through a remote MCP server. | [openai_sdk.py](mcp_integration/remote/openai_sdk.py) | [foundry_agent.py](mcp_integration/remote/foundry_agent.py) |
| Tools from a local MCP server.                             | [openai_sdk.py](mcp_integration/local/openai_sdk.py)  | [foundry_agent.py](mcp_integration/local/foundry_agent.py)  |

Both local samples need [server.py](mcp_integration/local/server.py), a local MCP
server built with Flask, running in another terminal.

## Prerequisites

- A Microsoft Foundry resource with a deployed model that supports the
  Responses API (and Chat Completions for that sample). Tools such as web search
  also depend on the model and region.
- For the Foundry SDK and agent samples, a Foundry project and access to it.
- For the OpenAI SDK samples without an API key, the Azure AI User or Cognitive
  Services OpenAI User role on the resource.
- Python 3.10 or later, and the Azure CLI for Entra ID sign-in.

## Setup

1. In the project folder you want to run, copy `.env.example` to `.env` and set
   the values it lists:
   - `MODEL_DEPLOYMENT_NAME`: your deployment name, not the model name.
   - `FOUNDRY_OPENAI_ENDPOINT`:
     `https://<resource>.openai.azure.com/openai/v1/`.
   - `FOUNDRY_PROJECT_ENDPOINT`:
     `https://<resource>.services.ai.azure.com/api/projects/<project-name>`.
   - `FOUNDRY_API_KEY` (optional): see [Authentication](#authentication).
   - `FOUNDRY_AGENT_NAME`: the agent to create or call. Use a different name for
     each project, or they add versions to the same agent.

   Scripts use the nearest `.env`, looking in their own folder and then in the
   folders above it.

2. Sign in with `az login`, unless you only run scripts that use your API key.

## Authentication

| Scripts                                                          | With `FOUNDRY_API_KEY` set | Without it |
| ---------------------------------------------------------------- | -------------------------- | ---------- |
| OpenAI SDK samples                                               | API key                    | Entra ID   |
| [foundry_sdk/responses.py](model_calls/foundry_sdk/responses.py) | API key                    | Entra ID   |
| Agent samples: `agents/` and `foundry_agent.py`                  | Entra ID                   | Entra ID   |

The [Agents service doesn't support API keys](https://learn.microsoft.com/azure/foundry/concepts/authentication-authorization-foundry).
Microsoft recommends Entra ID for production.

## Run

Install the project's dependencies, ideally in a virtual environment per project,
then run a script. From the repository root:

```
pip install -r model_calls/openai_sdk/requirements.txt
python model_calls/openai_sdk/responses.py
```

Each project's README has its own setup steps and things to know:

- [model_calls/openai_sdk](model_calls/openai_sdk/README.md)
- [model_calls/foundry_sdk](model_calls/foundry_sdk/README.md)
- [agents](agents/README.md)
- [tools/code_interpreter](tools/code_interpreter/README.md)
- [tools/file_search](tools/file_search/README.md)
- [tools/function_calling](tools/function_calling/README.md)
- [tools/web_search](tools/web_search/README.md)
- [mcp_integration/local](mcp_integration/local/README.md)
- [mcp_integration/remote](mcp_integration/remote/README.md)

Each script starts a chat and suggests a first question. It remembers the
conversation until you type `exit`.

## Learn more

- [Responses API](https://learn.microsoft.com/azure/foundry/openai/how-to/responses)
- [Quickstart: Create a prompt agent](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)

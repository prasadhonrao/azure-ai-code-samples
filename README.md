# azure-ai-code-samples

Code samples for building with Microsoft Foundry, numbered so you can follow them in
order while preparing for
[Exam AI-103: Developing AI Apps and Agents on Azure](https://learn.microsoft.com/credentials/certifications/resources/study-guides/ai-103).
Each script is self-contained, with a short note at the top saying what it does and how
to run it.

## Learning path

Topics are grouped by AI-103 skill area and numbered in the order to follow them.

The samples share one scenario: IT support at Zynsys, a fictional IT company. Its people,
devices, tickets and policies are made up.

### 01 Generative AI and agents

| Topic                                                                                   | What you learn                                                   | Calls a model                                                                                                                                                                                                                                                                                                                                                                                            | Calls an agent                                                                                                                                                     |
| --------------------------------------------------------------------------------------- | ---------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [01-model-calls](01-generative-ai/01-model-calls/README.md)                             | Chat with a model, with the Responses and Chat Completions APIs. | [responses.py](01-generative-ai/01-model-calls/responses.py), [responses_async.py](01-generative-ai/01-model-calls/responses_async.py), [chat_completions.py](01-generative-ai/01-model-calls/chat_completions.py), [responses_project_endpoint.py](01-generative-ai/01-model-calls/responses_project_endpoint.py), [responses_foundry_sdk.py](01-generative-ai/01-model-calls/responses_foundry_sdk.py) |                                                                                                                                                                    |
| [02-agents](01-generative-ai/02-agents/README.md)                                       | Create an agent, then call it by name.                           |                                                                                                                                                                                                                                                                                                                                                                                                          | [create_agent.py](01-generative-ai/02-agents/create_agent.py), [call_agent.py](01-generative-ai/02-agents/call_agent.py)                                           |
| [03-tools/01-code-interpreter](01-generative-ai/03-tools/01-code-interpreter/README.md) | Let the model write and run Python in a sandbox.                 | [model.py](01-generative-ai/03-tools/01-code-interpreter/model.py)                                                                                                                                                                                                                                                                                                                                       | [agent.py](01-generative-ai/03-tools/01-code-interpreter/agent.py)                                                                                                 |
| [03-tools/02-web-search](01-generative-ai/03-tools/02-web-search/README.md)             | Answer from current web results, with citations.                 | [model.py](01-generative-ai/03-tools/02-web-search/model.py)                                                                                                                                                                                                                                                                                                                                             | [agent.py](01-generative-ai/03-tools/02-web-search/agent.py)                                                                                                       |
| [03-tools/03-file-search](01-generative-ai/03-tools/03-file-search/README.md)           | Answer from your own documents.                                  | [model.py](01-generative-ai/03-tools/03-file-search/model.py)                                                                                                                                                                                                                                                                                                                                            | [agent.py](01-generative-ai/03-tools/03-file-search/agent.py)                                                                                                      |
| [03-tools/04-function-calling](01-generative-ai/03-tools/04-function-calling/README.md) | Let the model call your Python function.                         | [model.py](01-generative-ai/03-tools/04-function-calling/model.py)                                                                                                                                                                                                                                                                                                                                       | [agent.py](01-generative-ai/03-tools/04-function-calling/agent.py)                                                                                                 |
| [03-tools/05-azure-ai-search](01-generative-ai/03-tools/05-azure-ai-search/README.md)   | Answer from your own search index, with citations.               |                                                                                                                                                                                                                                                                                                                                                                                                          | [create_index.py](01-generative-ai/03-tools/05-azure-ai-search/create_index.py), [agent.py](01-generative-ai/03-tools/05-azure-ai-search/agent.py)                 |
| [03-tools/06-openapi](01-generative-ai/03-tools/06-openapi/README.md)                   | Call a REST API described by an OpenAPI file.                    |                                                                                                                                                                                                                                                                                                                                                                                                          | [agent.py](01-generative-ai/03-tools/06-openapi/agent.py)                                                                                                          |
| [03-tools/07-image-generation](01-generative-ai/03-tools/07-image-generation/README.md) | Create images in a chat.                                         | [model.py](01-generative-ai/03-tools/07-image-generation/model.py)                                                                                                                                                                                                                                                                                                                                       | [agent.py](01-generative-ai/03-tools/07-image-generation/agent.py)                                                                                                 |
| [03-tools/08-memory](01-generative-ai/03-tools/08-memory/README.md)                     | Remember facts about a person across conversations.              |                                                                                                                                                                                                                                                                                                                                                                                                          | [agent.py](01-generative-ai/03-tools/08-memory/agent.py)                                                                                                           |
| [03-tools/09-agent-to-agent](01-generative-ai/03-tools/09-agent-to-agent/README.md)     | Let one agent ask another for help.                              |                                                                                                                                                                                                                                                                                                                                                                                                          | [create_security_agent.py](01-generative-ai/03-tools/09-agent-to-agent/create_security_agent.py), [agent.py](01-generative-ai/03-tools/09-agent-to-agent/agent.py) |
| [04-mcp/01-remote](01-generative-ai/04-mcp/01-remote/README.md)                         | Use tools from a public MCP server.                              | [model.py](01-generative-ai/04-mcp/01-remote/model.py)                                                                                                                                                                                                                                                                                                                                                   | [agent.py](01-generative-ai/04-mcp/01-remote/agent.py)                                                                                                             |
| [04-mcp/02-local](01-generative-ai/04-mcp/02-local/README.md)                           | Connect once to an MCP server and use all its tools.             | [model.py](01-generative-ai/04-mcp/02-local/model.py)                                                                                                                                                                                                                                                                                                                                                    | [agent.py](01-generative-ai/04-mcp/02-local/agent.py)                                                                                                              |

### Model or agent

Folders are named after what you learn. In `03-tools` and `04-mcp`, scripts are named
after what they call. Some tools only work with agents, so those topics have no
`model.py`:

| Script     | Calls            | SDK         | Endpoint     | Sign-in             | Choose it for                                                    |
| ---------- | ---------------- | ----------- | ------------ | ------------------- | ---------------------------------------------------------------- |
| `model.py` | A model directly | OpenAI SDK  | Azure OpenAI | API key or Entra ID | OpenAI models with standard tools, and the best latency.         |
| `agent.py` | A saved agent    | Foundry SDK | Project      | Entra ID            | Saved agents, Foundry-specific tools, or data kept in a project. |

Everything in `01-model-calls` calls a model, and everything in `02-agents` calls an
agent. Two of the model scripts use the project endpoint, with only Entra ID, so you can
compare: `responses_project_endpoint.py` with the OpenAI SDK, and
`responses_foundry_sdk.py` with the Foundry SDK.

For every combination of SDK, endpoint and sign-in, see
[Which combinations work](#which-combinations-work).

Each topic has one `.env.example` and one `requirements.txt` for all its scripts. The
`.env.example` says which script uses each value, so you can ignore the ones you don't
need.

The Foundry SDK creates its chat client with `get_openai_client()`, so those scripts
also use OpenAI-style calls such as `responses.create`, but through your project.

### Exam coverage

| Folder                               | AI-103 skill area                                   | Weight | Topics  |
| ------------------------------------ | --------------------------------------------------- | ------ | ------- |
| [01-generative-ai](01-generative-ai) | Implement generative AI and agentic solutions       | 30–35% | 13      |
| `02-computer-vision`                 | Implement computer vision solutions                 | 10–15% | Planned |
| `03-text-analysis`                   | Implement text analysis solutions, including speech | 10–15% | Planned |
| `04-information-extraction`          | Implement information extraction solutions          | 10–15% | Planned |
| `05-plan-and-manage`                 | Plan and manage an Azure AI solution                | 25–30% | Planned |

"Plan and manage" comes first in the study guide. It's last here because tasks such as
monitoring and evaluation need an app to work on.

The topics cover part of their area, not every skill in it. Weights are from the study
guide for skills measured as of April 16, 2026.

### Add a topic

1. In the folder for its skill area, create a folder with the next number and a name
   that says what it demonstrates, such as `03-text-analysis/01-sentiment`. Numbers
   start at 01 in each folder. Group related topics in a folder of their own, such as
   `03-tools` or `04-mcp`.
2. Add the scripts. If a topic can be called both ways, name them `model.py` and
   `agent.py`. Don't repeat the folder name in a script's name. Keep to the Zynsys IT
   support scenario, and start instructions with "You are an IT support assistant for
   Zynsys, an IT company."
3. Add one `.env.example` and one `requirements.txt` for the topic. In `.env.example`, say
   which script uses each value.
4. Put sample files, such as images or audio, in the topic folder. Never use code or files
   from another topic. Copy them instead, so that each topic works on its own.
5. Add a README for the topic, then update the tables above.

## Which combinations work

Entra ID works for every combination that's possible. API keys work for calling models,
but never for agents.

| You call | Endpoint     | SDK         | API key | Entra ID | In this repository                                |
| -------- | ------------ | ----------- | ------- | -------- | ------------------------------------------------- |
| A model  | Azure OpenAI | OpenAI SDK  | Yes     | Yes      | `model.py`, and three scripts in `01-model-calls` |
| A model  | Project      | Foundry SDK | See ¹   | Yes      | `responses_foundry_sdk.py`                        |
| A model  | Project      | OpenAI SDK  | See ¹   | Yes      | `responses_project_endpoint.py`                   |
| An agent | Project      | Foundry SDK | No      | Yes      | `agent.py`, and both scripts in `02-agents`       |
| An agent | Project      | OpenAI SDK  | No      | Yes      | Not used²                                         |
| An agent | Azure OpenAI | Either      | No      | No       | Not possible: agents are in a project             |

¹ Microsoft lists API keys as supported for model calls, but its project endpoint
examples use Entra ID, so these samples do too. API keys aren't tested here.

² You would have to build the agent's URL and headers yourself, which the Foundry SDK
does for you.

To choose, ask two questions:

1. **Are you calling a model or an agent?** Agents need the project endpoint and
   Entra ID, so start from an `agent.py` script.
2. **If it's a model, do you need project features?** These include Foundry-specific
   tools, other Foundry models, and data kept in a project. If so, start from
   `responses_foundry_sdk.py`. If not, start from a `model.py` script.

## Prerequisites

- A Microsoft Foundry resource with a deployed model that supports the
  Responses API (and Chat Completions for that sample). Tools such as web search
  also depend on the model and region.
- For agents, and other scripts that use the project endpoint, a Foundry project and
  access to it.
- For scripts that use the Azure OpenAI endpoint without an API key, the Foundry User
  (previously Azure AI User) or Cognitive Services OpenAI User role on the resource.
- For some tools, more Azure resources. Each topic's README has the details:

  | Topic                          | Also needs                                        |
  | ------------------------------ | ------------------------------------------------- |
  | `03-tools/05-azure-ai-search`  | An Azure AI Search service and a connection       |
  | `03-tools/06-openapi`          | A project connection                              |
  | `03-tools/07-image-generation` | An image model deployment                         |
  | `03-tools/08-memory`           | An embedding model deployment                     |
  | `03-tools/09-agent-to-agent`   | A project connection, and the Azure Developer CLI |

- Python 3.10 or later, and the Azure CLI for Entra ID sign-in.

## Setup

1. In the topic folder, copy `.env.example` to `.env` and set the values for the script
   you want to run:

   | Variable                | Used by                    | Value                                                                  |
   | ----------------------- | -------------------------- | ---------------------------------------------------------------------- |
   | `PROJECT_ENDPOINT`      | Scripts that call an agent | `https://<resource>.services.ai.azure.com/api/projects/<project-name>` |
   | `AZURE_OPENAI_ENDPOINT` | Scripts that call a model  | `https://<resource>.openai.azure.com/openai/v1/`                       |
   | `API_KEY`               | Scripts that call a model  | Optional. See [Authentication](#authentication).                       |
   | `MODEL_DEPLOYMENT_NAME` | Almost all scripts         | Your deployment name, not the model name.                              |
   | `FOUNDRY_AGENT_NAME`    | Scripts that call an agent | The agent to create or call.                                           |

   `responses_project_endpoint.py` and `responses_foundry_sdk.py` call a model, but use
   `PROJECT_ENDPOINT` instead of `AZURE_OPENAI_ENDPOINT` and `API_KEY`.

   Some tools need more, such as a search index or a second model. Their READMEs list the
   extra values and setup.

   `AZURE_OPENAI_ENDPOINT`, `PROJECT_ENDPOINT` and `API_KEY` match the labels in the
   Foundry portal: Azure OpenAI endpoint, Project endpoint and API key. Copy each value
   from there.

   A variable already set on your computer overrides the same name in `.env`.

   Scripts use only the nearest `.env`, looking in their own folder and then in the
   folders above it. To avoid repeating values, you can put one `.env` with all of them
   in the repository root instead. The agent samples then add versions to the same
   agent.

2. Sign in with `az login`, unless you only run scripts that use your API key.

## Authentication

| Scripts                                        | With `API_KEY` set | Without it |
| ---------------------------------------------- | ------------------ | ---------- |
| Call a model through the Azure OpenAI endpoint | API key            | Entra ID   |
| Call a model through the project endpoint      | Entra ID           | Entra ID   |
| Call an agent                                  | Entra ID           | Entra ID   |

The [Agents service doesn't support API keys](https://learn.microsoft.com/azure/foundry/concepts/authentication-authorization-foundry).
Microsoft recommends Entra ID for production.

## Run

Install the dependencies for the topic, ideally in its own virtual environment,
then run a script. From the repository root:

```
pip install -r 01-generative-ai/01-model-calls/requirements.txt
python 01-generative-ai/01-model-calls/responses.py
```

Each topic's README has its setup steps and things to know.

Most scripts start a chat and suggest a first question. They remember the conversation
until you type `exit`. Two scripts only do setup, so run them before `agent.py` in the
same folder: `create_index.py` and `create_security_agent.py`.

## Learn more

- [Responses API](https://learn.microsoft.com/azure/foundry/openai/how-to/responses)
- [Quickstart: Create a prompt agent](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)

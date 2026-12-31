# azure-ai-code-samples

Code samples for building with Microsoft Foundry, numbered so you can follow them in
order while preparing for
[Exam AI-103: Developing AI Apps and Agents on Azure](https://learn.microsoft.com/credentials/certifications/resources/study-guides/ai-103).
Each script is self-contained, with a short note at the top saying what it does and how
to run it.

## Learning path

Topics are grouped by AI-103 skill area and numbered in the order to follow them.

### 01 Generative AI and agents

| Topic                                                                             | What you learn                                                   | OpenAI SDK                                                                                                                                                                                                                                          | Foundry SDK                                                                                                                                      |
| --------------------------------------------------------------------------------- | ---------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| [01-model-calls](01-generative-ai/01-model-calls/README.md)                       | Chat with a model, with the Responses and Chat Completions APIs. | [responses.py](01-generative-ai/01-model-calls/openai_sdk/responses.py), [responses_async.py](01-generative-ai/01-model-calls/openai_sdk/responses_async.py), [chat_completions.py](01-generative-ai/01-model-calls/openai_sdk/chat_completions.py), [responses_project_endpoint.py](01-generative-ai/01-model-calls/openai_sdk/responses_project_endpoint.py) | [responses.py](01-generative-ai/01-model-calls/foundry_sdk/responses.py)                                                                         |
| [02-agents](01-generative-ai/02-agents/README.md)                                 | Create an agent, then call it by name.                           |                                                                                                                                                                                                                                                     | [create_agent.py](01-generative-ai/02-agents/foundry_sdk/create_agent.py), [call_agent.py](01-generative-ai/02-agents/foundry_sdk/call_agent.py) |
| [03-tools-code-interpreter](01-generative-ai/03-tools-code-interpreter/README.md) | Let the model write and run Python in a sandbox.                 | [code_interpreter.py](01-generative-ai/03-tools-code-interpreter/openai_sdk/code_interpreter.py)                                                                                                                                                    | [code_interpreter_agent.py](01-generative-ai/03-tools-code-interpreter/foundry_sdk/code_interpreter_agent.py)                                    |
| [04-tools-web-search](01-generative-ai/04-tools-web-search/README.md)             | Answer from current web results, with citations.                 | [web_search.py](01-generative-ai/04-tools-web-search/openai_sdk/web_search.py)                                                                                                                                                                      | [web_search_agent.py](01-generative-ai/04-tools-web-search/foundry_sdk/web_search_agent.py)                                                      |
| [05-tools-file-search](01-generative-ai/05-tools-file-search/README.md)           | Answer from your own documents.                                  | [file_search.py](01-generative-ai/05-tools-file-search/openai_sdk/file_search.py)                                                                                                                                                                   | [file_search_agent.py](01-generative-ai/05-tools-file-search/foundry_sdk/file_search_agent.py)                                                   |
| [06-tools-function-calling](01-generative-ai/06-tools-function-calling/README.md) | Let the model call your Python function.                         | [function_calling.py](01-generative-ai/06-tools-function-calling/openai_sdk/function_calling.py)                                                                                                                                                    | [function_calling_agent.py](01-generative-ai/06-tools-function-calling/foundry_sdk/function_calling_agent.py)                                    |
| [07-mcp-remote](01-generative-ai/07-mcp-remote/README.md)                         | Use tools from a public MCP server.                              | [remote_mcp.py](01-generative-ai/07-mcp-remote/openai_sdk/remote_mcp.py)                                                                                                                                                                            | [remote_mcp_agent.py](01-generative-ai/07-mcp-remote/foundry_sdk/remote_mcp_agent.py)                                                            |
| [08-mcp-local](01-generative-ai/08-mcp-local/README.md)                           | Use tools from an MCP server on your computer.                   | [local_mcp.py](01-generative-ai/08-mcp-local/openai_sdk/local_mcp.py)                                                                                                                                                                               | [local_mcp_agent.py](01-generative-ai/08-mcp-local/foundry_sdk/local_mcp_agent.py)                                                               |

### Two ways to connect

Each topic has a folder for each way of connecting to Foundry:

| Folder        | Endpoint              | Calls                                                      | Sign-in             | Choose it for                                                                          |
| ------------- | --------------------- | ---------------------------------------------------------- | ------------------- | -------------------------------------------------------------------------------------- |
| `openai_sdk`  | Azure OpenAI endpoint | A model directly                                           | API key or Entra ID | OpenAI models with standard tools, and the best latency.                               |
| `foundry_sdk` | Project endpoint      | A saved agent (a model directly in `01-model-calls` only) | Entra ID            | Saved agents, Foundry-specific tools, other Foundry models, or data kept in a project. |

One script is an exception:
[responses_project_endpoint.py](01-generative-ai/01-model-calls/openai_sdk/responses_project_endpoint.py)
uses the OpenAI SDK with the project endpoint, and only Entra ID.

For every combination of SDK, endpoint and sign-in, see
[Which combinations work](#which-combinations-work).

Each SDK folder has its own `.env.example` and `requirements.txt`, listing only what its
scripts need. Files that both use, such as sample documents, sit next to them in the
topic folder.

The Foundry SDK creates its chat client with `get_openai_client()`, so those scripts
also use OpenAI-style calls such as `responses.create`, but through your project.

### Exam coverage

| Folder                               | AI-103 skill area                                   | Weight | Topics  |
| ------------------------------------ | --------------------------------------------------- | ------ | ------- |
| [01-generative-ai](01-generative-ai) | Implement generative AI and agentic solutions       | 30–35% | 8       |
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
   start at 01 in each area.
   Start related topics with the same word, such as `tools-` or `mcp-`.
2. Add a folder inside it for each SDK, with its own `.env.example` and
   `requirements.txt`. For a service with its own SDK, name the folder after that SDK,
   such as `speech_sdk`.
3. Put sample files, such as images or audio, in the topic folder.
4. Add a README for the topic, then update the tables above.

## Which combinations work

Entra ID works for every combination that's possible. API keys work for calling models,
but never for agents.

| You call | Endpoint     | SDK         | API key | Entra ID | In this repository                    |
| -------- | ------------ | ----------- | ------- | -------- | ------------------------------------- |
| A model  | Azure OpenAI | OpenAI SDK  | Yes     | Yes      | `openai_sdk`                          |
| A model  | Project      | Foundry SDK | See ¹   | Yes      | `foundry_sdk` in `01-model-calls`     |
| A model  | Project      | OpenAI SDK  | See ¹   | Yes      | `responses_project_endpoint.py`       |
| An agent | Project      | Foundry SDK | No      | Yes      | `foundry_sdk` in all the other topics |
| An agent | Project      | OpenAI SDK  | No      | Yes      | Not used²                             |
| An agent | Azure OpenAI | Either      | No      | No       | Not possible: agents are in a project |

¹ Microsoft lists API keys as supported for model calls, but its project endpoint
examples use Entra ID, so these samples do too. API keys aren't tested here.

² You would have to build the agent's URL and headers yourself, which the Foundry SDK
does for you.

To choose, ask two questions:

1. **Are you calling a model or an agent?** Agents need the project endpoint and
   Entra ID, so use `foundry_sdk`.
2. **If it's a model, do you need project features?** These include Foundry-specific
   tools, other Foundry models, and data kept in a project. If so, use `foundry_sdk`.
   If not, use `openai_sdk`.

## Prerequisites

- A Microsoft Foundry resource with a deployed model that supports the
  Responses API (and Chat Completions for that sample). Tools such as web search
  also depend on the model and region.
- For the Foundry SDK and agent samples, a Foundry project and access to it.
- For the OpenAI SDK samples without an API key, the Azure AI User or Cognitive
  Services OpenAI User role on the resource.
- Python 3.10 or later, and the Azure CLI for Entra ID sign-in.

## Setup

1. In the SDK folder you want to run, copy `.env.example` to `.env` and set
   the values it lists:

   | Variable                | Used in                                   | Value                                                                  |
   | ----------------------- | ----------------------------------------- | ---------------------------------------------------------------------- |
   | `MODEL_DEPLOYMENT_NAME` | Both                                      | Your deployment name, not the model name.                              |
   | `AZURE_OPENAI_ENDPOINT` | `openai_sdk`                              | `https://<resource>.openai.azure.com/openai/v1/`                       |
   | `PROJECT_ENDPOINT`      | `foundry_sdk`, and one `openai_sdk` script | `https://<resource>.services.ai.azure.com/api/projects/<project-name>` |
   | `FOUNDRY_AGENT_NAME`    | `foundry_sdk`, except `01-model-calls`    | The agent to create or call.                                           |
   | `API_KEY`               | `openai_sdk`                              | Optional. See [Authentication](#authentication).                       |

   `AZURE_OPENAI_ENDPOINT`, `PROJECT_ENDPOINT` and `API_KEY` match the labels in the
   Foundry portal: Azure OpenAI endpoint, Project endpoint and API key. Copy each value
   from there.

   A variable already set on your computer overrides the same name in `.env`.

   Scripts use only the nearest `.env`, looking in their own folder and then in the
   folders above it. To avoid repeating values, you can put one `.env` with all of them
   in the repository root instead. The agent samples then add versions to the same
   agent.

2. Sign in with `az login`, unless you only run `openai_sdk` scripts with an API key.

## Authentication

| Scripts       | With `API_KEY` set | Without it |
| ------------- | ------------------ | ---------- |
| `openai_sdk`  | API key            | Entra ID   |
| `foundry_sdk` | Entra ID           | Entra ID   |

`responses_project_endpoint.py` in `openai_sdk` also always uses Entra ID.

The [Agents service doesn't support API keys](https://learn.microsoft.com/azure/foundry/concepts/authentication-authorization-foundry).
Microsoft recommends Entra ID for production.

## Run

Install the dependencies for the SDK folder, ideally in its own virtual environment,
then run a script. From the repository root:

```
pip install -r 01-generative-ai/01-model-calls/openai_sdk/requirements.txt
python 01-generative-ai/01-model-calls/openai_sdk/responses.py
```

Each topic's README has its setup steps and things to know.

Each script starts a chat and suggests a first question. It remembers the
conversation until you type `exit`.

## Learn more

- [Responses API](https://learn.microsoft.com/azure/foundry/openai/how-to/responses)
- [Quickstart: Create a prompt agent](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)

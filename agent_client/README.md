# Agent Client

[agent_client.py](agent_client.py) talks to a saved Foundry prompt agent by
name. It opens a conversation and sends your messages from a prompt loop. The
agent supplies the model, instructions, and tools, so each request carries only
the conversation ID and your new message.

By default it connects to an agent named `it-support-agent`.

## Project endpoint, not the OpenAI endpoint

Agents are project resources, so this sample uses the Foundry **project
endpoint** through `AIProjectClient`. The resource-level
`.openai.azure.com/openai/v1/` endpoint that [chat_client](../chat_client) uses
cannot find a saved agent. It treats the request as a plain model call and fails
with `Missed model deployment`.

## Prerequisites

- A prompt agent in your Foundry project, created in the portal or with the
  [prompt_agent](../prompt_agent) sample.
- Python 3.9 or later and the Azure CLI.
- Access to the Foundry project for the identity you sign in with. Sign-in must
  be allowed to use the project endpoint.

## Setup

From the repository root:

1. Install dependencies: `pip install -r agent_client/requirements.txt`.
2. Create `agent_client/.env` (or `.env` in the repository root) and set:
   - `FOUNDRY_PROJECT_ENDPOINT`: your project endpoint, in the form
     `https://<resource>.services.ai.azure.com/api/projects/<project-name>`.
     Copy it from the project's overview page in the Foundry portal.
   - `FOUNDRY_AGENT_NAME` (optional): the agent name. Defaults to
     `it-support-agent`.
3. Sign in with `az login`.

A line that starts with `#` in `.env` is ignored, so make sure the lines above
are not commented out. See [.env.example](../.env.example).

## Run

```
python agent_client/agent_client.py
```

Type a message at the `you >` prompt, for example:

```
What is the software installation policy?
```

| Command | Effect |
| --- | --- |
| `reset` | Starts a new conversation. |
| `quit` or `exit` | Exits. |

Follow-up questions remember earlier ones because they share a conversation.

## Notes

- Compare this with [chat_client](../chat_client): there you send a model name
  and instructions with every request. Here the agent owns both.
- If the agent name or your access is wrong, the script exits at startup with a
  short message. A failed request prints `Request failed: ...` and you can
  continue.
- To change the agent's behavior, edit the agent in Foundry. Changing this
  script does not change its instructions or tools.
- To create or update the agent from code before connecting, use
  [prompt_agent](../prompt_agent).

## Learn more

- [Agents, conversations, and responses](https://learn.microsoft.com/azure/foundry/agents/concepts/runtime-components)
- [Quickstart: Create a prompt agent](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)

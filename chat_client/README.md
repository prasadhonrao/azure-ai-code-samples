# Chat Client

A minimal multi-turn chat client for Microsoft Foundry's OpenAI-compatible
Responses API, in two versions:

- [chat_client.py](chat_client.py): synchronous.
- [chat_client_async.py](chat_client_async.py): the same behavior built on
  `AsyncOpenAI` and the async Azure Identity classes.

Conversation state is kept on the server. Each turn sends only the new message
plus the previous response ID, and the service rebuilds the earlier context. The
client holds no transcript.

## Prerequisites

- A Foundry resource with a deployed model that supports the Responses API.
- Python 3.9 or later and the Azure CLI.
- The Azure AI User or Cognitive Services OpenAI User role on the Foundry
  resource.

## Setup

From the repository root:

1. Install dependencies: `pip install -r chat_client/requirements.txt`.
2. Copy `.env.example` to `.env` and set:
   - `FOUNDRY_OPENAI_ENDPOINT`: your resource's OpenAI-compatible endpoint,
     ending in `/openai/v1/`.
   - `MODEL_DEPLOYMENT_NAME`: your deployment name (not the model name).
3. Sign in with `az login`.

## Run

```
python chat_client/chat_client.py
```

or the async version:

```
python chat_client/chat_client_async.py
```

Type a message at the `you >` prompt. Follow-up questions remember earlier ones.

| Command | Effect |
| --- | --- |
| `reset` | Starts a new thread and clears the context. |
| `quit` or `exit` | Exits. |

## Customize

Edit `INSTRUCTIONS` in the script to change the assistant's behavior. It is a
support assistant for a fictional outdoor equipment company by default.

## Notes

- `instructions` are resent on every turn. `previous_response_id` carries the
  message history forward but not the instructions from earlier responses.
- Authentication uses Microsoft Entra ID, not API keys. The token provider is
  passed as `api_key`, and the OpenAI SDK refreshes the token automatically.
- Stored responses are retained by the service. See the Responses API
  documentation for retention details.

## Learn more

- [Responses API](https://learn.microsoft.com/azure/foundry/openai/how-to/responses)

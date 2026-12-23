# Web Search

[web_search.py](web_search.py) uses the `web_search` tool to ground an answer in
current information from the public web. It prints the answer and the URLs the
model cited.

## Prerequisites

- A Foundry resource with a model deployment that supports the Responses API
  and web search.
- Python 3.9 or later and the Azure CLI.
- The Azure AI User or Cognitive Services OpenAI User role on the Foundry
  resource.
- Web search must not be blocked at the subscription level. If requests fail
  after you enable it, ask an administrator to check the policy.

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
python tools/web_search/web_search.py
```

The sample asks for recent developments in renewable energy. Edit the `input`
text in the script to search for something else.

## Notes

- Web search can incur charges, and data may be sent outside the Azure
  compliance boundary. Do not put sensitive information in prompts.
- Treat search results as untrusted input before using them elsewhere.
- If no sources are listed, the model did not cite any. Ask for a topic that
  needs current information.

## Learn more

- [Web search with the Responses API](https://learn.microsoft.com/azure/foundry/openai/how-to/web-search)

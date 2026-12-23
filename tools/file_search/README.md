# File Search

[file_search.py](file_search.py) uploads every file in [policies](policies) to a
vector store, then lets you type questions and answers them from those files. It
shows which file each answer came from.

## Prerequisites

- A Foundry resource with a model deployment that supports the Responses API
  and file search.
- Python 3.9 or later and the Azure CLI.
- The Azure AI User or Cognitive Services OpenAI User role on the Foundry
  resource, with permission to upload files and create vector stores.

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
python tools/file_search/file_search.py
```

Type a question at the `you >` prompt, for example:

```
How long do I have to return a Summit X2 backpack?
```

Type `quit` to exit. Each question is answered independently, so follow-ups do
not remember earlier questions.

## Use your own documents

Add files to the [policies](policies) folder before running. The sample
uploads all of them. See the Microsoft documentation for supported file types.

## Notes

- When you quit, the sample deletes the vector store and the files it uploaded.
  If it is killed abruptly, delete leftover vector stores and files in the
  Foundry portal.
- `sources > none` means the answer was not drawn from your files.
- File search incurs charges beyond token usage.

## Learn more

- [File search tool](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search)

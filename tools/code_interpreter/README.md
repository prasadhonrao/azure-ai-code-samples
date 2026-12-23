# Code Interpreter

[code_interpreter.py](code_interpreter.py) asks a deployed model to write and
run Python in a Foundry-managed sandbox. It prints the Python the model
generated and its final answer.

## Prerequisites

- A Foundry resource with a model deployment that supports the Responses API
  and Code Interpreter in your region.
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
python tools/code_interpreter/code_interpreter.py
```

The sample asks for the mean and median of a short list of numbers. Edit the
`input` text in the script to try your own calculation.

## Notes

- Code Interpreter sessions incur charges beyond token usage.
- The sample exits with a message if the model answers without running code.
  Rerun it, or make the prompt explicitly ask to use Python.

## Learn more

- [Code Interpreter with Foundry agents](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter)
- [Responses API](https://learn.microsoft.com/azure/foundry/openai/how-to/responses)

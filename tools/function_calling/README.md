# Function Calling

[function_calling.py](function_calling.py) gives the model one Python function,
`get_order_status`, backed by made-up data. The model never runs code itself:

1. The script sends your question and a description of the function.
2. The model asks for the function with JSON arguments, and the script runs it.
3. The script sends the result back, and the model writes the answer.

## Prerequisites

- A Foundry resource with a model deployment that supports the Responses API
  and function calling.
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
python tools/function_calling/function_calling.py
```

Type questions at the `>` prompt, for example:

```
Where is order GL-1001?
```

The sample orders are `GL-1001` and `GL-1002`. The script prints each function
call, such as `get_order_status({"order_id":"GL-1001"})`, followed by the
answer. If the model doesn't need the function, only its reply is printed.
Follow-up questions remember earlier ones. Type `quit` or press Enter on an empty
line to stop.

## Notes

- Function calling adds no charges beyond normal token usage.
- To keep the example short, it handles one round of calls to one function per
  question and has no error handling. An app with several functions should pick
  the function by `item.name`, and repeat steps 2 and 3 while the model keeps
  asking.

## Learn more

- [Function calling in the Responses API](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#function-calling)

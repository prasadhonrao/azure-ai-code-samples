# Function Calling

[function_calling.py](function_calling.py) gives the model two Python
functions, `get_order_status` and `get_stock_level`, backed by made-up data. The
model never runs code itself: it asks for a function by name with JSON
arguments, the script runs it, and the result goes back so the model can write
the answer.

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

Type questions at the `you >` prompt, for example:

```
Where is order GL-1001? Is the Trailblazer tent in stock?
```

Each function call is printed, such as
`[function] get_order_status({"order_id":"GL-1001"})`, so you can see the
exchange. Follow-up questions remember earlier ones. Type `reset` to start over
or `quit` to exit.

## Add your own function

1. Write a Python function that returns a dict.
2. Add it to `FUNCTIONS`, which maps names to functions.
3. Describe it in `TOOLS` with a JSON schema. The model only sees this
   description, so make it clear.

## Notes

- Function calling adds no charges beyond normal token usage.
- Errors, including unknown functions or bad arguments, are returned to the
  model as results so it can explain or retry.
- One question can trigger at most five rounds of function calls.

## Learn more

- [Function calling in the Responses API](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#function-calling)

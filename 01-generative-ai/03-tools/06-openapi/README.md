# OpenAPI

Let an agent call a REST API. You describe the API in an OpenAPI file, and Azure makes the
calls, so your script has no code for them. If the API is only reachable from your
computer, use [function calling](../04-function-calling/README.md) instead.

The sample uses [endoflife.date](https://endoflife.date), a free public API, to answer
when software stops being supported.

This tool belongs to Foundry agents, so there's no `model.py` version.

## Files

| File                                             | What it does                                                     |
| ------------------------------------------------ | ---------------------------------------------------------------- |
| [agent.py](agent.py)                             | Saves the API as a tool in an agent.                             |
| [product_lifecycle.json](product_lifecycle.json) | Describes the API: its address, one operation and its parameter. |
| [connection.json](connection.json)               | Settings for the project connection you create below.            |

## Set up

From this folder, run:

```
pip install -r requirements.txt
cp .env.example .env
```

Then set the values in `.env`:

| Variable                  | Value                                                                  |
| ------------------------- | ---------------------------------------------------------------------- |
| `PROJECT_ENDPOINT`        | `https://<resource>.services.ai.azure.com/api/projects/<project-name>` |
| `OPENAPI_CONNECTION_NAME` | The connection you create below.                                       |
| `MODEL_DEPLOYMENT_NAME`   | Your deployment name, not the model name.                              |
| `FOUNDRY_AGENT_NAME`      | A name for the agent it creates.                                       |

Run `az login`. See the [main README](../../../README.md#prerequisites) for prerequisites
and roles.

The tool needs a project connection, even though this API has no sign-in. Creating one
takes the **Foundry Project Manager** role. Replace the four placeholders, then run this
from this folder:

```
az rest --method put --url "https://management.azure.com/subscriptions/<subscription-id>/resourceGroups/<resource-group>/providers/Microsoft.CognitiveServices/accounts/<resource>/projects/<project-name>/connections/zynsys-product-lifecycle?api-version=2025-06-01" --body "@connection.json"
```

## Run

```
python agent.py
```

Try: _When does support end for Windows Server 2016?_ Type `exit` to quit.

## Use your own API

- Give each operation an `operationId`, using only letters, `-` and `_`.
- Write clear descriptions. The model uses them to choose an operation and its values.
- If the API needs a key, store it in the project connection, never in the OpenAPI file.
  The file also needs `securitySchemes` and `security` sections. See the
  [tool documentation](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi).

## Good to know

- Your prompts can influence what's sent to the API, so don't include secrets.
- `product_lifecycle.json` lists the products the agent can look up. To add one, use its
  ID from endoflife.date.
- Each run of `agent.py` adds a new version of the agent, which stays in your project
  after the script ends.
- Agents don't accept API keys, so `agent.py` always uses Entra ID.
- The [local MCP server](../../04-mcp/02-local/README.md) offers this same tool to any
  agent that connects to it.

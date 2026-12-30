# Remote MCP server

Give a model tools from a public Model Context Protocol (MCP) server. The samples
use the Microsoft Learn server to answer questions from Microsoft documentation.

Azure connects to the server and runs its tools, so your script has no tool code. If
the server runs on your own computer, see the
[local MCP sample](../local/README.md) instead.

## Scripts

| Script                               | What it shows                                   |
| ------------------------------------ | ----------------------------------------------- |
| [openai_sdk.py](openai_sdk.py)       | Sends the MCP server details with each request. |
| [foundry_agent.py](foundry_agent.py) | Saves the MCP server in an agent.               |

## Set up

From this folder:

```
pip install -r requirements.txt
cp .env.example .env
```

Then set these values in `.env`:

| Variable                   | Used by            | Value                                                                  |
| -------------------------- | ------------------ | ---------------------------------------------------------------------- |
| `MODEL_DEPLOYMENT_NAME`    | Both               | Your deployment name, not the model name.                              |
| `FOUNDRY_OPENAI_ENDPOINT`  | `openai_sdk.py`    | `https://<resource>.openai.azure.com/openai/v1/`                       |
| `FOUNDRY_API_KEY`          | `openai_sdk.py`    | Optional. Without it, the script uses Entra ID.                        |
| `FOUNDRY_PROJECT_ENDPOINT` | `foundry_agent.py` | `https://<resource>.services.ai.azure.com/api/projects/<project-name>` |
| `FOUNDRY_AGENT_NAME`       | `foundry_agent.py` | A name for the agent it creates.                                       |

Run `az login` unless you only use `openai_sdk.py` with an API key. See the
[main README](../../README.md#prerequisites) for prerequisites and roles.

## Run

```
python openai_sdk.py
python foundry_agent.py
```

Try: _How do Azure Functions managed identities work? Include source links._ Type
`exit` to quit.

## Good to know

- Don't put secrets in your prompts, because they can reach the MCP server.
- The scripts approve every tool call automatically (`require_approval` is
  `never`). Only do this with servers you trust.
- `allowed_tools` limits the model to two tools: searching the documentation and
  fetching a page.
- Each run of `foundry_agent.py` adds a new version of the agent, which stays in
  your project after the script ends.

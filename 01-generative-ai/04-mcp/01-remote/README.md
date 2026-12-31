# Remote MCP server

Give a model tools from a public Model Context Protocol (MCP) server. The samples
use the Microsoft Learn server to answer questions from Microsoft documentation.

Azure connects to the server and runs its tools, so your script has no tool code. If
the server runs on your own computer, see [local MCP server](../02-local/README.md).

## Scripts

| Script                                     | Calls    | What it shows                                   |
| ------------------------------------------ | -------- | ----------------------------------------------- |
| [remote_mcp_model.py](remote_mcp_model.py) | A model  | Sends the MCP server details with each request. |
| [remote_mcp_agent.py](remote_mcp_agent.py) | An agent | Saves the MCP server in an agent.               |

## Set up

From this folder, run:

```
pip install -r requirements.txt
cp .env.example .env
```

Then set the values in `.env` for the script you want to run:

| Script                | Variable                | Value                                                                  |
| --------------------- | ----------------------- | ---------------------------------------------------------------------- |
| `remote_mcp_agent.py` | `PROJECT_ENDPOINT`      | `https://<resource>.services.ai.azure.com/api/projects/<project-name>` |
| `remote_mcp_model.py` | `AZURE_OPENAI_ENDPOINT` | `https://<resource>.openai.azure.com/openai/v1/`                       |
| `remote_mcp_model.py` | `API_KEY`               | Optional. Without it, the script uses Entra ID.                        |
| Both                  | `MODEL_DEPLOYMENT_NAME` | Your deployment name, not the model name.                              |
| `remote_mcp_agent.py` | `FOUNDRY_AGENT_NAME`    | A name for the agent it creates.                                       |

Run `az login`, unless you only run `remote_mcp_model.py` with an API key. See the
[main README](../../../README.md#prerequisites) for prerequisites and roles.

## Run

Run either script:

```
python remote_mcp_model.py
python remote_mcp_agent.py
```

Try: _How do Azure Functions managed identities work? Include source links._ Type
`exit` to quit.

## Good to know

- Don't put secrets in your prompts, because they can reach the MCP server.
- The scripts approve every tool call automatically (`require_approval` is
  `never`). Only do this with servers you trust.
- `allowed_tools` limits the model to two tools: searching the documentation and
  fetching a page.
- Each run of `remote_mcp_agent.py` adds a new version of the agent, which stays in your
  project after the script ends.
- Agents don't accept API keys, so `remote_mcp_agent.py` always uses Entra ID.

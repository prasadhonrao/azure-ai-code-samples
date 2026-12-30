# Remote MCP server

Give a model tools from a public Model Context Protocol (MCP) server. The samples
use the Microsoft Learn server to answer questions from Microsoft documentation.

Azure connects to the server and runs its tools, so your script has no tool code. If
the server runs on your own computer, see [local MCP server](../08-mcp-local/README.md).

## Scripts

| Script                                                             | What it shows                                   |
| ------------------------------------------------------------------ | ----------------------------------------------- |
| [openai_sdk/remote_mcp.py](openai_sdk/remote_mcp.py)               | Sends the MCP server details with each request. |
| [foundry_sdk/remote_mcp_agent.py](foundry_sdk/remote_mcp_agent.py) | Saves the MCP server in an agent.               |

## Set up

Each SDK folder has its own dependencies and settings, so you only set up the one you
want. Go to `openai_sdk` or `foundry_sdk`, then run:

```
pip install -r requirements.txt
cp .env.example .env
```

Then set these values in `.env`:

| Folder        | Variable                   | Value                                                                  |
| ------------- | -------------------------- | ---------------------------------------------------------------------- |
| Both          | `MODEL_DEPLOYMENT_NAME`    | Your deployment name, not the model name.                              |
| `openai_sdk`  | `FOUNDRY_OPENAI_ENDPOINT`  | `https://<resource>.openai.azure.com/openai/v1/`                       |
| `openai_sdk`  | `FOUNDRY_API_KEY`          | Optional. Without it, the script uses Entra ID.                        |
| `foundry_sdk` | `FOUNDRY_PROJECT_ENDPOINT` | `https://<resource>.services.ai.azure.com/api/projects/<project-name>` |
| `foundry_sdk` | `FOUNDRY_AGENT_NAME`       | A name for the agent it creates.                                       |

Run `az login` unless you use an API key. See the
[main README](../../README.md#prerequisites) for prerequisites and roles.

## Run

From the SDK folder you set up, run its script:

```
python remote_mcp.py        # in openai_sdk
python remote_mcp_agent.py  # in foundry_sdk
```

Try: _How do Azure Functions managed identities work? Include source links._ Type
`exit` to quit.

## Good to know

- Don't put secrets in your prompts, because they can reach the MCP server.
- The scripts approve every tool call automatically (`require_approval` is
  `never`). Only do this with servers you trust.
- `allowed_tools` limits the model to two tools: searching the documentation and
  fetching a page.
- Each run of the `foundry_sdk` script adds a new version of the agent, which stays in
  your project after the script ends.
- Agents don't accept API keys, so the `foundry_sdk` script always uses Entra ID.

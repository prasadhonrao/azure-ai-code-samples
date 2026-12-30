# Local MCP server

Give a model tools from a Model Context Protocol (MCP) server running on your own
computer.

Azure can't reach `localhost`, so the script connects the two: it gives the model the
server's tools as functions, runs the calls on the server, and sends back the
results. This builds on [function calling](../06-tools-function-calling/README.md). If your
server is public, [remote MCP server](../07-mcp-remote/README.md) is simpler.

## Scripts

| Script                                                           | What it shows                                                         |
| ---------------------------------------------------------------- | --------------------------------------------------------------------- |
| [server/server.py](server/server.py)                             | The MCP server, built with Flask. See its [README](server/README.md). |
| [openai_sdk/local_mcp.py](openai_sdk/local_mcp.py)               | Uses the server's tools with a model.                                 |
| [foundry_sdk/local_mcp_agent.py](foundry_sdk/local_mcp_agent.py) | Uses the server's tools with an agent.                                |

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

Start the [server](server/README.md) in one terminal and leave it running. In another
terminal, from the SDK folder you set up:

```
python local_mcp.py        # in openai_sdk
python local_mcp_agent.py  # in foundry_sdk
```

Try: _Where is order GL-1001?_ Each tool call is printed as `MCP call: ...`. Type
`exit` to quit.

## Good to know

- If a script can't connect, check that the server is running at
  `http://127.0.0.1:8000/mcp`.
- Each run of the `foundry_sdk` script adds a new version of the agent, which stays in
  your project after the script ends.
- Agents don't accept API keys, so the `foundry_sdk` script always uses Entra ID.

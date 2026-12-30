# Local MCP server

Give a model tools from a Model Context Protocol (MCP) server running on your own
computer.

Azure can't reach `localhost`, so the script connects the two: it gives the model the
server's tools as functions, runs the calls on the server, and sends back the
results. If your server is public, the
[remote MCP sample](../remote/README.md) is simpler.

## Scripts

| Script                               | What it shows                                                                                                           |
| ------------------------------------ | ----------------------------------------------------------------------------------------------------------------------- |
| [server.py](server.py)               | A small MCP server built with Flask. Its one tool, `get_order_status`, looks up made-up orders `GL-1001` and `GL-1002`. |
| [openai_sdk.py](openai_sdk.py)       | Uses the server's tools with a model.                                                                                   |
| [foundry_agent.py](foundry_agent.py) | Uses the server's tools with an agent.                                                                                  |

## Set up

From this folder:

```
pip install -r requirements.txt
cp .env.example .env
```

Then set these values in `.env`:

| Variable                   | Used by            | Value                                                                  |
| -------------------------- | ------------------ | ---------------------------------------------------------------------- |
| `MODEL_DEPLOYMENT_NAME`    | Both clients       | Your deployment name, not the model name.                              |
| `FOUNDRY_OPENAI_ENDPOINT`  | `openai_sdk.py`    | `https://<resource>.openai.azure.com/openai/v1/`                       |
| `FOUNDRY_API_KEY`          | `openai_sdk.py`    | Optional. Without it, the script uses Entra ID.                        |
| `FOUNDRY_PROJECT_ENDPOINT` | `foundry_agent.py` | `https://<resource>.services.ai.azure.com/api/projects/<project-name>` |
| `FOUNDRY_AGENT_NAME`       | `foundry_agent.py` | A name for the agent it creates.                                       |

`server.py` needs no settings. Run `az login` unless you only use `openai_sdk.py`
with an API key. See the [main README](../../README.md#prerequisites) for
prerequisites and roles.

## Run

Start the server and leave it running:

```
python server.py
```

In a second terminal, run either client:

```
python openai_sdk.py
python foundry_agent.py
```

Try: _Where is order GL-1001?_ Each tool call is printed as `MCP call: ...`. Type
`exit` to quit, and press Ctrl+C to stop the server.

## Good to know

- If a client can't connect, check that `server.py` is running. It uses
  `http://127.0.0.1:8000/mcp`, so port 8000 must be free.
- The server has no authentication. It only accepts connections from your computer;
  don't expose it to a network as it is.
- Each run of `foundry_agent.py` adds a new version of the agent, which stays in
  your project after the script ends.

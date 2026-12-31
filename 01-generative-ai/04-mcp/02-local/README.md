# Local MCP server

Give a model tools from a Model Context Protocol (MCP) server running on your own
computer.

Azure can't reach `localhost`, so the script connects the two: it gives the model the
server's tools as functions, runs the calls on the server, and sends back the
results. This builds on
[function calling](../../03-tools/04-function-calling/README.md). If your server is public,
[remote MCP server](../01-remote/README.md) is simpler.

## Scripts

| Script                               | Calls    | What it shows                                                         |
| ------------------------------------ | -------- | --------------------------------------------------------------------- |
| [server/server.py](server/server.py) |          | The MCP server, built with Flask. See its [README](server/README.md). |
| [model.py](model.py)                 | A model  | Uses the server's tools with a model.                                 |
| [agent.py](agent.py)                 | An agent | Uses the server's tools with an agent.                                |

## Set up

From this folder, run:

```
pip install -r requirements.txt
cp .env.example .env
```

Then set the values in `.env` for the script you want to run:

| Script     | Variable                | Value                                                                  |
| ---------- | ----------------------- | ---------------------------------------------------------------------- |
| `agent.py` | `PROJECT_ENDPOINT`      | `https://<resource>.services.ai.azure.com/api/projects/<project-name>` |
| `model.py` | `AZURE_OPENAI_ENDPOINT` | `https://<resource>.openai.azure.com/openai/v1/`                       |
| `model.py` | `API_KEY`               | Optional. Without it, the script uses Entra ID.                        |
| Both       | `MODEL_DEPLOYMENT_NAME` | Your deployment name, not the model name.                              |
| `agent.py` | `FOUNDRY_AGENT_NAME`    | A name for the agent it creates.                                       |

Run `az login`, unless you only run `model.py` with an API key. See the
[main README](../../../README.md#prerequisites) for prerequisites and roles.

## Run

Start the [server](server/README.md) in one terminal and leave it running. In another
terminal, from this folder, run either script:

```
python model.py
python agent.py
```

Try: _Where is order GL-1001?_ Each tool call is printed as `MCP call: ...`. Type
`exit` to quit.

## Good to know

- If a script can't connect, check that the server is running at
  `http://127.0.0.1:8000/mcp`.
- Each run of `agent.py` adds a new version of the agent, which stays in your
  project after the script ends.
- Agents don't accept API keys, so `agent.py` always uses Entra ID.

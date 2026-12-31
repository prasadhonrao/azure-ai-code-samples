# Function calling

Let the model use your own Python code. The model decides when it needs a function
and with which arguments, your script runs it, and the model uses the result in its
answer.

The sample function, `get_ticket_status`, looks up made-up support tickets `INC-1001`
and `INC-1002`.

## Scripts

| Script               | Calls    | What it shows                                     |
| -------------------- | -------- | ------------------------------------------------- |
| [model.py](model.py) | A model  | Sends the function description with each request. |
| [agent.py](agent.py) | An agent | Saves the function description in an agent.       |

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

Run either script:

```
python model.py
python agent.py
```

Try: _What's happening with ticket INC-1001?_ Type `exit` to quit.

## Good to know

- The function runs on your computer. The model only sees its description and the
  result you send back.
- The model chooses the arguments, so validate them before using them in real code,
  such as a database query.
- To add a function, write it, describe it in the tools, and call it by name. The
  scripts currently assume every call is for `get_ticket_status`.
- Each run of `agent.py` adds a new version of the agent, which stays in your
  project after the script ends.
- Agents don't accept API keys, so `agent.py` always uses Entra ID.
- The [local MCP server](../../04-mcp/02-local/README.md) offers this same tool to any
  agent that connects to it.

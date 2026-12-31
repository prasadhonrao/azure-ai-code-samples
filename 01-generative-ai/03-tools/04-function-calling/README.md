# Function calling

Let the model use your own Python code. The model decides when it needs a function
and with which arguments, your script runs it, and the model uses the result in its
answer.

The sample function, `get_order_status`, looks up made-up orders `GL-1001` and
`GL-1002`.

## Scripts

| Script                                                 | Calls    | What it shows                                     |
| ------------------------------------------------------ | -------- | ------------------------------------------------- |
| [function_calling_model.py](function_calling_model.py) | A model  | Sends the function description with each request. |
| [function_calling_agent.py](function_calling_agent.py) | An agent | Saves the function description in an agent.       |

## Set up

From this folder, run:

```
pip install -r requirements.txt
cp .env.example .env
```

Then set the values in `.env` for the script you want to run:

| Script                      | Variable                | Value                                                                  |
| --------------------------- | ----------------------- | ---------------------------------------------------------------------- |
| `function_calling_agent.py` | `PROJECT_ENDPOINT`      | `https://<resource>.services.ai.azure.com/api/projects/<project-name>` |
| `function_calling_model.py` | `AZURE_OPENAI_ENDPOINT` | `https://<resource>.openai.azure.com/openai/v1/`                       |
| `function_calling_model.py` | `API_KEY`               | Optional. Without it, the script uses Entra ID.                        |
| Both                        | `MODEL_DEPLOYMENT_NAME` | Your deployment name, not the model name.                              |
| `function_calling_agent.py` | `FOUNDRY_AGENT_NAME`    | A name for the agent it creates.                                       |

Run `az login`, unless you only run `function_calling_model.py` with an API key. See the
[main README](../../../README.md#prerequisites) for prerequisites and roles.

## Run

Run either script:

```
python function_calling_model.py
python function_calling_agent.py
```

Try: _Where is order GL-1001?_ Type `exit` to quit.

## Good to know

- The function runs on your computer. The model only sees its description and the
  result you send back.
- The model chooses the arguments, so validate them before using them in real code,
  such as a database query.
- To add a function, write it, describe it in the tools, and call it by name. The
  scripts currently assume every call is for `get_order_status`.
- Each run of `function_calling_agent.py` adds a new version of the agent, which stays in your
  project after the script ends.
- Agents don't accept API keys, so `function_calling_agent.py` always uses Entra ID.

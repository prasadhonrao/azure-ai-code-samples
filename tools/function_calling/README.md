# Function calling

Let the model use your own Python code. The model decides when it needs a function
and with which arguments, your script runs it, and the model uses the result in its
answer.

## Scripts

| Script                               | What it shows                                     |
| ------------------------------------ | ------------------------------------------------- |
| [openai_sdk.py](openai_sdk.py)       | Sends the function description with each request. |
| [foundry_agent.py](foundry_agent.py) | Saves the function description in an agent.       |

Both use `get_order_status`, which looks up made-up orders `GL-1001` and `GL-1002`.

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

Try: _Where is order GL-1001?_ Type `exit` to quit.

## Good to know

- The function runs on your computer. The model only sees its description and the
  result you send back.
- The model chooses the arguments, so validate them before using them in real code,
  such as a database query.
- To add a function, write it, describe it in the tools, and call it by name. The
  scripts currently assume every call is for `get_order_status`.
- Each run of `foundry_agent.py` adds a new version of the agent, which stays in
  your project after the script ends.

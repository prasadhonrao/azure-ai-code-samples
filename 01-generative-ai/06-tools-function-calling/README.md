# Function calling

Let the model use your own Python code. The model decides when it needs a function
and with which arguments, your script runs it, and the model uses the result in its
answer.

The sample function, `get_order_status`, looks up made-up orders `GL-1001` and
`GL-1002`.

## Scripts

| Script                                                                         | What it shows                                     |
| ------------------------------------------------------------------------------ | ------------------------------------------------- |
| [openai_sdk/function_calling.py](openai_sdk/function_calling.py)               | Sends the function description with each request. |
| [foundry_sdk/function_calling_agent.py](foundry_sdk/function_calling_agent.py) | Saves the function description in an agent.       |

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
python function_calling.py        # in openai_sdk
python function_calling_agent.py  # in foundry_sdk
```

Try: _Where is order GL-1001?_ Type `exit` to quit.

## Good to know

- The function runs on your computer. The model only sees its description and the
  result you send back.
- The model chooses the arguments, so validate them before using them in real code,
  such as a database query.
- To add a function, write it, describe it in the tools, and call it by name. The
  scripts currently assume every call is for `get_order_status`.
- Each run of the `foundry_sdk` script adds a new version of the agent, which stays in
  your project after the script ends.
- Agents don't accept API keys, so the `foundry_sdk` script always uses Entra ID.

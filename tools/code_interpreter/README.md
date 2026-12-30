# Code interpreter

Let the model write Python and run it in a sandbox in Azure. This suits
calculations and data analysis, where running code is more reliable than having
the model work out the answer itself.

## Scripts

| Script                               | What it shows                     |
| ------------------------------------ | --------------------------------- |
| [openai_sdk.py](openai_sdk.py)       | Sends the tool with each request. |
| [foundry_agent.py](foundry_agent.py) | Saves the tool in an agent.       |

Both print the Python that was run, then the answer.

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

Try: _Use Python to find the mean and median of [12, 19, 23, 25, 30, 42, 55]._
Type `exit` to quit.

## Good to know

- Code interpreter is billed in addition to token usage.
- The code runs in Azure, not on your computer.
- Each run of `foundry_agent.py` adds a new version of the agent, which stays in
  your project after the script ends.

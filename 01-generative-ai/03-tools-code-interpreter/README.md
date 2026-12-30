# Code interpreter

Let the model write Python and run it in a sandbox in Azure. This suits
calculations and data analysis, where running code is more reliable than having
the model work out the answer itself.

## Scripts

| Script                                                                         | What it shows                     |
| ------------------------------------------------------------------------------ | --------------------------------- |
| [openai_sdk/code_interpreter.py](openai_sdk/code_interpreter.py)               | Sends the tool with each request. |
| [foundry_sdk/code_interpreter_agent.py](foundry_sdk/code_interpreter_agent.py) | Saves the tool in an agent.       |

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
python code_interpreter.py        # in openai_sdk
python code_interpreter_agent.py  # in foundry_sdk
```

Both print the Python that was run, then the answer.

Try: _Use Python to find the mean and median of [12, 19, 23, 25, 30, 42, 55]._
Type `exit` to quit.

## Good to know

- Code interpreter is billed in addition to token usage.
- The code runs in Azure, not on your computer.
- Each run of the `foundry_sdk` script adds a new version of the agent, which stays in
  your project after the script ends.
- Agents don't accept API keys, so the `foundry_sdk` script always uses Entra ID.

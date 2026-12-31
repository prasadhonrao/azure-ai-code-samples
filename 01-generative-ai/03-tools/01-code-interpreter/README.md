# Code interpreter

Let the model write Python and run it in a sandbox in Azure. This suits
calculations and data analysis, where running code is more reliable than having
the model work out the answer itself.

## Scripts

| Script                                                 | Calls    | What it shows                     |
| ------------------------------------------------------ | -------- | --------------------------------- |
| [code_interpreter_model.py](code_interpreter_model.py) | A model  | Sends the tool with each request. |
| [code_interpreter_agent.py](code_interpreter_agent.py) | An agent | Saves the tool in an agent.       |

## Set up

From this folder, run:

```
pip install -r requirements.txt
cp .env.example .env
```

Then set the values in `.env` for the script you want to run:

| Script                      | Variable                | Value                                                                  |
| --------------------------- | ----------------------- | ---------------------------------------------------------------------- |
| `code_interpreter_agent.py` | `PROJECT_ENDPOINT`      | `https://<resource>.services.ai.azure.com/api/projects/<project-name>` |
| `code_interpreter_model.py` | `AZURE_OPENAI_ENDPOINT` | `https://<resource>.openai.azure.com/openai/v1/`                       |
| `code_interpreter_model.py` | `API_KEY`               | Optional. Without it, the script uses Entra ID.                        |
| Both                        | `MODEL_DEPLOYMENT_NAME` | Your deployment name, not the model name.                              |
| `code_interpreter_agent.py` | `FOUNDRY_AGENT_NAME`    | A name for the agent it creates.                                       |

Run `az login`, unless you only run `code_interpreter_model.py` with an API key. See the
[main README](../../../README.md#prerequisites) for prerequisites and roles.

## Run

Run either script:

```
python code_interpreter_model.py
python code_interpreter_agent.py
```

Both print the Python that was run, then the answer.

Try: _Use Python to find the mean and median of [12, 19, 23, 25, 30, 42, 55]._
Type `exit` to quit.

## Good to know

- Code interpreter is billed in addition to token usage.
- The code runs in Azure, not on your computer.
- Each run of `code_interpreter_agent.py` adds a new version of the agent, which stays in your
  project after the script ends.
- Agents don't accept API keys, so `code_interpreter_agent.py` always uses Entra ID.

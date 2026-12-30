# Web search

Answer questions from current web results, with links to the sources. This suits
recent topics that the model wasn't trained on.

## Scripts

| Script                                                             | What it shows                     |
| ------------------------------------------------------------------ | --------------------------------- |
| [openai_sdk/web_search.py](openai_sdk/web_search.py)               | Sends the tool with each request. |
| [foundry_sdk/web_search_agent.py](foundry_sdk/web_search_agent.py) | Saves the tool in an agent.       |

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
python web_search.py        # in openai_sdk
python web_search_agent.py  # in foundry_sdk
```

Both print the answer, then its sources if there are any.

Try: _Summarize three recent developments in cloud security._ Type `exit` to quit.

## Good to know

- Searches can incur charges in addition to token usage.
- Searches can send data outside Azure's compliance boundary, so don't include
  confidential information in your prompts.
- Web search depends on your model and region.
- Each run of the `foundry_sdk` script adds a new version of the agent, which stays in
  your project after the script ends.
- Agents don't accept API keys, so the `foundry_sdk` script always uses Entra ID.

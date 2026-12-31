# Web search

Answer questions from current web results, with links to the sources. This suits
recent topics that the model wasn't trained on.

## Scripts

| Script                                     | Calls    | What it shows                     |
| ------------------------------------------ | -------- | --------------------------------- |
| [web_search_model.py](web_search_model.py) | A model  | Sends the tool with each request. |
| [web_search_agent.py](web_search_agent.py) | An agent | Saves the tool in an agent.       |

## Set up

From this folder, run:

```
pip install -r requirements.txt
cp .env.example .env
```

Then set the values in `.env` for the script you want to run:

| Script                | Variable                | Value                                                                  |
| --------------------- | ----------------------- | ---------------------------------------------------------------------- |
| `web_search_agent.py` | `PROJECT_ENDPOINT`      | `https://<resource>.services.ai.azure.com/api/projects/<project-name>` |
| `web_search_model.py` | `AZURE_OPENAI_ENDPOINT` | `https://<resource>.openai.azure.com/openai/v1/`                       |
| `web_search_model.py` | `API_KEY`               | Optional. Without it, the script uses Entra ID.                        |
| Both                  | `MODEL_DEPLOYMENT_NAME` | Your deployment name, not the model name.                              |
| `web_search_agent.py` | `FOUNDRY_AGENT_NAME`    | A name for the agent it creates.                                       |

Run `az login`, unless you only run `web_search_model.py` with an API key. See the
[main README](../../../README.md#prerequisites) for prerequisites and roles.

## Run

Run either script:

```
python web_search_model.py
python web_search_agent.py
```

Both print the answer, then its sources if there are any.

Try: _Summarize three recent developments in cloud security._ Type `exit` to quit.

## Good to know

- Searches can incur charges in addition to token usage.
- Searches can send data outside Azure's compliance boundary, so don't include
  confidential information in your prompts.
- Web search depends on your model and region.
- Each run of `web_search_agent.py` adds a new version of the agent, which stays in your
  project after the script ends.
- Agents don't accept API keys, so `web_search_agent.py` always uses Entra ID.

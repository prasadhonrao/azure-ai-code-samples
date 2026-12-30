# File search

Answer questions from your own documents. The scripts upload the files in
[policies](policies) to a vector store, and the model searches it for answers.

## Scripts

| Script                               | What it shows                     |
| ------------------------------------ | --------------------------------- |
| [openai_sdk.py](openai_sdk.py)       | Sends the tool with each request. |
| [foundry_agent.py](foundry_agent.py) | Saves the tool in an agent.       |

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

Try: _How long do I have to return a Zynsys ProBook X2 laptop?_ The sample policy says
30 days. Type `exit` to quit.

## Use your own documents

Add files to the `policies` folder. Every file in it is uploaded to Azure each time
you run a script, so keep anything else out of it.

## Good to know

- File search is billed in addition to token usage.
- Type `exit` rather than closing the terminal. The scripts then delete the vector
  store and uploaded files, and `foundry_agent.py` also deletes the agent version
  it created.

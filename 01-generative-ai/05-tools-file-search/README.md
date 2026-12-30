# File search

Answer questions from your own documents. The scripts upload the files in
[policies](policies) to a vector store, and the model searches it for answers.

## Scripts

| Script                                                               | What it shows                     |
| -------------------------------------------------------------------- | --------------------------------- |
| [openai_sdk/file_search.py](openai_sdk/file_search.py)               | Sends the tool with each request. |
| [foundry_sdk/file_search_agent.py](foundry_sdk/file_search_agent.py) | Saves the tool in an agent.       |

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
python file_search.py        # in openai_sdk
python file_search_agent.py  # in foundry_sdk
```

Try: _How long do I have to return a Zynsys ProBook X2 laptop?_ The sample policy says
30 days. Type `exit` to quit.

## Use your own documents

Add files to the `policies` folder. Every file in it is uploaded to Azure each time
you run a script, so keep anything else out of it.

## Good to know

- File search is billed in addition to token usage.
- Type `exit` rather than closing the terminal. The scripts then delete the vector
  store and uploaded files, and the `foundry_sdk` script also deletes the agent
  version it created.
- Agents don't accept API keys, so the `foundry_sdk` script always uses Entra ID.

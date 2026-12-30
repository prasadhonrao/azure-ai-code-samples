# Model calls

Send prompts to a model deployed in Microsoft Foundry and keep a conversation going.
Start here if you're new to Foundry.

## Scripts

| Script                                                           | What it shows                                                                                            |
| ---------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| [openai_sdk/responses.py](openai_sdk/responses.py)               | A chat with the Responses API. The service keeps the conversation.                                       |
| [openai_sdk/responses_async.py](openai_sdk/responses_async.py)   | The same chat, async.                                                                                    |
| [openai_sdk/chat_completions.py](openai_sdk/chat_completions.py) | The same chat with the Chat Completions API. The script keeps the conversation and resends it each time. |
| [foundry_sdk/responses.py](foundry_sdk/responses.py)             | The same chat with the Responses API, through a Foundry project.                                         |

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
| `foundry_sdk` | `FOUNDRY_PROJECT_ENDPOINT` | `https://<resource>.services.ai.azure.com/api/projects/<project-name>` |
| Both          | `FOUNDRY_API_KEY`          | Optional. Without it, the script uses Entra ID.                        |

Run `az login` unless you use an API key. See the
[main README](../../README.md#prerequisites) for prerequisites and roles.

## Run

From the SDK folder you set up, run its script:

```
python responses.py
```

Try: _How do I connect to the company VPN?_ Type `exit` to quit.

## Good to know

- If you only need to call a model, `openai_sdk` is simpler. `foundry_sdk` is useful
  when your app also works with other project features, such as agents or connections.
- Each script prints whether it uses the API key or Entra ID. With Entra ID, the
  log also names the credential that worked, such as `AzureCliCredential`.
- An invalid key or missing sign-in stops the script before the chat starts. A
  wrong deployment name only fails on the first prompt.
- If `FOUNDRY_API_KEY` is set, it is always used. Comment it out to use Entra ID.

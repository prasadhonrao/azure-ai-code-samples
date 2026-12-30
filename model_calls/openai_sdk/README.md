# Model calls with the OpenAI SDK

Chat with a model deployed in Microsoft Foundry, using only the OpenAI SDK. Start
here if you just need to send prompts to a model.

## Scripts

| Script                                     | What it shows                                                                                            |
| ------------------------------------------ | -------------------------------------------------------------------------------------------------------- |
| [responses.py](responses.py)               | A chat with the Responses API. The service keeps the conversation.                                       |
| [responses_async.py](responses_async.py)   | The same chat, async.                                                                                    |
| [chat_completions.py](chat_completions.py) | The same chat with the Chat Completions API. The script keeps the conversation and resends it each time. |

## Set up

From this folder:

```
pip install -r requirements.txt
cp .env.example .env
```

Then set these values in `.env`:

| Variable                  | Value                                                                    |
| ------------------------- | ------------------------------------------------------------------------ |
| `MODEL_DEPLOYMENT_NAME`   | Your deployment name, not the model name.                                |
| `FOUNDRY_OPENAI_ENDPOINT` | `https://<resource>.openai.azure.com/openai/v1/`                         |
| `FOUNDRY_API_KEY`         | Optional. Without it, the scripts use Entra ID, so run `az login` first. |

See the [main README](../../README.md#prerequisites) for prerequisites and roles.

## Run

```
python responses.py
```

Try: _What should I pack for a weekend camping trip?_ Type `exit` to quit.

## Good to know

- Each script prints whether it uses the API key or Entra ID. With Entra ID, the
  log also names the credential that worked, such as `AzureCliCredential`.
- An invalid key or missing sign-in stops the script before the chat starts. A
  wrong deployment name only fails on the first prompt.
- If `FOUNDRY_API_KEY` is set, it is always used. Comment it out to use Entra ID.

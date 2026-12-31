# Model calls

Send prompts to a model deployed in Microsoft Foundry and keep a conversation going.
Start here if you're new to Foundry.

## Scripts

| Script                                                                               | What it shows                                                                                            |
| ------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------- |
| [openai_sdk/responses.py](openai_sdk/responses.py)                                   | A chat with the Responses API. The service keeps the conversation.                                       |
| [openai_sdk/responses_async.py](openai_sdk/responses_async.py)                       | The same chat, async.                                                                                    |
| [openai_sdk/chat_completions.py](openai_sdk/chat_completions.py)                     | The same chat with the Chat Completions API. The script keeps the conversation and resends it each time. |
| [openai_sdk/responses_project_endpoint.py](openai_sdk/responses_project_endpoint.py) | The same chat through a Foundry project, with only the OpenAI SDK.                                       |
| [foundry_sdk/responses.py](foundry_sdk/responses.py)                                 | The same chat with the Responses API, through a Foundry project.                                         |

## Set up

Each SDK folder has its own dependencies and settings, so you only set up the one you
want. Go to `openai_sdk` or `foundry_sdk`, then run:

```
pip install -r requirements.txt
cp .env.example .env
```

Then set these values in `.env`:

| Folder        | Variable                | Value                                                                  |
| ------------- | ----------------------- | ---------------------------------------------------------------------- |
| Both          | `MODEL_DEPLOYMENT_NAME` | Your deployment name, not the model name.                              |
| `openai_sdk`  | `AZURE_OPENAI_ENDPOINT` | `https://<resource>.openai.azure.com/openai/v1/`                       |
| Both          | `PROJECT_ENDPOINT`      | `https://<resource>.services.ai.azure.com/api/projects/<project-name>` |
| `openai_sdk`  | `API_KEY`               | Optional. Without it, the script uses Entra ID.                        |

In `openai_sdk`, only `responses_project_endpoint.py` needs `PROJECT_ENDPOINT`.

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
- [openai_sdk/responses.py](openai_sdk/responses.py) also shows logging and error
  handling. It prints whether it uses the API key or Entra ID, logs which credential
  worked, such as `AzureCliCredential`, and stops before the chat starts if sign-in
  fails. The other samples leave this out to stay short, so sign-in errors appear on
  the first request.
- A wrong deployment name only fails on the first prompt.
- `openai_sdk/responses_project_endpoint.py` and `foundry_sdk/responses.py` send the same
  request. The Foundry SDK builds the project URL and handles sign-in for you.
- If `API_KEY` is set, the scripts that use the Azure OpenAI endpoint always use it.
  Comment it out to use Entra ID. The two project endpoint scripts always use Entra ID.

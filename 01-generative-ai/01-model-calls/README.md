# Model calls

Send prompts to a model deployed in Microsoft Foundry and keep a conversation going.
Start here if you're new to Foundry.

## Scripts

Every script here calls a model directly, without an agent.

| Script                                                         | SDK     | Endpoint     | What it shows                                                                                            |
| -------------------------------------------------------------- | ------- | ------------ | -------------------------------------------------------------------------------------------------------- |
| [responses.py](responses.py)                                   | OpenAI  | Azure OpenAI | A chat with the Responses API. The service keeps the conversation.                                       |
| [responses_async.py](responses_async.py)                       | OpenAI  | Azure OpenAI | The same chat, async.                                                                                    |
| [chat_completions.py](chat_completions.py)                     | OpenAI  | Azure OpenAI | The same chat with the Chat Completions API. The script keeps the conversation and resends it each time. |
| [responses_image_input.py](responses_image_input.py)           | OpenAI  | Azure OpenAI | Multimodal input. Sends an image and asks the model to extract its text.                                 |
| [responses_project_endpoint.py](responses_project_endpoint.py) | OpenAI  | Project      | The same chat as `responses.py`, through a Foundry project.                                              |
| [responses_foundry_sdk.py](responses_foundry_sdk.py)           | Foundry | Project      | The same again, with the Foundry SDK doing the setup.                                                    |

## Set up

From this folder, run:

```
pip install -r requirements.txt
cp .env.example .env
```

Then set the values in `.env` for the scripts you want to run:

| Scripts               | Variable                | Value                                                                  |
| --------------------- | ----------------------- | ---------------------------------------------------------------------- |
| Project endpoint      | `PROJECT_ENDPOINT`      | `https://<resource>.services.ai.azure.com/api/projects/<project-name>` |
| Azure OpenAI endpoint | `AZURE_OPENAI_ENDPOINT` | `https://<resource>.openai.azure.com/openai/v1/`                       |
| Azure OpenAI endpoint | `API_KEY`               | Optional. Without it, the scripts use Entra ID.                        |
| All                   | `MODEL_DEPLOYMENT_NAME` | Your deployment name, not the model name.                              |

Run `az login`, unless you only run the Azure OpenAI endpoint scripts with an API key.
See the [main README](../../README.md#prerequisites) for prerequisites and roles.

## Run

Run any of the scripts, such as:

```
python responses.py
```

Try: _How do I connect to the company VPN?_ Type `exit` to quit.

`responses_image_input.py` isn't a chat. It reads [images/roads.jpg](images/roads.jpg),
prints the text it finds, and exits.

## Good to know

- If you only need to chat with a model, use the Azure OpenAI endpoint. The project
  endpoint is useful when your app also works with other project features, such as
  agents or connections.
- [responses.py](responses.py) also shows logging and error
  handling. It prints whether it uses the API key or Entra ID, logs which credential
  worked, such as `AzureCliCredential`, and stops before the chat starts if sign-in
  fails. The other samples leave this out to stay short, so sign-in errors appear on
  the first request.
- A wrong deployment name only fails on the first prompt.
- `responses_image_input.py` needs a deployed model that accepts image input.
- `responses_project_endpoint.py` and `responses_foundry_sdk.py` send the same request.
  The Foundry SDK builds the project URL and handles sign-in for you.
- If `API_KEY` is set, the scripts that use the Azure OpenAI endpoint always use it.
  Leave it empty to use Entra ID. The two project endpoint scripts always use Entra ID.

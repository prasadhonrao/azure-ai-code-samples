# Model calls with the Foundry SDK

Chat with a deployed model through a Foundry project, without creating an agent.

`AIProjectClient` connects to the project, and `get_openai_client()` returns a
standard OpenAI client that points to it. This is useful if your app also works
with other project features, such as agents or connections. If you only need to
call a model, the [OpenAI SDK sample](../openai_sdk/README.md) is simpler.

## Scripts

| Script                       | What it shows                                    |
| ---------------------------- | ------------------------------------------------ |
| [responses.py](responses.py) | A chat with the Responses API through a project. |

## Set up

From this folder:

```
pip install -r requirements.txt
cp .env.example .env
```

Then set these values in `.env`:

| Variable                   | Value                                                                    |
| -------------------------- | ------------------------------------------------------------------------ |
| `MODEL_DEPLOYMENT_NAME`    | Your deployment name, not the model name.                                |
| `FOUNDRY_PROJECT_ENDPOINT` | `https://<resource>.services.ai.azure.com/api/projects/<project-name>`   |
| `FOUNDRY_API_KEY`          | Optional. Without it, the script uses Entra ID, so run `az login` first. |

See the [main README](../../README.md#prerequisites) for prerequisites and roles.

## Run

```
python responses.py
```

Try: _What should I pack for a weekend camping trip?_ Type `exit` to quit.

## Good to know

- This sample needs the project endpoint, not the OpenAI endpoint that the OpenAI
  SDK samples use.
- The script prints whether it uses the API key or Entra ID, and checks it before
  the chat starts. If the API key check fails, comment out `FOUNDRY_API_KEY` to
  use Entra ID.

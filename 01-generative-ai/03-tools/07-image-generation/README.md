# Image generation

Create images in a chat. The chat model writes the image instructions, a second model
draws the image, and the script saves it in an `images` folder.

## Scripts

| Script               | Calls    | What it shows                     |
| -------------------- | -------- | --------------------------------- |
| [model.py](model.py) | A model  | Sends the tool with each request. |
| [agent.py](agent.py) | An agent | Saves the tool in an agent.       |

## Set up

From this folder, run:

```
pip install -r requirements.txt
cp .env.example .env
```

Then set the values in `.env` for the script you want to run:

| Script     | Variable                | Value                                                                  |
| ---------- | ----------------------- | ---------------------------------------------------------------------- |
| `agent.py` | `PROJECT_ENDPOINT`      | `https://<resource>.services.ai.azure.com/api/projects/<project-name>` |
| `model.py` | `AZURE_OPENAI_ENDPOINT` | `https://<resource>.openai.azure.com/openai/v1/`                       |
| `model.py` | `API_KEY`               | Optional. Without it, the script uses Entra ID.                        |
| Both       | `MODEL_DEPLOYMENT_NAME` | Your deployment name, not the model name.                              |
| Both       | `IMAGE_DEPLOYMENT_NAME` | Your image model's deployment name.                                    |
| `agent.py` | `FOUNDRY_AGENT_NAME`    | A name for the agent it creates.                                       |

Run `az login`, unless you only run `model.py` with an API key. See the
[main README](../../../README.md#prerequisites) for prerequisites and roles.

You also need an image model, such as `gpt-image-1.5`, deployed in the same project as your
chat model. You have to
[apply for access](https://aka.ms/oai/gptimage1.5access) to that one first.

## Run

Run either script:

```
python model.py
python agent.py
```

Try: _Create a poster reminding Zynsys staff to lock their screens._ To change the image,
ask in the same chat, such as _Make the background blue._ Type `exit` to quit.

## Good to know

- This tool is in preview in Foundry Agent Service.
- Images are billed in addition to the chat model, and can take a minute to create.
- The scripts ask for low quality to keep costs down. Change `quality` to `medium` or
  `high` for better images.
- The `images` folder is gitignored.
- Each run of `agent.py` adds a new version of the agent, which stays in your project
  after the script ends.
- Agents don't accept API keys, so `agent.py` always uses Entra ID.

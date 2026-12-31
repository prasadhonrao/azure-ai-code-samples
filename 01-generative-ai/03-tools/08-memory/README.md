# Memory

Let an agent remember facts about each person across conversations. In the other samples,
the agent forgets everything when you start a new chat.

This tool belongs to Foundry agents, so there's no `model.py` version.

## Script

| Script               | What it shows                                     |
| -------------------- | ------------------------------------------------- |
| [agent.py](agent.py) | Creates a memory store and an agent that uses it. |

## Set up

From this folder, run:

```
pip install -r requirements.txt
cp .env.example .env
```

Then set the values in `.env`:

| Variable                    | Value                                                                  |
| --------------------------- | ---------------------------------------------------------------------- |
| `PROJECT_ENDPOINT`          | `https://<resource>.services.ai.azure.com/api/projects/<project-name>` |
| `MODEL_DEPLOYMENT_NAME`     | Your deployment name, not the model name.                              |
| `EMBEDDING_DEPLOYMENT_NAME` | Your embedding model's deployment name.                                |
| `FOUNDRY_AGENT_NAME`        | A name for the agent it creates.                                       |
| `MEMORY_STORE_NAME`         | A name for the memory store it creates.                                |

Run `az login`. See the [main README](../../../README.md#prerequisites) for prerequisites
and roles.

You also need:

- An embedding model, such as `text-embedding-3-small`, deployed in your project.
- The **Foundry User** role for your project's managed identity, on the Foundry resource.

## Run

```
python agent.py
```

1. Type _Remember that I use a ProBook X2 with Windows 11._
2. Type `new` to start a new conversation, which has none of the earlier messages.
3. Ask _Which laptop do I have?_ The answer can only come from memory.

Type `exit` to quit. Your memories are still there the next time you run the script.

## Good to know

- Memory is in preview, so it can change and isn't meant for production.
- If you ask the agent to remember or forget something, it does so right away. It also
  picks up other facts from the chat, but saves those a few minutes after you stop typing.
- Each signed-in user has separate memories, because `scope` is `{{$userId}}`.
- Don't share passwords or other sensitive details in the chat. The script asks the store
  not to keep passwords, but that isn't a guarantee.
- The memory store stays in your project. To delete it and everything in it, call
  `project.beta.memory_stores.delete("<name>")`.
- Each run of `agent.py` adds a new version of the agent, which stays in your project
  after the script ends.
- Agents don't accept API keys, so `agent.py` always uses Entra ID.

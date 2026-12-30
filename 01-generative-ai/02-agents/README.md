# Agents

Create a prompt agent in a Foundry project and chat with it. The agent's model and
instructions are saved in the project, so other apps can use it by name.

Agents belong to a Foundry project, so this topic only has a `foundry_sdk` version.

## Scripts

| Script                                                     | What it shows                                    |
| ---------------------------------------------------------- | ------------------------------------------------ |
| [foundry_sdk/create_agent.py](foundry_sdk/create_agent.py) | Creates an IT support agent, then chats with it. |
| [foundry_sdk/call_agent.py](foundry_sdk/call_agent.py)     | Chats with an agent that already exists.         |

## Set up

Go to `foundry_sdk`, then run:

```
pip install -r requirements.txt
cp .env.example .env
```

Then set these values in `.env`:

| Variable                   | Value                                                                     |
| -------------------------- | ------------------------------------------------------------------------- |
| `MODEL_DEPLOYMENT_NAME`    | Your deployment name, not the model name. Only `create_agent.py` uses it. |
| `FOUNDRY_PROJECT_ENDPOINT` | `https://<resource>.services.ai.azure.com/api/projects/<project-name>`    |
| `FOUNDRY_AGENT_NAME`       | The agent to create or call.                                              |

Run `az login`. See the
[main README](../../README.md#prerequisites) for prerequisites and roles.

## Run

Create the agent first, then call it whenever you like:

```
python create_agent.py
python call_agent.py
```

Try: _How do I reset my password?_ Type `exit` to quit.

## Good to know

- Agents don't accept API keys, so both scripts always use Entra ID.
- Each run of `create_agent.py` adds a new version of the agent. To chat without
  adding one, use `call_agent.py`.
- The agent stays in your project after the script ends. Delete it in the Foundry
  portal when you no longer need it.

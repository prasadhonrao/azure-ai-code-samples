# Agent to agent

Let one agent ask another for help, using the open Agent2Agent (A2A) protocol. You chat
with a front desk agent, and it asks a security agent about security problems. Each agent
keeps its own instructions, so different teams can look after them.

This tool belongs to Foundry agents, so there's no `model.py` version.

## Scripts

| Script                                               | What it shows                                             |
| ---------------------------------------------------- | --------------------------------------------------------- |
| [create_security_agent.py](create_security_agent.py) | Creates the security agent and lets other agents call it. |
| [agent.py](agent.py)                                 | Creates the front desk agent, then chats with it.         |

## Set up

From this folder, run:

```
pip install -r requirements.txt
cp .env.example .env
```

Then set the values in `.env`:

| Variable                | Value                                                                  |
| ----------------------- | ---------------------------------------------------------------------- |
| `PROJECT_ENDPOINT`      | `https://<resource>.services.ai.azure.com/api/projects/<project-name>` |
| `A2A_CONNECTION_NAME`   | The connection you create below.                                       |
| `MODEL_DEPLOYMENT_NAME` | Your deployment name, not the model name.                              |
| `FOUNDRY_AGENT_NAME`    | A name for the front desk agent.                                       |
| `SECURITY_AGENT_NAME`   | A name for the security agent.                                         |

Run `az login`. See the [main README](../../../README.md#prerequisites) for prerequisites
and roles.

## Run

1. Create the security agent. The script prints its A2A address:

   ```
   python create_security_agent.py
   ```

2. Connect your project to that address. This takes the **Foundry Project Manager** role
   and the [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd).
   Sign in with `azd auth login`, replace the two placeholders, then run:

   ```
   azd ai connection create zynsys-security-agent --project-endpoint "<project-endpoint>" --kind remote-a2a --target "<a2a-address>" --auth-type user-entra-token --audience https://ai.azure.com
   ```

3. Chat with the front desk agent:

   ```
   python agent.py
   ```

Try: _I clicked a link in a strange email. What now?_ The answer should mention
`phishing@zynsys.example`, which only the security agent knows. Type `exit` to quit.

## Good to know

- You only need steps 1 and 2 once.
- The front desk agent calls the security agent as you, so you need access to both. For an
  app with no signed-in user, use `agentic-identity` instead. See
  [A2A authentication](https://learn.microsoft.com/azure/foundry/agents/concepts/agent-to-agent-authentication).
- The other agent doesn't have to be in Foundry. Any A2A address on the public internet
  works, with the right sign-in method.
- Both agents use tokens, so each question costs more than with one agent.
- This needs `azure-ai-projects` 2.5 or later. Older versions only have a preview tool.
- Each run of either script adds a new version of its agent, which stays in your project
  after the script ends.
- Agents don't accept API keys, so both scripts always use Entra ID.

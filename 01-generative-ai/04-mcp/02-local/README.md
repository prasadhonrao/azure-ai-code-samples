# Local MCP server

Give a model tools from a Model Context Protocol (MCP) server running on your own
computer.

## Why use MCP

Without MCP, you set up each tool in every agent. With MCP, you connect the agent to one
server, and it asks the server which tools it has.

```mermaid
flowchart TB
    subgraph without["Without MCP: set up each tool"]
        A1[Agent] --> F1[Function calling]
        A1 --> S1[Azure AI Search]
        A1 --> O1[OpenAPI]
    end
    subgraph with["With MCP: connect once"]
        A2[Agent] --> M[MCP server]
        M --> F2[get_ticket_status]
        M --> S2[search_help_articles]
        M --> O2[get_product_lifecycle]
    end
```

The server's three tools match examples you've already seen, so you can compare both ways:

| MCP tool                | Without MCP                                                      | What it does                      |
| ----------------------- | ---------------------------------------------------------------- | --------------------------------- |
| `get_ticket_status`     | [Function calling](../../03-tools/04-function-calling/README.md) | Looks up a support ticket.        |
| `search_help_articles`  | [Azure AI Search](../../03-tools/05-azure-ai-search/README.md)   | Finds how-to steps.               |
| `get_product_lifecycle` | [OpenAPI](../../03-tools/06-openapi/README.md)                   | Finds when software support ends. |

The server has its own copy of the code and data, so it doesn't need those examples.

`agent.py` and `model.py` don't name any of these tools. If you add one to
[tools.py](server/tools.py), both scripts find it the next time they start.

Azure can't reach `localhost`, so the script connects the two: it gives the model the
server's tools as functions, runs the calls on the server, and sends back the results. If
your server is public, [remote MCP server](../01-remote/README.md) is simpler.

## Scripts

| Script                               | Calls    | What it shows                                                         |
| ------------------------------------ | -------- | --------------------------------------------------------------------- |
| [server/server.py](server/server.py) |          | The MCP server, built with Flask. See its [README](server/README.md). |
| [model.py](model.py)                 | A model  | Uses the server's tools with a model.                                 |
| [agent.py](agent.py)                 | An agent | Uses the server's tools with an agent.                                |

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
| `agent.py` | `FOUNDRY_AGENT_NAME`    | A name for the agent it creates.                                       |

Run `az login`, unless you only run `model.py` with an API key. See the
[main README](../../../README.md#prerequisites) for prerequisites and roles.

## Run

Start the [server](server/README.md) in one terminal and leave it running. In another
terminal, from this folder, run either script:

```
python model.py
python agent.py
```

Each script first lists the tools it found. Then try:

- _What's happening with ticket INC-1001, and how do I fix my VPN?_ This uses two tools.
- _When does support end for Windows Server 2016?_

Each tool call is printed as `MCP call: ...`. Type `exit` to quit.

## Good to know

- Tools that Azure runs itself, such as code interpreter, web search and file search,
  aren't on this server. Add those to the agent directly.
- The help article search only matches words. Azure AI Search ranks results better and
  handles far more documents.
- If a script can't connect, check that the server is running at
  `http://127.0.0.1:8000/mcp`.
- Each run of `agent.py` adds a new version of the agent, which stays in your
  project after the script ends.
- Agents don't accept API keys, so `agent.py` always uses Entra ID.

# Azure AI Search

Answer questions from your own search index, with links to the sources. Microsoft also
calls this tool Foundry IQ. Compared with [file search](../03-file-search/README.md), you
control what's in the index and how it's searched, and other apps can use it too.

The sample index holds five made-up Zynsys help articles from
[articles.json](articles.json).

This tool belongs to Foundry agents, so there's no `model.py` version.

## Scripts

| Script                             | What it shows                                                 |
| ---------------------------------- | ------------------------------------------------------------- |
| [create_index.py](create_index.py) | Creates the index and uploads the help articles.              |
| [agent.py](agent.py)               | Saves the tool in an agent, then prints answers with sources. |

## Set up

From this folder, run:

```
pip install -r requirements.txt
cp .env.example .env
```

Then set the values in `.env`:

| Variable                 | Value                                                                  |
| ------------------------ | ---------------------------------------------------------------------- |
| `PROJECT_ENDPOINT`       | `https://<resource>.services.ai.azure.com/api/projects/<project-name>` |
| `SEARCH_CONNECTION_NAME` | The connection you create below.                                       |
| `SEARCH_ENDPOINT`        | `https://<search-service>.search.windows.net`                          |
| `MODEL_DEPLOYMENT_NAME`  | Your deployment name, not the model name.                              |
| `FOUNDRY_AGENT_NAME`     | A name for the agent it creates.                                       |
| `SEARCH_INDEX_NAME`      | A name for the index it creates.                                       |

Run `az login`. See the [main README](../../../README.md#prerequisites) for prerequisites
and roles.

You also need an Azure AI Search service:

1. In the Azure portal, open the search service. Under **Settings** > **Keys**, select
   **Both**, so that Entra ID sign-in works.
2. Under **Access control (IAM)**, give yourself **Search Service Contributor** and
   **Search Index Data Contributor**, so that `create_index.py` can create the index and
   upload articles.
3. Give the same two roles to your Foundry resource's managed identity, so that the agent
   can search.
4. In the [Foundry portal](https://ai.azure.com), open your project, then **Manage** >
   **Project details** > **Connected resources** > **Add connection**. Select
   **Foundry IQ**, then your search service. Put the connection's name in `.env`.

## Run

Create the index first, then chat with the agent:

```
python create_index.py
python agent.py
```

Try: _My VPN keeps disconnecting. What should I do?_ Type `exit` to quit.

## Choose a query type

`agent.py` uses `SIMPLE`, which needs the least setup. To use another type, change
`query_type` and add what the index needs:

| Type                     | Finds                                        | The index also needs            |
| ------------------------ | -------------------------------------------- | ------------------------------- |
| `SIMPLE`                 | Matching words                               | Nothing                         |
| `SEMANTIC`               | Matching words, then reranks them by meaning | A semantic configuration        |
| `VECTOR`                 | Similar meaning                              | A vector field and a vectorizer |
| `VECTOR_SIMPLE_HYBRID`   | Matching words and similar meaning           | A vector field and a vectorizer |
| `VECTOR_SEMANTIC_HYBRID` | Both, then reranks them by meaning           | All of the above                |

If you leave `query_type` out, the tool uses `VECTOR_SEMANTIC_HYBRID`.

## Good to know

- Azure AI Search is billed separately, even when you aren't using it.
- An agent can search one index with this tool.
- The article links are made up and don't open.
- Each run of `agent.py` adds a new version of the agent, which stays in your project
  after the script ends.
- Agents don't accept API keys, so `agent.py` always uses Entra ID.
- To set up vector search, see the
  [tool documentation](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).
- The [local MCP server](../../04-mcp/02-local/README.md) offers this same tool to any
  agent that connects to it.

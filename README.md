# azure-ai-code-samples

Code samples for building with Microsoft Foundry.

## Samples

| Sample | Description |
| --- | --- |
| [chat_client](chat_client) | A minimal multi-turn chat client using the Responses API. |
| [prompt_agent](prompt_agent) | Creates a Foundry prompt agent in code, then chats with it. |
| [agent_client](agent_client) | Talks to an already-saved Foundry agent by name. |

### Tools

Each folder has its own README with prerequisites, setup, and run steps.

| Tool | Description |
| --- | --- |
| [code_interpreter](tools/code_interpreter) | The model writes and runs Python in a sandbox. |
| [web_search](tools/web_search) | Answers grounded in current web results, with citations. |
| [file_search](tools/file_search) | Ask questions about your own documents. |
| [function_calling](tools/function_calling) | The model calls your own Python functions. |

### MCP integration

Each folder has its own README with prerequisites, setup, and run steps.

| Sample | Description |
| --- | --- |
| [remote_mcp](mcp_integration/remote_mcp) | Retrieve Microsoft Learn documentation through a remote MCP server. |
| [local_mcp](mcp_integration/local_mcp) | An agent calls a local Flask MCP server for sample order data. |

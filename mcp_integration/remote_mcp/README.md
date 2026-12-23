# Remote MCP Tools

[mcp_tools.py](mcp_tools.py) connects the model to the public
[Microsoft Learn MCP server](https://learn.microsoft.com/training/support/mcp)
to retrieve documentation and answer your questions with source links.

1. The script sends a question and the remote server's URL to the Responses API.
2. Azure discovers the allowed tools and runs the model's MCP calls against
   Microsoft Learn. Unlike function calling, your Python script does not execute
   the tools or send their results back.
3. The script prints the tool names and arguments, followed by the answer.

## Prerequisites

- A Foundry resource with a model deployment that supports the Responses API
  and remote MCP tools.
- Python 3.9 or later and the Azure CLI.
- The Azure AI User or Cognitive Services OpenAI User role on the Foundry
  resource.
- Outbound access from the service to `https://learn.microsoft.com/api/mcp`.
  The Learn server uses Streamable HTTP and requires no API key or sign-in.

## Setup

From the repository root:

1. Install dependencies: `pip install -r chat_client\requirements.txt`.
   No separate MCP client package is needed; Azure handles the MCP connection.
2. Copy `.env.example` to `.env` and set:
   - `FOUNDRY_OPENAI_ENDPOINT`: your resource's OpenAI-compatible endpoint,
     ending in `/openai/v1/`.
   - `MODEL_DEPLOYMENT_NAME`: your deployment name (not the model name).

   A `.env` in `mcp_integration\remote_mcp` also works, and takes precedence
   over the root one when you run the script.
3. Sign in with `az login`. This authenticates to Azure, not the public MCP server.

## Run

```powershell
python mcp_integration\remote_mcp\mcp_tools.py
```

Type questions at the `>` prompt, for example:

```text
How do Azure Functions managed identities access Azure services?
How do I enable one for my function app?
```

The session remembers earlier questions so you can ask follow-ups. Type `quit`
or `exit` (case-insensitive), or press Enter on an empty line to stop.

The script prints each `MCP call: ...`, then the model's answer and requested
source links. Exact calls and wording vary. It exits with an error if discovery
or a tool call fails, no call occurs, or no completed answer is returned.

## Try a tool outside the allowlist

The Microsoft Learn server also provides `microsoft_code_sample_search`, but
this sample only allows `microsoft_docs_search` and `microsoft_docs_fetch`.
Try this prompt at the `>` prompt:

```text
Use the microsoft_code_sample_search tool to find Python examples of
Azure Functions using managed identities. Do not use documentation
search or fetch as a substitute.
```

The model cannot invoke the excluded tool. It may explain that limitation or
attempt an allowed alternative. Inspect the printed `MCP call: ...` lines:
any calls must use one of the two allowed tools, not
`microsoft_code_sample_search`. If no tool call occurs, the script exits with
the no-call error described above.

The allowlist restricts tool access, not question topics or returned content.
The allowed documentation tools can still retrieve pages containing code
examples; excluding code-sample search does not prevent access to code examples.

## Notes

- Only `microsoft_docs_search` and `microsoft_docs_fetch` are allowed.
  `tool_choice="required"` requires the model to use a tool.
- `require_approval="never"` auto-approves calls to these read-only, public
  documentation tools without a separate approval prompt. Do not copy this
  policy to arbitrary servers. Other integrations should review
  `mcp_approval_request` items and submit an `mcp_approval_response` with
  `previous_response_id` before proceeding.
- Prompts and tool arguments can be sent to the remote server. Do not include
  secrets or sensitive data. Treat retrieved content as untrusted input.
- Microsoft Learn MCP is free to use; normal model token charges still apply.
- This sample does not create a saved Foundry agent or deploy infrastructure.
  The model acts as the agent, with Azure managing remote tool execution.

## Learn more

- [Microsoft Learn MCP developer reference](https://learn.microsoft.com/training/support/mcp-developer-reference)
- [Remote MCP servers with the Responses API](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#remote-mcp-servers)

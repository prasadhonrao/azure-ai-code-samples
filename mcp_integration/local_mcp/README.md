# Local MCP Tools with Flask

Run a local Flask MCP server that exposes made-up order data, then let an
interactive agent use it through the OpenAI Responses API.

- [server.py](server.py): a small, read-only MCP server at
  `http://127.0.0.1:8000/mcp`.
- [local_mcp_tools.py](local_mcp_tools.py): a Python MCP client that discovers
  the server's tools and bridges model function calls to MCP tool calls.

## How it differs from remote MCP

The [remote example](../remote_mcp) sends a public MCP URL to Azure, which
connects to that server directly. Azure cannot reach your machine's
`localhost`; using `server_url="http://127.0.0.1:8000/mcp"` there will not work.

Here, the agent client runs on your machine:

1. The official MCP Python SDK initializes the local connection and discovers
   tools through `tools/list`.
2. The client sends your question and the discovered tools' JSON schemas to
   Azure as function definitions.
3. When the model requests a function, the client invokes `tools/call` on Flask.
4. The client sends the MCP result back to the model to produce the answer.
   This repeats if more tool calls are needed.

This is real MCP communication between Python and Flask, not just a REST
endpoint labeled as MCP. The Flask server implements a minimal, stateless
Streamable HTTP subset: initialization, notifications, ping, tool discovery,
and tool calls, returning JSON rather than SSE. It negotiates protocol
`2025-06-18` (also accepting `2025-03-26` clients). It does not implement
resources, prompts, subscriptions, server-to-client requests, or resumable streams.
For a fuller MCP server, prefer the official SDK's server implementation;
Flask is used here to demonstrate the requested HTTP framework.

## Prerequisites

- Python 3.10 or later and the Azure CLI.
- A Foundry resource with a model deployment supporting the Responses API and
  function calling.
- The Azure AI User or Cognitive Services OpenAI User role on that resource.

The local server itself needs no Azure account or credentials.

## Setup

From the repository root, create a virtual environment and install dependencies:

```powershell
python -m venv mcp_integration\local_mcp\.venv
mcp_integration\local_mcp\.venv\Scripts\python.exe -m pip install -r mcp_integration\local_mcp\requirements.txt
```

Copy the root `.env.example` to `.env` and set:

- `FOUNDRY_OPENAI_ENDPOINT`: your resource's OpenAI-compatible endpoint ending
  in `/openai/v1/`.
- `MODEL_DEPLOYMENT_NAME`: your deployment name, not the model name.

A `.env` in `mcp_integration\local_mcp` also works, and takes precedence over
the root one when you run the client.

Sign in with `az login`.

## Run

Open two terminals at the repository root.

**Terminal 1 - start Flask:**

```powershell
mcp_integration\local_mcp\.venv\Scripts\python.exe mcp_integration\local_mcp\server.py
```

**Terminal 2 - start the agent client:**

```powershell
mcp_integration\local_mcp\.venv\Scripts\python.exe mcp_integration\local_mcp\local_mcp_tools.py
```

Try:

```text
Where is order GL-1001?
When will it arrive?
Compare its status with order GL-1002.
What about order GL-9999?
```

The server provides one tool, `get_order_status(order_id)`:

| Sample order | Status | Estimated delivery |
| --- | --- | --- |
| `GL-1001` | shipped | 2026-12-28 |
| `GL-1002` | processing | not yet available |

Unknown orders produce an explicit MCP tool error, which is printed and sent to
the model so it can explain the issue. The client prints local MCP calls,
results, and answers. Follow-ups remember earlier questions.
Type `quit` or `exit` (case-insensitive), submit an empty line, or press Ctrl+C
to stop the client. Stop Flask separately with Ctrl+C in Terminal 1.

## Notes

- Only Flask and the MCP connection run locally. The model still runs in Azure,
  and questions, tool schemas, and tool results are sent to it. Do not put
  sensitive data in this sample. Normal model token charges apply.
- Unlike the remote MCP sample, Azure sees ordinary function calls, not
  `mcp_call` output items. The local client controls execution; MCP approval
  settings such as `require_approval` do not apply to this bridge.
- This read-only demo invokes advertised tools automatically. Add explicit user
  approval before adapting it to tools that modify data or have side effects.
- Flask binds only to `127.0.0.1`, restricts Host headers, rejects browser Origin
  headers, and runs without debug mode. It has no authentication and uses the
  development server: do not expose it through a tunnel or deploy it as-is.
- Opening `/mcp` in a browser returns HTTP 405: this sample uses MCP POST
  messages and does not offer a GET event stream.
- If the client reports connection refused, start Flask first. If port 8000
  is occupied, choose a free port in `server.py` and update `MCP_SERVER_URL` in
  `local_mcp_tools.py` to match.
- API, transport, and protocol failures surface as errors. Tool-use loops are
  limited to ten rounds per question to avoid unbounded model requests.

## Tests

The tests use a real local HTTP connection and a mocked model; Azure credentials
are not needed:

```powershell
mcp_integration\local_mcp\.venv\Scripts\python.exe -m unittest discover -s mcp_integration\local_mcp -p "test_*.py" -v
```

## Learn more

- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Streamable HTTP transport](https://modelcontextprotocol.io/specification/2025-06-18/basic/transports)
- [Function calling with the Responses API](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#function-calling)

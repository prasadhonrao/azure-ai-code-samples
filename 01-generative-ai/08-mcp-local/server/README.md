# Local MCP server

A small Model Context Protocol (MCP) server built with Flask. Its one tool,
`get_order_status`, looks up made-up orders `GL-1001` and `GL-1002`.

It doesn't call Azure, so it needs no `.env`. Both
[local MCP samples](../README.md) use it.

## Run

From this folder:

```
pip install -r requirements.txt
python server.py
```

Leave it running while you use a sample, and press Ctrl+C to stop it.

## Good to know

- It uses `http://127.0.0.1:8000/mcp`, so port 8000 must be free.
- It has no authentication. It only accepts connections from your computer; don't
  expose it to a network as it is.

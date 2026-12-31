# Local MCP server

A small Model Context Protocol (MCP) server built with Flask, for Zynsys IT support. Both
[local MCP samples](../README.md) use it.

- [server.py](server.py) handles the MCP messages.
- [tools.py](tools.py) holds the three tools.
- [articles.json](articles.json) holds the made-up help articles.

It doesn't call Azure, so it needs no `.env`. `get_product_lifecycle` calls
[endoflife.date](https://endoflife.date), so that tool needs internet access.

## Run

From this folder:

```
pip install -r requirements.txt
python server.py
```

Leave it running while you use a sample, and press Ctrl+C to stop it.

## Add a tool

In `tools.py`, write the function, add it to `FUNCTIONS`, and describe it in `TOOLS`.
Then restart the server. The samples find it on their next run.

## Good to know

- It uses `http://127.0.0.1:8000/mcp`, so port 8000 must be free.
- It has no authentication. It only accepts connections from your computer; don't
  expose it to a network as it is.

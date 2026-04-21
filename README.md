# test-mcp

build
```bash
 docker build --no-cache -t my-mcp-server .
```

call
```bash
curl --location --request POST 'localhost:8000/mcp' \
--header 'Accept: application/json, text/event-stream' \
--header 'Content-Type: application/json' \
--data-raw '{
    "jsonrpc": "2.0",
    "id": 2,
    "method": "tools/call",
    "params": {
        "name": "get_time",
        "arguments": {}
    }
}'
```

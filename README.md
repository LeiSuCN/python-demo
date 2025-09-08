# python-demo

## Minimal HTTP server

A minimal HTTP server using Python's standard library is provided in `server.py`.

### Run

```bash
python server.py --host 0.0.0.0 --port 8000
```

Defaults: `--host 127.0.0.1`, `--port 8000`.

### Endpoints

- `GET /`: returns `{ "message": "Hello from Python HTTP server" }`
- `GET /ping`: returns `{ "pong": true }`
- `POST /echo`: echoes request body
  - If `Content-Type: application/json`, echoes parsed JSON
  - Otherwise echoes raw text

### Examples

```bash
curl http://127.0.0.1:8000/
curl http://127.0.0.1:8000/ping
curl -X POST http://127.0.0.1:8000/echo -d "hello"
curl -X POST http://127.0.0.1:8000/echo -H "Content-Type: application/json" -d '{"a":1}'
```

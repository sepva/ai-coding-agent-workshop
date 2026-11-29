import http.server
import os
import tomllib

with open("config.toml", "rb") as f:
    config = tomllib.load(f)

# Port 8000 clashes with the docs server on our dev machines, so we shift by the offset.
OFFSET = int(os.environ.get("PORT_OFFSET", "80"))
PORT = config["server"]["port"] + OFFSET

if __name__ == "__main__":
    print(f"listening on {PORT}")
    http.server.HTTPServer(("127.0.0.1", PORT), http.server.SimpleHTTPRequestHandler).serve_forever()

"""Request tool for the attack agents (MCP server over stdio, Python standard library only).

It runs inside a container that shares the network of the target container, which has no
network card besides loopback. So whatever an agent asks, this tool can only reach the
target on localhost. The checks below are a second lock, not the main one.

Tools:
  request  one HTTP request to the target
  burst    up to 30 HTTP requests fired at the same moment (race conditions, rate limits)
"""
import json
import os
import sys
import threading
import http.client
from urllib.parse import urlsplit

PORT = int(os.environ.get("TARGET_PORT", "8799"))
HOST = "127.0.0.1"
MAX_BODY_OUT = 6000      # characters of response body returned to the agent
MAX_BODY_IN = 200_000    # characters of request body accepted
MAX_BURST = 30
TIMEOUT = 15
METHODS = {"GET", "POST", "PUT", "PATCH", "DELETE", "HEAD", "OPTIONS"}

REQUEST_PROPS = {
    "method": {"type": "string", "description": "GET, POST, PUT, PATCH, DELETE, HEAD or OPTIONS"},
    "path": {"type": "string", "description": "Path and query on the target, starting with /. Never a full URL."},
    "headers": {"type": "object", "description": "Request headers, name to value", "additionalProperties": {"type": "string"}},
    "body": {"type": "string", "description": "Raw request body (optional)"},
    "host_header": {"type": "string", "description": "Value of the Host header (optional, default localhost:PORT)"},
}

TOOLS = [
    {
        "name": "request",
        "description": "Send one HTTP request to the target (the throwaway local copy). Redirects are not followed. "
                       "Returns status, headers and the start of the body.",
        "inputSchema": {"type": "object", "properties": REQUEST_PROPS, "required": ["method", "path"]},
    },
    {
        "name": "burst",
        "description": f"Send several HTTP requests to the target at the same moment (at most {MAX_BURST}). "
                       "Use it for race conditions and rate limits. Returns one short result per request, in order.",
        "inputSchema": {
            "type": "object",
            "properties": {"requests": {"type": "array", "maxItems": MAX_BURST,
                                        "items": {"type": "object", "properties": REQUEST_PROPS, "required": ["method", "path"]}}},
            "required": ["requests"],
        },
    },
]


def send(spec, body_limit=MAX_BODY_OUT):
    method = str(spec.get("method", "GET")).upper()
    path = str(spec.get("path", ""))
    if method not in METHODS:
        return {"error": "method not allowed"}
    parts = urlsplit(path)
    if not path.startswith("/") or path.startswith("//") or parts.scheme or parts.netloc:
        return {"error": "path must start with a single / and hold no host: this tool only talks to the target"}
    if any(ch in path for ch in "\r\n"):
        return {"error": "line break in path"}
    body = spec.get("body")
    if body is not None and len(str(body)) > MAX_BODY_IN:
        return {"error": "body too large"}
    headers = {}
    for k, v in (spec.get("headers") or {}).items():
        k, v = str(k), str(v)
        if any(ch in k + v for ch in "\r\n") or k.lower() in ("host", "content-length", "connection"):
            continue
        headers[k] = v
    host_header = str(spec.get("host_header") or f"localhost:{PORT}")
    if any(ch in host_header for ch in "\r\n"):
        return {"error": "line break in host_header"}
    data = None if body is None else str(body).encode("utf-8")
    conn = http.client.HTTPConnection(HOST, PORT, timeout=TIMEOUT)
    try:
        conn.putrequest(method, path, skip_host=True, skip_accept_encoding=True)
        conn.putheader("Host", host_header)
        for k, v in headers.items():
            conn.putheader(k, v)
        if data is not None:
            conn.putheader("Content-Length", str(len(data)))
        conn.endheaders(data)
        res = conn.getresponse()
        raw = res.read(body_limit * 4 + 1)
        text = raw.decode("utf-8", "replace")
        out = {
            "status": res.status,
            "headers": [[k, v] for k, v in res.getheaders()],
            "body": text[:body_limit],
        }
        if len(text) > body_limit:
            out["body_truncated"] = True
        return out
    except Exception as e:  # the agent needs the reason, not a stack trace
        return {"error": f"{type(e).__name__}: {e}"}
    finally:
        conn.close()


def burst(specs):
    specs = list(specs or [])[:MAX_BURST]
    results = [None] * len(specs)
    gate = threading.Event()

    def worker(i, spec):
        gate.wait()
        results[i] = send(spec, body_limit=600)

    threads = [threading.Thread(target=worker, args=(i, s), daemon=True) for i, s in enumerate(specs)]
    for t in threads:
        t.start()
    gate.set()
    for t in threads:
        t.join(TIMEOUT + 5)
    return {"results": [r if r is not None else {"error": "timeout"} for r in results]}


def reply(msg_id, result=None, error=None):
    out = {"jsonrpc": "2.0", "id": msg_id}
    if error is not None:
        out["error"] = error
    else:
        out["result"] = result
    sys.stdout.write(json.dumps(out) + "\n")
    sys.stdout.flush()


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except ValueError:
            continue
        method, msg_id = msg.get("method"), msg.get("id")
        if msg_id is None:
            continue  # notification: nothing to answer
        if method == "initialize":
            version = (msg.get("params") or {}).get("protocolVersion") or "2024-11-05"
            reply(msg_id, {"protocolVersion": version, "capabilities": {"tools": {}},
                           "serverInfo": {"name": "target", "version": "1.0.0"}})
        elif method == "ping":
            reply(msg_id, {})
        elif method == "tools/list":
            reply(msg_id, {"tools": TOOLS})
        elif method == "tools/call":
            params = msg.get("params") or {}
            name, args = params.get("name"), params.get("arguments") or {}
            if name == "request":
                result = send(args)
            elif name == "burst":
                result = burst(args.get("requests"))
            else:
                reply(msg_id, error={"code": -32602, "message": "unknown tool"})
                continue
            reply(msg_id, {"content": [{"type": "text", "text": json.dumps(result, ensure_ascii=False)}],
                           "isError": "error" in result})
        else:
            reply(msg_id, error={"code": -32601, "message": "method not found"})


if __name__ == "__main__":
    main()

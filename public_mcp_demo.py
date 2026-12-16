"""Talk to the Selvia AI MCP server from plain Python, no SDK needed.

By default it uses the public, read-only server (no account, no key): it lists the tools
and reads the start of the API guide.

    python public_mcp_demo.py

With your key it uses the full server and lists your avatars:

    SELVIA_API_KEY=sk_live_... python public_mcp_demo.py --account

Python 3.8+ standard library only. Speaks MCP over Streamable HTTP (JSON-RPC 2.0).
"""

import json
import os
import sys
import urllib.request

PUBLIC_URL = os.environ.get("SELVIA_MCP_URL", "https://talk.selviaai.com/mcp/public")
ACCOUNT_URL = "https://talk.selviaai.com/mcp"
PROTOCOL_VERSION = "2025-06-18"


class MCPClient:
    def __init__(self, url, api_key=None):
        self.url = url
        self.api_key = api_key
        self.session_id = None
        self.next_id = 1

    def _post(self, payload):
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "MCP-Protocol-Version": PROTOCOL_VERSION,
        }
        if self.session_id:
            headers["Mcp-Session-Id"] = self.session_id
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        req = urllib.request.Request(self.url, data=json.dumps(payload).encode(), headers=headers, method="POST")
        with urllib.request.urlopen(req, timeout=60) as res:
            self.session_id = res.headers.get("Mcp-Session-Id") or self.session_id
            body = res.read().decode()
            if not body.strip():
                return None
            if "text/event-stream" in res.headers.get("Content-Type", ""):
                return self._from_sse(body, payload.get("id"))
            return json.loads(body)

    @staticmethod
    def _from_sse(body, want_id):
        """Pick the JSON-RPC response with our id out of a server-sent-events stream."""
        for event in body.split("\n\n"):
            data = "\n".join(line[5:].lstrip() for line in event.splitlines() if line.startswith("data:"))
            if data:
                msg = json.loads(data)
                if msg.get("id") == want_id:
                    return msg
        return None

    def request(self, method, params=None):
        msg_id = self.next_id
        self.next_id += 1
        reply = self._post({"jsonrpc": "2.0", "id": msg_id, "method": method, "params": params or {}})
        if reply is None:
            raise RuntimeError(f"No answer to {method}")
        if "error" in reply:
            raise RuntimeError(f"{method}: {reply['error']}")
        return reply["result"]

    def notify(self, method, params=None):
        self._post({"jsonrpc": "2.0", "method": method, "params": params or {}})

    def connect(self):
        info = self.request(
            "initialize",
            {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {},
                "clientInfo": {"name": "selvia-ai-mcp-example", "version": "1.0.0"},
            },
        )
        self.notify("notifications/initialized")
        return info

    def call_tool(self, name, arguments=None):
        result = self.request("tools/call", {"name": name, "arguments": arguments or {}})
        return "\n".join(c.get("text", "") for c in result.get("content", []) if c.get("type") == "text")


def main():
    account = "--account" in sys.argv
    key = os.environ.get("SELVIA_API_KEY") if account else None
    if account and not (key or "").startswith("sk_"):
        sys.exit("Set SELVIA_API_KEY to a key from the Selvia AI console (API keys).")

    client = MCPClient(ACCOUNT_URL if account else PUBLIC_URL, key)
    info = client.connect()
    print(f"Connected to {info.get('serverInfo', {}).get('name', 'Selvia AI')}\n")

    tools = client.request("tools/list").get("tools", [])
    print(f"{len(tools)} tools:")
    for t in tools:
        first_line = (t.get("description") or "").strip().splitlines()[0:1]
        print(f"  - {t['name']}: {first_line[0] if first_line else ''}")

    names = {t["name"] for t in tools}
    if account and "list_avatars" in names:
        print("\nYour avatars:\n" + client.call_tool("list_avatars"))
    elif "read_guide" in names:
        guide = client.call_tool("read_guide", {"topic": "start"})
        print("\nThe API guide starts:\n" + guide[:800] + "...")


if __name__ == "__main__":
    main()

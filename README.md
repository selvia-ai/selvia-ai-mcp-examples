# Selvia AI MCP examples

Give your AI agent a face. Connect Claude, ChatGPT, Cursor, VS Code or Claude Code to [Selvia AI](https://selviaai.com/) over MCP, then build live, realistic 3D talking avatars just by chatting: pick a face and voice, teach it your website, add tools, and get the embed code.

## Connect in 30 seconds

The server is `https://talk.selviaai.com/mcp` (Streamable HTTP). Sign in with your Selvia AI account when your app asks. New accounts include 60 free minutes a month.

| App | How |
|---|---|
| **Claude** (web, desktop, mobile) | Settings > Connectors > Add custom connector, paste `https://talk.selviaai.com/mcp`, then **Connect** and sign in. |
| **ChatGPT** | Plugins > **+** > Add custom MCP server, name it Selvia AI, paste the URL, then sign in. |
| **Claude Code** | `claude mcp add --transport http selvia-ai https://talk.selviaai.com/mcp` ([configs/claude-code.sh](configs/claude-code.sh)) |
| **Cursor** | Copy [configs/.cursor/mcp.json](configs/.cursor/mcp.json) into your project's `.cursor/` folder, or open this link: `cursor://anysphere.cursor-deeplink/mcp/install?name=selvia-ai&config=eyJ1cmwiOiJodHRwczovL3RhbGsuc2VsdmlhYWkuY29tL21jcCJ9` |
| **VS Code** | Run [configs/vscode.sh](configs/vscode.sh), then MCP: List Servers > selvia-ai > Start > Authenticate. |

Prefer an API key? Create one under [API keys in the Selvia AI console](https://console.selviaai.com/dashboard/developers) and send `Authorization: Bearer $SELVIA_API_KEY` instead of signing in (see the commented line in `configs/claude-code.sh`).

## Try these prompts

Copy one into your connected app:

1. **Make an avatar:** "Make me a receptionist avatar for a dental clinic called Bright Smile. Friendly, short answers. Pick a face and a free voice that suit each other, then give me a preview link."
2. **Start from a template:** "Show me the Selvia AI starter kits and make me a copy of the customer support one for my bike shop."
3. **Teach it your business:** "Have my avatar read https://example.com and tell me when it has finished learning."
4. **Languages:** "Let my avatar answer visitors in English, Spanish and Hindi, in whichever language they speak."
5. **Connect your systems:** "Add a tool so my avatar can look up an order by its number at https://api.example.com/selvia/check-order. Then send it a test call."
6. **Go live:** "Give me the embed code for my avatar and only allow it on example.com."

Anything that deletes or costs money asks you first.

## No account? Try the public server

`https://talk.selviaai.com/mcp/public` is read-only and needs no key: the available faces, the API guide and the API routes. Good for letting an AI agent read the docs before you sign up.

```bash
python public_mcp_demo.py                                    # public server, no key
SELVIA_API_KEY=sk_live_... python public_mcp_demo.py --account   # your account: lists your avatars
```

[`public_mcp_demo.py`](public_mcp_demo.py) is a dependency-free Python client (about 100 lines) that speaks MCP over Streamable HTTP: `initialize`, `tools/list` and `tools/call`. Handy if you're wiring Selvia AI into your own agent framework.

## What the MCP server can do

| Area | Tools |
|---|---|
| Avatars | `list_avatars`, `get_avatar`, `create_avatar`, `update_avatar`, `preview_avatar` |
| Look and sound | `list_faces`, `list_voices`, `list_starter_kits`, `use_starter_kit` |
| On your website | `get_embed_code` |
| Live calls | `start_session`, `send_message`, `stop_session`, `list_sessions` |
| Your systems | `save_tool`, `save_hook`, `test_action`, `list_actions` |
| Everything else | `read_guide`, `find_api_routes`, `api_read`, `api_create`, `api_update`, `api_delete` |

## Next steps

- [Selvia AI MCP setup docs](https://selviaai.com/docs/api/mcp): every app, step by step.
- [`js-quickstart`](https://github.com/selvia-ai/js-quickstart): put an avatar on a web page.
- [`python-quickstart`](https://github.com/selvia-ai/python-quickstart): start calls and add tools from Python.
- [`react-demo`](https://github.com/selvia-ai/react-demo): a reusable `<SelviaAvatar />` component.

## License

MIT

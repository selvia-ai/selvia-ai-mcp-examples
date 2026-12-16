#!/usr/bin/env sh
# Add the Selvia AI MCP server to Claude Code.

# Sign in with your Selvia AI account (OAuth). Claude Code opens the sign-in page.
claude mcp add --transport http selvia-ai https://talk.selviaai.com/mcp

# Or use an API key from the environment instead of signing in:
# claude mcp add --transport http selvia-ai https://talk.selviaai.com/mcp \
#   --header "Authorization: Bearer $SELVIA_API_KEY"

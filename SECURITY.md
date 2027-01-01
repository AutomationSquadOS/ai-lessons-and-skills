# Security

This repository holds text files, five skills, a build script and one small MCP server.

- The MCP server (`mcp/server.mjs`) only reads files that ship with it. It makes no network calls, writes nothing and collects nothing.
- `tools/build.py` downloads public files from automationsquad.ai only, and refuses to write anything that looks like a key, a token or a private address.
- No keys or secrets are stored here.

**Found a problem?** Please report it privately: open the repository's **Security** tab and choose **Report a vulnerability**. If that is not available, open an issue that says only "security report" and we will reach out. Please do not post details in public.

Only the latest commit on `main` is supported.

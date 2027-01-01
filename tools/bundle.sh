#!/usr/bin/env bash
# Build the MCP bundle (.mcpb): the server, its two dependencies and the lesson files in one file.
#   tools/bundle.sh [output.mcpb]
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
out="${1:-$root/automation-squad-lessons.mcpb}"
stage="$(mktemp -d)"
cp -r "$root/courses" "$root/skills" "$root/catalog.json" "$root/package.json" "$root/package-lock.json" "$root/LICENSE" "$root/LICENSE-lessons.md" "$stage/"
mkdir "$stage/mcp" && cp "$root/mcp/server.mjs" "$stage/mcp/"
cp "$root/mcp/manifest.json" "$stage/manifest.json"
cp "$root/.claude-plugin/icon.png" "$stage/icon.png"
(cd "$stage" && npm ci --omit=dev --ignore-scripts --silent)
npx -y @anthropic-ai/mcpb@2 validate "$stage/manifest.json"
npx -y @anthropic-ai/mcpb@2 pack "$stage" "$out"

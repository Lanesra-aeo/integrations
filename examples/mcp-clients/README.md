# Connect an assistant to Lanesra

For ChatGPT, Claude, Gemini, Perplexity, Grok and Mistral Vibe, follow the [custom connector guide](../../docs/ai-assistants.md). They use the Lanesra URL directly.

## Sign in with OAuth

Merge the Lanesra entry into your existing configuration. Keep any other servers. Choose one configuration per client. After connecting, ask “Which Lanesra projects can I access?” and sign in when prompted. Verify the workspace and the return address on the consent screen.

| Client | File | Where to use it |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/mcp/) | [Plugin](../../plugins/lanesra/.codex-plugin/plugin.json) | Follow the [plugin install steps](../../README.md#install-as-a-plugin) |
| [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-mcp-servers) | [copilot.mcp-config.json](copilot.mcp-config.json) | `~/.copilot/mcp-config.json`. Enables six read tools for projects, rankings, visibility, sources and metric definitions. |
| [VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration) with Copilot | [vscode.oauth.json](vscode.oauth.json) | `.vscode/mcp.json` in a trusted workspace |
| [Cursor](https://cursor.com/guides/coding-agent-mcp) | [cursor.oauth.json](cursor.oauth.json) | `~/.cursor/mcp.json` or the project’s `.cursor/mcp.json` |
| [Zed](https://zed.dev/docs/ai/mcp) | [zed.settings.json](zed.settings.json) | Add the entry to `context_servers` in Zed settings |
| [OpenCode v2](https://opencode.ai/docs/mcp-servers) | [opencode.json](opencode.json) | Merge into `mcp.servers` in the project’s `opencode.jsonc`. Use `/mcps` to sign in. |

## Microsoft 365 Copilot

[Microsoft’s remote MCP guide](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/configure-plugin-mcp-servers) requires a supported tenant and an existing Microsoft 365 app. The [manifest fragment](microsoft365.fragment.json) targets schema 1.30.

1. In Microsoft’s Developer Portal, register a dynamic client registration configuration for `https://app.lanesra.ai/mcp`. The scope is `mcp`.
2. Replace `REPLACE_WITH_DCR_CONFIG_ID` with that configuration’s reference ID. Keep tokens and client secrets out of the manifest.
3. Append the entry to the app’s `agentConnectors` array. Validate the complete app package, test it in your test tenant and authorize Lanesra as the intended user.

## Clients that require an API key

For these older configurations, replace `lns_live_your_key_here` with a personal key from **Integrations → MCP**. Keep the resulting file private and out of version control.

| File | Client | Where it goes |
| --- | --- | --- |
| [claude-code.sh](claude-code.sh) | Claude Code | Run once in a terminal |
| [claude_desktop_config.json](claude_desktop_config.json) | Claude Desktop | Legacy Node.js bridge for clients without remote connectors |
| [cursor.mcp.json](cursor.mcp.json) | Cursor | Private user configuration |
| [vscode.mcp.json](vscode.mcp.json) | VS Code | Private user configuration |
| [standard.mcp.json](standard.mcp.json) | Other MCP clients | Clients that support `mcpServers` and bearer headers |

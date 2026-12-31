# Connecting AI assistants

Add **Lanesra** as a remote MCP server with Streamable HTTP. Use this URL for production.

```text
https://app.lanesra.ai/mcp
```

Sign in on Lanesra, choose your workspace and check the return address before approving. The app starts with Viewer access. You need a verified email, an active plan with MCP access and a role that permits connecting apps. An account with only the built-in Viewer role cannot connect an app. Your workspace administrator may also restrict custom connectors.

## Web and desktop assistants

In Claude, open [Lanesra by Lanesra AI](https://claude.ai/plugins/id/plugin_01LucRPnJBDr8yizzvUVCmXR) and choose **Connect**. Confirm that the server is `https://app.lanesra.ai/mcp`. If you already connected Lanesra, ask which projects you can see before adding another entry.

For a custom connection, use the steps below. Availability depends on your plan and workspace settings.

| Assistant | Where to add Lanesra |
| --- | --- |
| [ChatGPT](https://developers.openai.com/plugins/deploy/connect-chatgpt) | Open Plugins, choose **+ → Add custom MCP server**, enter the URL and select OAuth. Review the permissions and create the plugin. |
| [Claude](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp) | In **Connectors**, add a custom connector. Use OAuth with Claude’s published identity or automatic registration. An organization admin may need to add the connector first. |
| [Gemini](https://support.google.com/gemini/answer/17209137?hl=en) | On the web, open **Settings → Connected Apps → Custom apps** and add the URL. Google currently limits setup to US adults with an eligible personal account, English and History enabled. |
| [Perplexity](https://www.perplexity.ai/changelog/what-we-shipped---march-13-2026) | In **Settings → Connectors**, add a custom remote connector and select OAuth. Requires a plan that supports remote connectors. |
| [Grok](https://docs.grok.com/grok/connectors) | On [Connectors](https://grok.com/connectors), choose **New Connector → Custom** and provide the URL. |
| [Mistral Vibe Work](https://docs.mistral.ai/vibe/work/web/connectors/mcp-connectors) | As an administrator, choose **Connectors → Add Connector → Custom MCP Connector**. Enter the name and URL, then connect with OAuth. |

## Developer tools and managed workspaces

[Install the plugin](../README.md#install-as-a-plugin) for Codex, Claude Code or Gemini CLI. To configure only the server in Codex, you can also run the following command and follow the sign-in prompt.

```sh
codex mcp add lanesra --url https://app.lanesra.ai/mcp
```

If Codex shows the server as signed out, run `codex mcp login lanesra`. Check with `codex mcp list`.

[Client configurations](../examples/mcp-clients) cover GitHub Copilot CLI, VS Code, Cursor, OpenCode v2 and Zed. The [Microsoft 365 instructions](../examples/mcp-clients#Microsoft-365-Copilot) include a manifest fragment for tenant administrators.

## Verify the connection

Ask “Which Lanesra projects can I access?” The first tool call may open sign-in even if the assistant already lists tools. Pick a returned project and ask for its visibility with the capture date. If a project is missing, check the selected workspace and [your role](authentication.md). Disconnect unused apps under **Integrations → MCP → Connections**.

## Refresh an existing connection

Keep the existing server URL. Refresh the tool list in the client or start a fresh session. Ask for the latest capture and its schedule using `get_capture_status`. If the client lists tools before login, sign in before trying to read a project. Check [project permissions](tools.md#project-setup-and-permissions) if you can see results but cannot change a schedule. Updating a plugin leaves your access unchanged.

## What to ask

Once connected, ask in plain language. For example:

- "How many cited pages has Lanesra read from the latest capture? Is reading complete?"
- "What did the latest site check report about my homepage and navigation? Do not run another check."
- "Compare visibility across project audiences over the last seven days. Flag any audience with too few answers."
- "What's my AI visibility this week, and where do I rank among tracked brands?"
- "Which sources does AI read when it recommends a competitor instead of me?"
- "Has my visibility moved in the last 30 days?"
- "What does share of voice mean, and how is it calculated?"

More: [Prompts](https://docs.lanesra.ai/mcp-prompts) and [Use cases](https://docs.lanesra.ai/mcp-use-cases) on docs.lanesra.ai.

## In the browser

The Lanesra dashboard also registers read-only tools for AI agents working inside the browser, through WebMCP. This is experimental. See [WebMCP](https://docs.lanesra.ai/webmcp).

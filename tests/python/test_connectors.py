"""Offline checks for the public plugin packages."""

import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
PLUGIN = ROOT / "plugins/lanesra"


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


class ConnectorTests(unittest.TestCase):
    def test_remote_and_listings(self):
        registry = load(ROOT / "server.json")
        gemini = load(ROOT / "gemini-extension.json")
        claude = load(PLUGIN / ".claude-plugin/plugin.json")
        codex = load(PLUGIN / ".codex-plugin/plugin.json")
        market = load(ROOT / ".claude-plugin/marketplace.json")["plugins"][0]
        self.assertEqual((ROOT / market["source"]).resolve(), PLUGIN)
        self.assertEqual(codex["mcpServers"], "./.mcp.json")
        url = "https://app.lanesra.ai/mcp"
        self.assertEqual(registry["remotes"], [{"type": "streamable-http", "url": url}])
        self.assertEqual(load(PLUGIN / codex["mcpServers"])["mcpServers"],
                         {"lanesra": {"type": "http", "url": url}})
        self.assertEqual(gemini["mcpServers"], {"lanesra": {"httpUrl": url}})
        for manifest in (claude, codex, gemini):
            self.assertEqual(manifest["version"], registry["version"])
            self.assertEqual(manifest["name"], "lanesra")
        for manifest in (claude, codex, market):
            self.assertEqual(manifest["homepage"], "https://lanesra.ai")
        self.assertEqual(codex["interface"]["websiteURL"], registry["websiteUrl"])
        for key in ("logo", "logoDark", "composerIcon", "composerIconDark"):
            image = PLUGIN / codex["interface"][key]
            self.assertTrue(image.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"), key)

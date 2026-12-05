import json
from pathlib import Path
import unittest
from urllib.parse import parse_qs, urlsplit
import re

ROOT = Path(__file__).resolve().parents[1]

class ExtensionTests(unittest.TestCase):
    def test_scoped_pinned_service(self):
        manifest = json.loads((ROOT / "qwen-extension.json").read_text())
        self.assertEqual(manifest["displayName"], 'Qwen Image')
        self.assertEqual(set(manifest["mcpServers"]), {'qwen-image'})
        server = manifest["mcpServers"]['qwen-image']
        self.assertEqual(server["command"], "uvx")
        self.assertRegex(server["args"][0], r"^mcp-qwen-image==[0-9]+(?:\.[0-9]+)+$")
        self.assertEqual(server["env"], {"ACEDATACLOUD_API_TOKEN": "${ACEDATACLOUD_QWEN_IMAGE_TOKEN}"})
        self.assertEqual(len(server["includeTools"]), len(set(server["includeTools"])))
        self.assertTrue(all(tool.startswith('qwen_image_') for tool in server["includeTools"]))
        self.assertIn('qwen_image_list_models', server["includeTools"])
        self.assertIn('qwen_image_get_task', server["includeTools"])
        self.assertNotIn("trust", server)
        self.assertNotIn("settings", manifest)

    def test_guides_and_artwork(self):
        self.assertTrue((ROOT / "assets/icon.png").read_bytes().startswith(b"\x89PNG"))
        command = ROOT / "commands" / 'qwen-image-guide.md'
        self.assertIn('qwen_image_list_models', command.read_text())
        for path in ("README.md", "readme/README_zh_Hans.md", "QWEN.md"):
            text = (ROOT / path).read_text()
            self.assertIn('ACEDATACLOUD_QWEN_IMAGE_TOKEN' if "README" in path else 'qwen_image_get_task', text)
            source = "github" if "README" in path else "qwen-code"
            urls = re.findall(r"\]\((https://platform[.]acedata[.]cloud/[^)]+)\)", text)
            self.assertTrue(urls)
            for url in urls:
                self.assertEqual(parse_qs(urlsplit(url).query), {"utm_source": [source], "utm_medium": ["referral"], "utm_campaign": ["evergreen"]})

if __name__ == "__main__":
    unittest.main()

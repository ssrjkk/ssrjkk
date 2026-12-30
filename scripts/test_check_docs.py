"""Regression tests for Markdown and HTML preview links."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import check_docs


class LinkTests(unittest.TestCase):
    def test_html_previews_and_markdown_resolve_from_document(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            docs = root / "docs"
            docs.mkdir()
            (docs / "valid photo.jpg").touch()
            with patch.object(check_docs, "ROOT", root):
                valid = '<a href="valid%20photo.jpg"><img src="valid%20photo.jpg"></a>'
                self.assertEqual(check_docs.check_links(valid, docs), [])
                self.assertEqual(check_docs.check_links('[photo](valid%20photo.jpg)', docs), [])
                missing = '<a href="missing-a.jpg"><img src="missing-b.jpg"></a>'
                self.assertEqual(len(check_docs.check_links(missing, docs)), 2)
                self.assertEqual(check_docs.check_links('<img src="https://example.invalid/photo">', docs), [])
                self.assertEqual(check_docs.check_links('[external](//example.invalid/path) [anchor](#intro)', docs), [])
                self.assertEqual(len(check_docs.check_links('[bad](../../outside.md)', docs)), 1)

    def test_malformed_http_preview_links_are_reported_not_ignored(self):
        for target in ("https://", "http:///missing", "https://[invalid", "https://example.invalid:bad"):
            with self.subTest(target=target):
                self.assertEqual(len(check_docs.check_links(f'<img src="{target}">')), 1)
        self.assertEqual(check_docs.check_links('<img src="https://example.invalid/photo.jpg">'), [])

if __name__ == "__main__":
    unittest.main()

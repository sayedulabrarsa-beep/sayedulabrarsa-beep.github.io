"""Regression tests for legacy Health Tips redirect stubs.

Run with: python3 -m unittest scripts.test_ht_redirects
These tests exercise the generator without changing repository files.
"""
import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "_src" / "ht_urls.py"
SPEC = importlib.util.spec_from_file_location("ht_urls_under_test", MODULE_PATH)
ht_urls = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ht_urls)


class RedirectStubTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.site_root = Path(self.temp_dir.name)
        ht_urls.R = self.site_root

    def tearDown(self):
        self.temp_dir.cleanup()

    def write_target(self, slug):
        target = self.site_root / "health-tips" / slug / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(
            '<html><head><title>Example article</title>'
            '<meta name="description" content="A concise description.">'
            '</head><body></body></html>',
            encoding="utf-8",
        )

    def test_legacy_stub_has_no_noindex(self):
        self.write_target("sample-topic")
        html = ht_urls.stub("sample-topic")
        # noindex beside a canonical redirect sends Google mixed signals
        self.assertNotIn("noindex", html)

    def test_legacy_stub_canonical_points_to_health_tips_url(self):
        self.write_target("sample-topic")
        html = ht_urls.stub("sample-topic")
        self.assertIn(
            '<link rel="canonical" href="https://sayedulabrar.site/health-tips/sample-topic/">',
            html,
        )

    def test_legacy_stub_retains_immediate_redirect_and_fallback_link(self):
        self.write_target("sample-topic")
        html = ht_urls.stub("sample-topic")
        self.assertIn('<meta http-equiv="refresh" content="0; url=/health-tips/sample-topic/">', html)
        self.assertIn('location.replace("/health-tips/sample-topic/"+location.search+location.hash)', html)
        self.assertIn('href="/health-tips/sample-topic/"', html)

    def test_bangla_stub_uses_bangla_language(self):
        self.write_target("sample-topic-bangla")
        html = ht_urls.stub("sample-topic-bangla")
        self.assertIn('<html lang="bn">', html)
        self.assertIn("এই লেখাটি এখন হেলথ টিপস বিভাগে আছে:", html)


if __name__ == "__main__":
    unittest.main()

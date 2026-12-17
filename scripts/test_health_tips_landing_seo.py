"""SEO regression checks for the Health Tips landing page."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "health-tips" / "index.html"


class HealthTipsLandingSEOTests(unittest.TestCase):
    def test_landing_page_has_descriptive_bilingual_h1(self):
        html = PAGE.read_text(encoding="utf-8")
        match = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
        self.assertIsNotNone(match)
        heading = re.sub(r"<[^>]+>", " ", match.group(1))
        heading = " ".join(heading.split())
        self.assertIn("Health Tips", heading)
        self.assertIn("Bangla", heading)
        self.assertIn("English", heading)
        self.assertNotEqual(heading.lower(), "stay healthy, every day")

    def test_description_covers_medicine_safety_and_health_topics(self):
        html = PAGE.read_text(encoding="utf-8")
        match = re.search(r'<meta name="description" content="([^"]+)"', html)
        self.assertIsNotNone(match)
        description = match.group(1)
        self.assertIn("Bangla and English", description)
        self.assertIn("medicine safety", description)
        self.assertIn("common illnesses", description)
        self.assertIn("when to seek medical care", description)

    def test_canonical_and_indexing_are_preserved(self):
        html = PAGE.read_text(encoding="utf-8")
        self.assertIn('<link rel="canonical" href="https://sayedulabrar.site/health-tips/">', html)
        self.assertRegex(html, r'<meta name="robots" content="index,\s*follow[^"]*">')

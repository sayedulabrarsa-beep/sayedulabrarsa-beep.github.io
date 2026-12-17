"""Regression tests ensuring Drug Distribution FAQs match FAQPage JSON-LD.

Run with: python3 -m unittest scripts.test_drug_distribution_faqs
"""
import json
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = {
    "English": ROOT / "blog/drug-distribution-how-medicines-reach-their-target/index.html",
    "Bangla": ROOT / "blog/drug-distribution-how-medicines-reach-their-target-bangla/index.html",
}


class FAQExtractor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_faq = False
        self.capture = None
        self.buffer = []
        self.pending_question = None
        self.visible_faqs = []
        self.in_jsonld = False
        self.json_buffer = []
        self.jsonld_blocks = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "h2":
            if attrs.get("id") == "faq":
                self.in_faq = True
            elif self.in_faq:
                self.in_faq = False
        if self.in_faq and tag in ("h3", "p"):
            self.capture = tag
            self.buffer = []
        if tag == "script" and attrs.get("type", "").lower() == "application/ld+json":
            self.in_jsonld = True
            self.json_buffer = []

    def handle_data(self, data):
        if self.capture:
            self.buffer.append(data)
        if self.in_jsonld:
            self.json_buffer.append(data)

    def handle_endtag(self, tag):
        if self.in_faq and tag == self.capture:
            value = " ".join("".join(self.buffer).split())
            if tag == "h3":
                self.pending_question = value
            elif tag == "p" and self.pending_question is not None:
                self.visible_faqs.append((self.pending_question, value))
                self.pending_question = None
            self.capture = None
            self.buffer = []
        if tag == "script" and self.in_jsonld:
            raw = "".join(self.json_buffer).strip()
            try:
                self.jsonld_blocks.append(json.loads(raw))
            except json.JSONDecodeError:
                self.jsonld_blocks.append({"__invalid_json__": True})
            self.in_jsonld = False
            self.json_buffer = []


class DrugDistributionFAQTests(unittest.TestCase):
    def test_visible_faqs_match_faqpage_jsonld_in_both_languages(self):
        for language, path in PAGES.items():
            with self.subTest(language=language):
                self.assertTrue(path.is_file(), f"Missing article: {path}")
                parser = FAQExtractor()
                parser.feed(path.read_text(encoding="utf-8"))

                self.assertTrue(parser.visible_faqs, "No visible FAQ question/answer pairs found")
                faq_pages = [
                    block for block in parser.jsonld_blocks
                    if isinstance(block, dict) and block.get("@type") == "FAQPage"
                ]
                self.assertEqual(len(faq_pages), 1, "Expected exactly one FAQPage JSON-LD block")
                self.assertNotIn({"__invalid_json__": True}, parser.jsonld_blocks)

                structured_faqs = []
                for item in faq_pages[0].get("mainEntity", []):
                    self.assertEqual(item.get("@type"), "Question")
                    answer = item.get("acceptedAnswer", {})
                    self.assertEqual(answer.get("@type"), "Answer")
                    structured_faqs.append((
                        " ".join(item.get("name", "").split()),
                        " ".join(answer.get("text", "").split()),
                    ))

                self.assertEqual(
                    parser.visible_faqs,
                    structured_faqs,
                    f"{language} visible FAQ differs from FAQPage JSON-LD",
                )
                self.assertEqual(len(structured_faqs), 5, "Expected five distribution-specific FAQs")


if __name__ == "__main__":
    unittest.main()

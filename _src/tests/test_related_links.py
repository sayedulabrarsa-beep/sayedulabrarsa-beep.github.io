import json, tempfile, unittest, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from related_links import load_relationships, validate_relationship_targets, select_related_articles

class RelatedLinkTests(unittest.TestCase):
    def test_only_approved_relationships_are_selected(self):
        data={"schema_version":"1.0","relationships":{"a":[{"slug":"b","status":"approved"},{"slug":"c","status":"needs_review"}]}}
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"r.json"; p.write_text(json.dumps(data),encoding="utf-8")
            self.assertEqual(load_relationships(p),{"a":["b"]})
    def test_self_link_is_rejected(self):
        data={"schema_version":"1.0","relationships":{"a":[{"slug":"a","status":"approved"}]}}
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"r.json"; p.write_text(json.dumps(data),encoding="utf-8")
            with self.assertRaises(ValueError): load_relationships(p)
    def test_unknown_target_is_rejected(self):
        with self.assertRaises(ValueError): validate_relationship_targets({"a":["missing"]},[{"slug":"a"}])
    def test_bangla_does_not_link_to_english_only_destination(self):
        articles=[{"slug":"source","url_en":"/blog/source/","url_bn":"/blog/source-bn/"},
                  {"slug":"en-only","url_en":"/blog/en-only/","url_bn":"/blog/en-only/"},
                  {"slug":"bn-target","url_en":"/blog/bn-target/","url_bn":"/blog/bn-target-bn/"}]
        got=select_related_articles(articles,articles[0],set(),{"source":["en-only","bn-target"]},"bn")
        self.assertEqual([x["slug"] for x in got],["bn-target"])
    def test_curated_source_is_not_padded_by_recency(self):
        articles=[{"slug":"source","url_en":"/blog/source/"},
                  {"slug":"curated","url_en":"/blog/curated/"},
                  {"slug":"newest","url_en":"/blog/newest/"}]
        got=select_related_articles(articles,articles[0],set(),{"source":["curated"]},"en")
        self.assertEqual([x["slug"] for x in got],["curated"])

    def test_repository_relationship_data_resolves(self):
        root = Path(__file__).resolve().parents[2]
        relationships = load_relationships(root / "_src/data/related_articles.json")
        articles = json.loads((root / "assets/articles.json").read_text(encoding="utf-8"))
        validate_relationship_targets(relationships, articles)

if __name__ == "__main__": unittest.main()

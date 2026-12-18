import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from council_tracker.core import analyze, chart_svg, demo_payload
from council_tracker.web import PAGE
ROOT = os.path.join(os.path.dirname(__file__), "..")
class Core(unittest.TestCase):
    def test_demo(self):
        r = analyze(demo_payload()); self.assertEqual(r["total_bills"], 6)
        self.assertEqual(r["by_stage"]["enacted"], 1); self.assertEqual(r["active_bills"], 4)
        self.assertEqual(r["approval_rate_pct"], 67)
        self.assertEqual([c["id"] for c in r["close_votes"]], ["PL 087/2026"])
        self.assertEqual([s["id"] for s in r["stale_bills"]], ["PL 112/2026"])
    def test_empty(self):
        r = analyze({"bills": []}); self.assertEqual(r["approval_rate_pct"], 0)
    def test_invalid_stage(self):
        with self.assertRaises(ValueError): analyze({"bills": [{"stage": "moon"}]})
    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(), chart_svg()); self.assertIn("#c084fc", chart_svg())
    def test_trilingual_page_and_readmes(self):
        for token in ('"en"', '"pt"', '"es"', 'data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "localStorage"):
            self.assertIn(token, PAGE)
        for key in ("title", "run", "disclaimer", "heroTitle"):
            self.assertGreaterEqual(PAGE.count('"'+key+'"'), 3, key)
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            self.assertTrue(os.path.exists(os.path.join(ROOT, f)), f)
        en = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
        self.assertIn("README.pt-BR.md", en); self.assertIn("README.es.md", en)
if __name__ == "__main__": unittest.main()

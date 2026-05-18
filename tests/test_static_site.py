from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "index.html"
STYLES = ROOT / "styles.css"
SCRIPT = ROOT / "script.js"
HERO_IMAGE = ROOT / "assets" / "hero-logistics.jpg"
FAVICON = ROOT / "favicon.svg"


class StaticSiteTests(unittest.TestCase):
    def test_required_files_exist(self) -> None:
        for path in (INDEX, STYLES, SCRIPT, HERO_IMAGE, FAVICON):
            self.assertTrue(path.exists(), f"Missing required file: {path.name}")

    def test_page_contains_required_navigation_and_sections(self) -> None:
        html = INDEX.read_text(encoding="utf-8")

        for anchor in ("#opportunity", "#model", "#moat", "#financials", "#download"):
            self.assertIn(anchor, html)

        for section_id in (
            'id="opportunity"',
            'id="foundation"',
            'id="model"',
            'id="moat"',
            'id="financials"',
            'id="strategic-upside"',
            'id="download"',
        ):
            self.assertIn(section_id, html)

    def test_page_preserves_core_bp_metrics(self) -> None:
        html = INDEX.read_text(encoding="utf-8")

        for metric in (
            "$27.6B",
            "&gt;500M",
            "44 vs. 180",
            "60–80%",
            "2–5%",
            "79%",
            "120%",
            "$24.8M",
            "$17.9M",
            "$102.6M",
            "$76.6M",
        ):
            self.assertIn(metric, html)

    def test_download_link_and_accessibility_hooks_exist(self) -> None:
        html = INDEX.read_text(encoding="utf-8")
        css = STYLES.read_text(encoding="utf-8")

        self.assertIn('href="LumenFront BP （Tether）.pdf"', html)
        self.assertIn('download="LumenFront-Investor-Brief.pdf"', html)
        self.assertIn('href="favicon.svg"', html)
        self.assertIn('alt="', html)
        self.assertIn("@media (prefers-reduced-motion: reduce)", css)
        self.assertIn(".flywheel {\n  position: relative;\n  overflow: hidden;", css)


if __name__ == "__main__":
    unittest.main()

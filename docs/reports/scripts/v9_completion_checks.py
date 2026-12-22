"""Regression checks for V9 footer, Paper 15 consistency and viewer access."""
from pathlib import Path
import re
ROOT = Path(__file__).resolve().parents[3]
expected_title = "The SymTech Engineering and Innovation Programme"
expected_description = "Introduces SEIP and explores how theoretical research could inform future engineering and technological innovation in space exploration."
html = [p for p in ROOT.rglob("*.html") if ".git" not in p.parts and p.name not in ("figure-viewer.html", "README.html") and "mobile-render-test" not in p.parts and "<body" in p.read_text(errors="ignore")]
assert html
for page in html:
    text = page.read_text(errors="ignore")
    assert "v9-footer.css" in text, f"footer stylesheet missing: {page}"
    assert "data-v9-year" in text, f"year missing: {page}"
assert "figure-viewer.html" not in Path(ROOT / "pages/figure-viewer.html").read_text()
listing = (ROOT / "pages/discussion-series.html").read_text()
article = (ROOT / "articles/symmetria/symmetria-paper-15.html").read_text()
for text in (listing, article):
    assert expected_title in text
    assert expected_description in text
assert "approved-\\d{8}" in (ROOT / "js/v2-figure-viewer.js").read_text()
assert "paper-figure-viewer" in (ROOT / "articles/symmetria/symmetria-paper-01.html").read_text()
print(f"PASS: {len(html)} standard pages use V9 footer; Paper 15 and viewer checks pass")

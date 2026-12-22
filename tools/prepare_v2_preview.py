#!/usr/bin/env python3
"""Build an isolated /preview/ tree from this checkout without touching root files."""
from pathlib import Path
import shutil
ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "preview"
if DEST.exists():
    shutil.rmtree(DEST)
DEST.mkdir()
for name in ("index.html", "favicon.ico", "BingSiteAuth.xml"):
    src = ROOT / name
    if src.exists(): shutil.copy2(src, DEST / name)
for name in ("pages", "articles", "css", "js", "images", "data"):
    src = ROOT / name
    if src.exists(): shutil.copytree(src, DEST / name)
for page in DEST.rglob("*.html"):
    text = page.read_text(errors="replace")
    text = text.replace('<meta name="robots" content="noindex,follow">', '<meta name="robots" content="noindex,nofollow,noarchive">')
    if "name=\"robots\"" not in text.lower():
        text = text.replace("<head>", '<head>\n<meta name="robots" content="noindex,nofollow,noarchive">', 1)
    page.write_text(text)
(DEST / ".nojekyll").write_text("")
(DEST / "robots.txt").write_text("User-agent: *\nDisallow: /\n")
print(f"Prepared {sum(1 for p in DEST.rglob('*') if p.is_file())} files in {DEST}")

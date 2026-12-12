"""Build the Telegram Mini App folder (tg/dist) from web/.

The web page is written for the claude.ai artifact, which adds its own <!doctype>/<head>.
Here we add them ourselves, plus Telegram's WebApp script. Without window.claude the page
already falls back to the word scribe and a hall of fame kept in this browser.

Deploy: push to main; .github/workflows/pages.yml builds this and publishes to GitHub Pages.
"""
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / "web"
DIST = ROOT / "tg" / "dist"

HEAD = """<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="description" content="Illyria: AD 30. Govern Roman Acruvium on the Adriatic.">
<script src="https://telegram.org/js/telegram-web-app.js"></script>
<script>
  (function () {
    var tg = window.Telegram && window.Telegram.WebApp;
    if (!tg || !tg.initData) return;            // opened in a normal browser
    try {
      tg.ready(); tg.expand();
      tg.setHeaderColor("#0f1430"); tg.setBackgroundColor("#0f1430");
      if (tg.disableVerticalSwipes) tg.disableVerticalSwipes();  // drag-and-drop battles
    } catch (e) {}
  })();
</script>
</head><body>
"""
TAIL = "\n</body></html>\n"


def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    (DIST / "img").mkdir(parents=True)
    page = (WEB / "index.html").read_text(encoding="utf-8")
    (DIST / "index.html").write_text(HEAD + page + TAIL, encoding="utf-8")
    for name in ("engine.js", "data.js"):
        shutil.copy2(WEB / name, DIST / name)
    for f in (WEB / "img").glob("*.webp"):
        shutil.copy2(f, DIST / "img" / f.name)
    print("built", DIST, sum(1 for _ in DIST.rglob("*") if _.is_file()), "files")


if __name__ == "__main__":
    main()

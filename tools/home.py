"""Write index.html, the home page of the live site: one card for each pattern.

    python3 tools/home.py          # write it
    python3 tools/home.py --check  # say if it is out of date, and exit 1 if so

The site is this repo served as it stands. The home page links to each pattern's own page,
patterns/<name>/page/index.html. Every pattern's name and one-line definition come from its own page data.
"""
import html
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import readme  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
TITLE = "Design patterns in Java, Python and JavaScript"
LEAD = "The Gang of Four patterns in Java, Python and JavaScript, set in a metro. Pick one and step through it."
SHARE_PICTURE = "patterns/observer/steps/4.png"

STYLE = """
:root{
  color-scheme:dark;
  --bg:#0a0f11; --panel:#0c1315; --rule:#26312f; --idle:#5d6866; --quiet:#84908d; --note:#a3aeab; --text:#c6d0cd; --white:#eff5f2;
  --sans:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
  --mono:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;background:var(--bg)}
body{margin:0;background:var(--bg);color:var(--text);font:16px/1.5 var(--sans)}
h1,h2,h3,p,ul{margin:0;padding:0}
h1,h3{color:var(--white)}
a{color:inherit;-webkit-tap-highlight-color:transparent}
:focus-visible{outline:2px solid var(--white);outline-offset:3px}
.wrap{max-width:1200px;margin:0 auto;padding:0 16px 28px}
header{padding:22px 0 4px}
h1{font-size:27px;line-height:32px;font-weight:650;letter-spacing:-.01em}
header p{font-size:17px;line-height:25px;max-width:56ch;padding-top:6px}
h2{font:400 12px/1 var(--mono);letter-spacing:.6px;text-transform:uppercase;color:var(--quiet);padding:26px 0 10px;border-bottom:1px solid var(--rule)}
ul{list-style:none}

/* Phone: one row for each pattern, the picture small beside its name */
.card{display:grid;grid-template-columns:128px minmax(0,1fr);gap:14px;align-items:center;padding:12px 0;border-bottom:1px solid var(--rule);text-decoration:none}
.card img{display:block;width:100%;height:auto;border:1px solid var(--rule);border-radius:2px}
.card h3{font-size:19px;line-height:26px;font-weight:650}
.card p{font-size:16px;line-height:22px}
footer{padding-top:22px;color:var(--note);max-width:66ch}
footer a{color:var(--white);text-decoration-thickness:1px;text-underline-offset:4px;text-decoration-color:var(--quiet)}

/* Wider: a card for each pattern, the picture on top */
@media (min-width:700px){
  .wrap{padding:0 32px 48px}
  header{padding:36px 0 8px} h1{font-size:34px;line-height:42px} header p{font-size:18px;line-height:26px}
  ul{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;padding-top:20px}
  .card{display:block;height:100%;padding:0;border:1px solid var(--rule);border-radius:3px;background:var(--panel)}
  .card img{border:0;border-bottom:1px solid var(--rule);border-radius:2px 2px 0 0}
  .card div{padding:12px 16px 16px}
  .card:hover{border-color:var(--idle)}
  .card:hover h3{text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:4px}
  footer{padding-top:32px}
}
@media (min-width:1040px){ul{grid-template-columns:repeat(3,minmax(0,1fr))}}
"""


def card(entry, page, eager):
    name = entry["name"]
    load = "" if eager else ' loading="lazy"'
    return (
        f'      <li><a class="card" href="patterns/{name}/page/index.html">'
        f'<img src="patterns/{name}/steps/{entry["key"]}.png" width="780" height="648" alt=""{load}>'
        f'<div><h3>{html.escape(page["title"])}</h3><p>{html.escape(page["definition"], quote=False)}</p></div></a></li>'
    )


def home(root=ROOT):
    data = readme.index(root)
    site = data["site"]
    out = [
        "<!doctype html>",
        '<html lang="en-GB">',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">',
        '<meta name="color-scheme" content="dark">',
        '<meta name="theme-color" content="#0a0f11">',
        f"<title>{TITLE}</title>",
        f'<meta name="description" content="{html.escape(LEAD)}">',
        f'<link rel="canonical" href="{site}">',
        '<meta property="og:type" content="website">',
        f'<meta property="og:url" content="{site}">',
        f'<meta property="og:title" content="{TITLE}">',
        f'<meta property="og:description" content="{html.escape(LEAD)}">',
        f'<meta property="og:image" content="{site}{SHARE_PICTURE}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f"<style>{STYLE}</style>",
        "</head>",
        "<body>",
        '<div class="wrap">',
        f"  <header><h1>Design patterns</h1><p>{LEAD}</p></header>",
        "  <main>",
    ]
    first = True
    for category in data["categories"]:
        out += ["    <section>", f"    <h2>{category}</h2>", "    <ul>"]
        for entry in (e for e in data["patterns"] if e["category"] == category):
            _, page = readme.page_data(root / "patterns" / entry["name"])
            out.append(card(entry, page, eager=first))
        out += ["    </ul>", "    </section>"]
        first = False
    out += [
        "  </main>",
        "  <footer><p>Each pattern is one program in Java, Python and JavaScript, and all three print the same lines. "
        f'<a href="{data["repo"]}">The code is on GitHub</a>.</p></footer>',
        "</div>",
        "</body>",
        "</html>",
        "",
    ]
    return "\n".join(out)


def stale(root=ROOT):
    """The home page's path if it is missing or out of date, in a list."""
    path = root / "index.html"
    return [] if path.exists() and path.read_text() == home(root) else [path]


def main():
    path = ROOT / "index.html"
    if "--check" in sys.argv:
        old = stale()
        if old:
            print("out of date: index.html. Run python3 tools/home.py")
        sys.exit(1 if old else 0)
    if stale():
        path.write_text(home())
        print("wrote index.html")


if __name__ == "__main__":
    main()

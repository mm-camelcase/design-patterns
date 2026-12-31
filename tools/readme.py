"""Write each pattern's README.md, and the two generated lists in the root README.md.

    python3 tools/readme.py          # write them
    python3 tools/readme.py --check  # say which are out of date, and exit 1 if any are

Every word comes from the pattern's own page data (patterns/<name>/page/data.js), its code,
its expected.txt and its line in patterns.json. Nothing is typed here.
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGS = [("java", "Java", "java", "java"), ("python", "Python", "python", "python3"), ("node", "JavaScript", "javascript", "node")]


def index(root=ROOT):
    return json.loads((root / "patterns.json").read_text())


def page_data(folder):
    """The RUN and PAGE values a pattern's page is drawn from."""
    values = {}
    for line in (folder / "page" / "data.js").read_text().splitlines():
        found = re.match(r"window\.(RUN|PAGE) = (.*);\s*$", line)
        if found:
            values[found.group(1)] = json.loads(found.group(2))
    return values["RUN"], values["PAGE"]


def sentence(heading):
    """A step's heading, ready to stand in front of its text."""
    return heading if heading[-1] in ".?!:" else heading + "."


def picture(step, alt, width=390, prefix=""):
    return f'<p align="center"><img src="{prefix}steps/{step}.png" width="{width}" alt="{html.escape(alt.strip())}"></p>'


def pattern_readme(entry, root=ROOT):
    folder = root / "patterns" / entry["name"]
    run, page = page_data(folder)
    alts = json.loads((folder / "steps" / "alt.json").read_text())
    beats, key = page["beats"], entry["key"]
    out = [
        f"# {page['title']}",
        "",
        f"**{page['definition']}**",
        "",
        f"[Design patterns](../../README.md) · {entry['category']} pattern",
        "",
        "## The problem",
        "",
        picture(1, alts[0]),
        "",
        beats[0]["text"],
        "",
        "## The pattern at work",
        "",
        picture(key, alts[key - 1]),
        "",
        f"**{sentence(beats[key - 1]['heading'])}** {beats[key - 1]['text']}",
        "",
        "<details>",
        "<summary>All six steps</summary>",
        "",
    ]
    for n, beat in enumerate(beats, start=1):
        out += [f"**{n}. {sentence(beat['heading'])}** {beat['text']}", "", picture(n, alts[n - 1]), ""]
    out += ["</details>", "", "## How the languages differ", "", page["languages"]["lead"], ""]
    texts = {item["lang"]: item["text"] for item in page["languages"]["items"]}
    out += [f"- **{label}.** {texts[lang]}" for lang, label, _, _ in LANGS]
    out += [""]
    for lang, label, fence, _ in LANGS:
        file = run["langs"][lang]["file"]
        code = (folder / "code" / file).read_text().rstrip("\n")
        out += [
            "<details>",
            f"<summary>{label}: <code>code/{file}</code></summary>",
            "",
            f"```{fence}",
            code,
            "```",
            "",
            "</details>",
            "",
        ]
    out += ["## Use it when", ""] + [f"- {line}" for line in page["useWhen"]] + [""]
    out += ["## Skip it when", ""] + [f"- {line}" for line in page["skipWhen"]] + [""]
    out += ["## Run it", "", "From this folder. The three programs print the same lines.", ""]
    for lang, _, _, command in LANGS:
        out += ["```bash", f"{command} code/{run['langs'][lang]['file']}", "```", ""]
    out += ["```text", (folder / "expected.txt").read_text().rstrip("\n"), "```", ""]
    out += [
        "The page you step through is [`page/index.html`](page/index.html). Open it in a browser and press Next.",
        "",
        f"{page['proof']} {page['recorded']}",
        "",
    ]
    return "\n".join(out)


def md_to_html(text):
    """The little Markdown the index lines use, as HTML for a table cell."""
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", html.escape(text, quote=False))


def patterns_block(data, root=ROOT):
    """One table for all the patterns, so every row is the same width. A heading row starts each category."""
    out = ["<table>"]
    for category in data["categories"]:
        out += ["<tr>", f'<th colspan="2" align="left">{category}</th>', "</tr>"]
        for entry in (e for e in data["patterns"] if e["category"] == category):
            folder = root / "patterns" / entry["name"]
            _, page = page_data(folder)
            alt = json.loads((folder / "steps" / "alt.json").read_text())[entry["key"] - 1]
            link = f"patterns/{entry['name']}/"
            out += [
                "<tr>",
                f'<td width="190"><a href="{link}"><img src="{link}steps/{entry["key"]}.png" width="170" alt="{html.escape(alt.strip())}"></a></td>',
                f'<td><a href="{link}"><strong>{html.escape(page["title"])}</strong></a><br>{html.escape(page["definition"], quote=False)}<br>'
                f'<sub>In the metro: {md_to_html(entry["scene"])}</sub></td>',
                "</tr>",
            ]
    out += ["</table>"]
    return "\n".join(out)


def compare_block(data):
    out = ["| Pattern | Java | Python | JavaScript |", "| --- | --- | --- | --- |"]
    for category in data["categories"]:
        for entry in (e for e in data["patterns"] if e["category"] == category):
            out.append(f"| [{entry['title']}](patterns/{entry['name']}/) | {entry['java']} | {entry['python']} | {entry['node']} |")
    return "\n".join(out)


def fill(text, name, block):
    start, end = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    if text.count(start) != 1 or text.count(end) != 1:
        raise ValueError(f"README.md needs one '{start}' and one '{end}'")
    head, rest = text.split(start)
    return head + start + "\n" + block + "\n" + end + rest.split(end)[1]


def wanted(root=ROOT):
    """Every generated file, as {path: text}."""
    data = index(root)
    files = {root / "patterns" / e["name"] / "README.md": pattern_readme(e, root) for e in data["patterns"]}
    top = (root / "README.md").read_text()
    files[root / "README.md"] = fill(fill(top, "patterns", patterns_block(data, root)), "compare", compare_block(data))
    return files


def stale(root=ROOT):
    return [path for path, text in wanted(root).items() if not path.exists() or path.read_text() != text]


def main():
    if "--check" in sys.argv:
        old = stale()
        for path in old:
            print(f"out of date: {path.relative_to(ROOT)}. Run python3 tools/readme.py")
        sys.exit(1 if old else 0)
    for path, text in wanted().items():
        if not path.exists() or path.read_text() != text:
            path.write_text(text)
            print(f"wrote {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

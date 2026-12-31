"""Check the whole library. Exit 1 and say what is wrong if anything is.

    python3 tools/check.py            # everything, with java, python3 and node from the path
    python3 tools/check.py --docker   # run Python and Node.js in their official images
    python3 tools/check.py --no-run   # everything except running the programs

JAVA, PYTHON and NODE name another command for a language, for example JAVA=~/.jdks/jdk-27/bin/java.
"""
import json
import os
import re
import shlex
import struct
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import readme  # noqa: E402
import home  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
LANGS = ("java", "python", "node")
IMAGES = {"python": ("python:3.15-slim", "python"), "node": ("node:26", "node")}
MAX_PROGRAM_LINES = 80
MAX_HEADING, MAX_TEXT = 34, 200


MAP = "docs/readme/metro-map"
HOME_LINK = re.compile(r'href="\.\./\.\./\.\./index\.html#(\w+)"')


def shell(page):
    """The part every page shares: everything above its first script tag, without its title and its own code link."""
    top = page.split("<script", 1)[0]
    top = re.sub(r"/tree/main/patterns/[\w-]+\"", '/tree/main/patterns/NAME"', top)
    top = HOME_LINK.sub('href="../../../index.html#KIND"', top)
    return re.sub(r"<title>.*?</title>", "", top)


def check_files(root, entry, first_shell):
    """Problems in one pattern's files, found without running anything."""
    name, problems = entry["name"], []
    folder = root / "patterns" / name
    try:
        run, page = readme.page_data(folder)
    except (OSError, KeyError, ValueError) as error:
        return [f"{name}: page/data.js cannot be read ({error})"]
    for lang in LANGS:
        file = folder / "code" / run["langs"][lang]["file"]
        if not file.exists():
            problems.append(f"{name}: {file.relative_to(root)} is missing")
            continue
        text = file.read_text()
        if text != run["langs"][lang]["code"]:
            problems.append(f"{name}: {file.name} is not the code the page shows. Bring page/data.js up to date.")
        if len(text.splitlines()) > MAX_PROGRAM_LINES:
            problems.append(f"{name}: {file.name} is over {MAX_PROGRAM_LINES} lines")
    expected = folder / "expected.txt"
    if not expected.exists() or expected.read_text().splitlines() != run["output"]:
        problems.append(f"{name}: expected.txt is not the output the page shows")
    if len(page["beats"]) != 6:
        problems.append(f"{name}: a page has six steps, this one has {len(page['beats'])}")
    for beat in page["beats"]:
        if len(beat["heading"]) > MAX_HEADING or len(beat["text"]) > MAX_TEXT:
            problems.append(f"{name}: step '{beat['heading']}' is too long for a phone")
    if page["title"] != entry["title"]:
        problems.append(f"{name}: patterns.json calls it '{entry['title']}', its page '{page['title']}'")
    if not 1 <= entry["key"] <= 6:
        problems.append(f"{name}: 'key' must be a step from 1 to 6")
    alt = folder / "steps" / "alt.json"
    alts = json.loads(alt.read_text()) if alt.exists() else []
    if len(alts) != 6 or not all(a.strip() for a in alts):
        problems.append(f"{name}: steps/alt.json needs six descriptions. Run python3 tools/stills.py {name}")
    for step in range(1, 7):
        if not (folder / "steps" / f"{step}.png").exists():
            problems.append(f"{name}: steps/{step}.png is missing. Run python3 tools/stills.py {name}")
    html = folder / "page" / "index.html"
    if not html.exists():
        problems.append(f"{name}: page/index.html is missing")
    else:
        text = html.read_text()
        if shell(text) != first_shell:
            problems.append(f"{name}: the page's styles or markup differ from the other pages")
        if HOME_LINK.findall(text) != [entry["category"].lower()]:
            problems.append(f"{name}: the page needs one link back to its own kind on the home page")
        if "../" in HOME_LINK.sub("", text):
            problems.append(f"{name}: the page reads a file outside its own folder")
        if f'/tree/main/patterns/{name}"' not in text:
            problems.append(f"{name}: the page's code link does not point to its own folder")
    return problems


def command(lang, folder, file, in_images):
    named = os.environ.get(lang.upper())
    if named:
        return [*shlex.split(os.path.expanduser(named)), str(folder / file)]
    if in_images and lang in IMAGES:
        image, binary = IMAGES[lang]
        return ["docker", "run", "--rm", "--pull", "never", "--network", "none", "-v", f"{folder}:/c:ro", image, binary, f"/c/{file}"]
    return [{"java": "java", "python": "python3", "node": "node"}[lang], str(folder / file)]


def check_runs(root, entry, in_images):
    """Problems found by running the three programs and reading what they print."""
    name, problems = entry["name"], []
    folder = root / "patterns" / name
    run, _ = readme.page_data(folder)
    expected = (folder / "expected.txt").read_text()
    for lang in LANGS:
        args = command(lang, folder / "code", run["langs"][lang]["file"], in_images)
        try:
            done = subprocess.run(args, capture_output=True, text=True, timeout=120)
        except (OSError, subprocess.TimeoutExpired) as error:
            problems.append(f"{name}: {lang} did not run ({error})")
            continue
        if done.returncode != 0:
            last = (done.stderr.strip().splitlines() or ["no message"])[-1]
            problems.append(f"{name}: {lang} stopped with an error: {last}")
        elif done.stdout != expected:
            problems.append(f"{name}: {lang} did not print the lines in expected.txt")
    return problems


def png_size(path):
    head = path.read_bytes()[:24]
    return struct.unpack(">II", head[16:24]) if head[:8] == b"\x89PNG\r\n\x1a\n" else None


def check_map(root, patterns):
    """The overview map at the top of the README: a plain picture, at twice its drawn size, naming every pattern once."""
    drawn, picture = root / f"{MAP}.svg", root / f"{MAP}.png"
    if not drawn.exists() or not picture.exists():
        return [f"{MAP}.svg and {MAP}.png: the README's map needs both"]
    problems = []
    svg = drawn.read_text()
    for entry in patterns:
        if svg.count(f">{entry['title'].upper()}<") != 1:
            problems.append(f"{entry['name']}: the map in {MAP}.svg must name it once")
    if re.search(r"<script|<image|<a[\s>]|href=|<foreignObject|<animate", svg):
        problems.append(f"{MAP}.svg: the map is a plain picture, with no script, link, motion or outside file")
    box = re.search(r'viewBox="0 0 (\d+) (\d+)"', svg)
    if not box or png_size(picture) != tuple(2 * int(n) for n in box.groups()):
        problems.append(f"{MAP}.png: not the map at twice its drawn size. Run python3 tools/stills.py --map")
    if f"{MAP}.png" not in (root / "README.md").read_text():
        problems.append(f"README.md: does not show the map, {MAP}.png")
    return problems


def check(root=ROOT, run_programs=True, in_images=False):
    data = readme.index(root)
    problems = []
    listed = [e["name"] for e in data["patterns"]]
    on_disk = sorted(p.name for p in (root / "patterns").iterdir() if p.is_dir())
    for name in sorted(set(on_disk) - set(listed)):
        problems.append(f"{name}: has a folder but no line in patterns.json")
    for name in sorted(set(listed) - set(on_disk)):
        problems.append(f"{name}: is in patterns.json but has no folder")
    present = [e for e in data["patterns"] if e["name"] in on_disk]
    first = present and (root / "patterns" / present[0]["name"] / "page" / "index.html")
    first_shell = shell(first.read_text()) if first and first.exists() else ""
    for entry in present:
        found = check_files(root, entry, first_shell)
        problems += found
        if run_programs and not found:
            problems += check_runs(root, entry, in_images)
    if not (root / ".nojekyll").exists():
        problems.append(".nojekyll is missing: the live site needs it to serve the files as they are")
    problems += check_map(root, present)
    if not problems:
        problems += [f"{path.relative_to(root)}: out of date. Run python3 tools/readme.py" for path in readme.stale(root)]
        problems += [f"{path.relative_to(root)}: out of date. Run python3 tools/home.py" for path in home.stale(root)]
    return problems, len(present)


def main():
    run_programs = "--no-run" not in sys.argv
    problems, count = check(run_programs=run_programs, in_images="--docker" in sys.argv)
    for line in problems:
        print("PROBLEM", line)
    if problems:
        sys.exit(1)
    ran = f"{count * 3} programs ran and printed what their pages say" if run_programs else "programs not run"
    print(f"OK: {count} patterns, {ran}, every README and the home page match the pages, the map names every pattern")


if __name__ == "__main__":
    main()

"""Take the six still pictures of a pattern's page, and the words that describe each one.

    python3 tools/stills.py strategy observer     # these patterns
    python3 tools/stills.py                       # every pattern in patterns.json
    python3 tools/stills.py --map                 # the overview map at the top of the README

Writes patterns/<name>/steps/1.png to 6.png and steps/alt.json. With --map it writes
docs/readme/metro-map.png from the drawing beside it, metro-map.svg.

It needs a Chromium or Chrome that can run headless. Name it in CHROME if it is not on the path.
The page loads GSAP from the address its script tags give, so this needs a network connection.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WIDTH, HEIGHT = 390, 844  # the phone the pages are drawn for
SCALE = 2
MAP = ROOT / "docs" / "readme" / "metro-map.svg"
MEASURE = """<script>addEventListener('load', () => setTimeout(() => {
  const r = document.getElementById('scene').getBoundingClientRect();
  document.title = 'RECT ' + [r.x, r.y, r.width, r.height].join(' ');
}, 300));</script>"""


def chrome():
    named = os.environ.get("CHROME")
    for name in [named, "chromium", "chromium-browser", "google-chrome", "chrome-headless-shell"]:
        found = name and shutil.which(os.path.expanduser(name))
        if found:
            return found
    sys.exit("No headless browser found. Set CHROME to a Chromium or Chrome binary.")


def run(binary, width, height, target, *extra):
    args = [binary, "--headless", "--no-sandbox", "--hide-scrollbars",
            f"--window-size={width},{height}", f"--force-device-scale-factor={SCALE}",
            "--virtual-time-budget=6000", *extra, target]
    return subprocess.run(args, capture_output=True, text=True, timeout=120).stdout


def clip_page(rect, source):
    """A page that shows only the picture: the real page in a frame, moved so the picture fills the window."""
    x, y, _, _ = rect
    return (
        "<!doctype html><meta charset=utf-8><style>html,body{margin:0;overflow:hidden;background:#0b0f12}"
        f"iframe{{position:absolute;left:{-x}px;top:{-y}px;width:{WIDTH}px;height:{HEIGHT}px;border:0}}</style>"
        f'<iframe src="{source}"></iframe>'
    )


def take(name, binary):
    page = ROOT / "patterns" / name / "page"
    steps = ROOT / "patterns" / name / "steps"
    steps.mkdir(exist_ok=True)
    alts = []
    with tempfile.TemporaryDirectory() as scratch:
        scratch = Path(scratch)
        # A copy of the page that reports where its picture sits. It lives beside data.js so the page still finds it.
        probe = page / ".probe.html"
        probe.write_text((page / "index.html").read_text() + MEASURE)
        try:
            for step in range(1, 7):
                link = f"#beat={step - 1}&still=1"
                dom = run(binary, WIDTH, HEIGHT, f"file://{probe}{link}", "--dump-dom")
                rect = re.search(r"<title>RECT ([\d. ]+)</title>", dom)
                label = re.search(r'<svg id="scene"[^>]*aria-label="([^"]*)"', dom)
                if not rect or not label:
                    sys.exit(f"{name}: step {step} did not draw. Is the network up, and is page/data.js there?")
                x, y, w, h = (float(n) for n in rect.group(1).split())
                alts.append(label.group(1).replace("&amp;", "&").replace("&quot;", '"').replace("&lt;", "<"))
                clip = scratch / "clip.html"
                clip.write_text(clip_page((x, y, w, h), f"file://{page / 'index.html'}{link}"))
                out = steps / f"{step}.png"
                run(binary, round(w), round(h), f"file://{clip}", f"--screenshot={out}")
                if not out.exists() or out.stat().st_size < 2000:
                    sys.exit(f"{name}: no picture was written for step {step}")
        finally:
            probe.unlink(missing_ok=True)
    (steps / "alt.json").write_text(json.dumps(alts, indent=2, ensure_ascii=False) + "\n")
    print(f"{name}: 6 stills, {sum((steps / f'{n}.png').stat().st_size for n in range(1, 7)) // 1024} KB")


def take_map(binary):
    """The README shows the map as a picture, so its letters look the same on every machine."""
    size = re.search(r'viewBox="0 0 (\d+) (\d+)"', MAP.read_text())
    if not size:
        sys.exit(f"{MAP.name}: no viewBox to take the size from")
    out = MAP.with_suffix(".png")
    # A clear background, so the rounded corners show the page behind them and not a white square.
    run(binary, *size.groups(), f"file://{MAP}", f"--screenshot={out}", "--default-background-color=00000000")
    if not out.exists() or out.stat().st_size < 2000:
        sys.exit(f"{out.name}: no picture was written")
    print(f"{out.relative_to(ROOT)}: {out.stat().st_size // 1024} KB")


def main():
    binary = chrome()
    if sys.argv[1:] == ["--map"]:
        return take_map(binary)
    names = sys.argv[1:] or [p["name"] for p in json.loads((ROOT / "patterns.json").read_text())["patterns"]]
    for name in names:
        take(name, binary)


if __name__ == "__main__":
    main()

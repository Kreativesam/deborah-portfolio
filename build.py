#!/usr/bin/env python3
"""Build index.html from src/index.template.html.

Inlines the WebP artwork and WOFF2 fonts as data URIs so the published page
stays a single self-contained file (works from file://, GitHub Pages, Vercel).

Usage:  python3 build.py
"""
import base64, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent
SRC = ROOT / "src"
ASSETS = SRC / "assets"
TEMPLATE = SRC / "index.template.html"
OUT = ROOT / "index.html"

MIME = {
    "svg": "image/svg+xml",
    "png": "image/png",
    "jpg": "image/jpeg",
    "jpeg": "image/jpeg",
    "webp": "image/webp",
    "woff2": "font/woff2",
}


def data_uri(path: pathlib.Path) -> str:
    mime = MIME[path.suffix.lstrip(".")]
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def main() -> int:
    html = TEMPLATE.read_text(encoding="utf-8")
    missing = []

    def img(m: re.Match) -> str:
        name = m.group(1)
        for sub, ext in (("img", "webp"), ("", "svg"), ("", "png")):
            cand = ASSETS / sub / f"{name}.{ext}" if sub else ASSETS / f"{name}.{ext}"
            if cand.exists():
                return data_uri(cand)
        # favicons live at assets root under their own names
        raise KeyError(f"missing image asset: {name}")

    def font(m: re.Match) -> str:
        weight = m.group(1)
        cand = ASSETS / "fonts" / f"font-{weight}.woff2"
        if not cand.exists():
            raise KeyError(f"missing font asset: {cand.name}")
        return data_uri(cand)

    try:
        html = re.sub(r"\{\{IMG:([a-z0-9-]+)\}\}", img, html)
        html = re.sub(r"\{\{FONT:(\d+)\}\}", font, html)
    except KeyError as e:
        print("build failed:", e, file=sys.stderr)
        return 1

    leftovers = re.findall(r"\{\{[A-Z]+:[^}]+\}\}", html)
    if leftovers:
        print("unresolved tokens:", leftovers, file=sys.stderr)
        return 1

    OUT.write_text(html, encoding="utf-8")
    size = OUT.stat().st_size
    print(f"built {OUT.name}: {size:,} bytes ({size/1024/1024:.2f} MB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

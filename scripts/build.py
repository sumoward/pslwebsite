"""Build a static publication from the historical site snapshot."""

import argparse
from pathlib import Path
import re
from shutil import copyfile


ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / "public_html"
SITE = ROOT / "site"
EXCLUDED_PAGES = {"menu2.htm", "test.htm", "test2.htm"}
PAGE_OVERRIDES = {
    "index.htm": "index.html",
    "downloads.htm": "downloads.htm",
    "downloadzone.htm": "downloads.htm",
}
IMAGE_SUFFIXES = {".gif", ".jpg", ".png", ".pdf"}
ANALYTICS = re.compile(
    rb'<script type="text/javascript">\s*(?:try\s*\{\s*)?'
    rb'var (?:gaJsHost|pageTracker) = .*?</script>',
    re.DOTALL,
)
TOP_FIVE_LINK = re.compile(
    rb'href="(?:tm|complexstockhandlingrules\.htm)"'
    rb'(?= onMouseOver="MM_swapImage\(\'Image2\',\'\',\'images/images/side-menu-challenges1_02\.gif)'
)
LINK_FIXES = {
    b'href="solutions_warehouse.htm"': b'href="warehousemanagement.htm"',
    b'"Interfacing&nbsp;Tools","location=\'databases.htm\'"':
        b'"Interfacing&nbsp;Tools","location=\'interfacingtools.htm\'"',
    b"location='wmschallenges.htm'": b"location='yourchallenges.htm'",
    b"http://principalsystemsltd.zendesk.com/": b"https://principalsystemsltd.zendesk.com/",
    b"http://principalsystems.wordpress.com/": b"https://principalsystems.wordpress.com/",
}


def build(output):
    output.mkdir()
    for source in SNAPSHOT.iterdir():
        if not source.is_file() or source.name in EXCLUDED_PAGES | PAGE_OVERRIDES.keys():
            continue
        target = output / source.name
        if source.suffix.lower() == ".htm":
            page = ANALYTICS.sub(b"", source.read_bytes())
            page = TOP_FIVE_LINK.sub(b'href="yourchallenges.htm#top-five"', page)
            for old, new in LINK_FIXES.items():
                page = page.replace(old, new)
            target.write_bytes(page)
        elif source.suffix.lower() in {".css", ".pdf"} or source.name in {"arrows.gif", "mm_menu.js"}:
            copyfile(source, target)

    for source in (SNAPSHOT / "images").rglob("*"):
        if source.is_file() and source.suffix.lower() in IMAGE_SUFFIXES:
            target = output / source.relative_to(SNAPSHOT)
            target.parent.mkdir(parents=True, exist_ok=True)
            copyfile(source, target)

    for name in ("index.html", "site.css"):
        copyfile(SITE / name, output / name)
    for name, source in PAGE_OVERRIDES.items():
        copyfile(SITE / source, output / name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "dist",
                        help="new output directory (default: dist/)")
    args = parser.parse_args()
    try:
        build(args.output)
    except FileExistsError:
        parser.error(f"{args.output} already exists; choose a new output directory")

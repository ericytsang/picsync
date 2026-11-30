#!/usr/bin/env python3
"""Check that the download page lists the Pic Sync release files and links."""

from html.parser import HTMLParser
from pathlib import Path
import sys

PAGE = Path(__file__).resolve().parent / "docs" / "index.html"
README = Path(__file__).resolve().parent / "README.md"
PAGE_URL = "https://ericytsang.github.io/picsync/"
RELEASES = "https://github.com/ericytsang/picsync/releases/latest"

EXPECTED = (
    ("PicSync-<version>.msi", ".msi", "PicSync-"),
    ("PicSync-<version>.dmg", ".dmg", "PicSync-"),
    ("PicSync-windows-x64-<version>.jar", ".jar", "windows-x64"),
    ("PicSync-macos-x64-<version>.jar", ".jar", "macos-x64"),
)

SAMPLE_ASSETS = (
    "PicSync-0.1.0.msi",
    "PicSync-0.1.0.dmg",
    "PicSync-windows-x64-0.1.0.jar",
    "PicSync-macos-x64-0.1.0.jar",
    "PicSync-0.1.0.exe",
)

SAMPLE_MATCH = {
    "PicSync-<version>.msi": "PicSync-0.1.0.msi",
    "PicSync-<version>.dmg": "PicSync-0.1.0.dmg",
    "PicSync-windows-x64-<version>.jar": "PicSync-windows-x64-0.1.0.jar",
    "PicSync-macos-x64-<version>.jar": "PicSync-macos-x64-0.1.0.jar",
}


class DownloadLinks(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []
        self._pending = None
        self._chunks = []

    def handle_starttag(self, tag, attrs):
        if tag != "a":
            return
        attributes = dict(attrs)
        href = attributes.get("href")
        if href is None:
            return
        self._pending = attributes
        self._pending["href"] = href
        self._chunks = []

    def handle_endtag(self, tag):
        if tag != "a" or self._pending is None:
            return
        text = " ".join("".join(self._chunks).split())
        self.links.append((text, self._pending))
        self._pending = None

    def handle_data(self, data):
        if self._pending is not None:
            self._chunks.append(data)


def asset_matches(name, suffix, contains):
    return name.endswith(suffix) and contains in name


def fail(message):
    print(message)
    sys.exit(1)


def main():
    html = PAGE.read_text(encoding="utf-8")
    readme = README.read_text(encoding="utf-8")
    print(f"page path measured {PAGE}")
    parser = DownloadLinks()
    parser.feed(html)
    by_name = {}
    for text, attributes in parser.links:
        href = attributes["href"]
        print(f"link measured name={text!r} href={href!r}")
        by_name[text] = attributes

    missing = [name for name, _suffix, _contains in EXPECTED if name not in by_name]
    print(f"missing artifact names measured {missing!r}")
    if missing:
        fail(f"page missing artifact names measured {missing!r}")

    for name, suffix, contains in EXPECTED:
        attributes = by_name[name]
        href = attributes["href"]
        measured_suffix = attributes.get("data-asset-suffix")
        measured_contains = attributes.get("data-asset-contains")
        print(
            f"artifact {name!r} measured href={href!r} "
            f"suffix={measured_suffix!r} contains={measured_contains!r}"
        )
        if href != RELEASES:
            fail(f"download link for {name} measured {href!r}")
        if measured_suffix != suffix:
            fail(f"suffix for {name} measured {measured_suffix!r}")
        if measured_contains != contains:
            fail(f"contains for {name} measured {measured_contains!r}")
        if name not in readme:
            fail(f"readme missing artifact name measured {name!r}")

    for phrase in ("SmartScreen", "Gatekeeper", "unsigned", PAGE_URL):
        present = phrase in html
        print(f"phrase {phrase!r} measured present={present}")
        if not present:
            fail(f"phrase {phrase!r} measured present=False")

    if PAGE_URL not in readme:
        fail(f"readme page url measured present=False")

    matched_assets = []
    for name, suffix, contains in EXPECTED:
        hits = [asset for asset in SAMPLE_ASSETS if asset_matches(asset, suffix, contains)]
        print(f"sample match for {name!r} measured {hits!r}")
        if hits != [SAMPLE_MATCH[name]]:
            fail(f"sample match for {name} measured {hits!r}")
        matched_assets.append(hits[0])

    unmatched = [asset for asset in SAMPLE_ASSETS if asset not in matched_assets]
    print(f"sample assets with no row measured {unmatched!r}")
    if unmatched != ["PicSync-0.1.0.exe"]:
        fail(f"sample assets with no row measured {unmatched!r}")

    print("page check passed")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Regenerate eggs/out/*.json from upstream Pterodactyl eggs.

For each egg in sources.json: download it, then rewrite its docker_images so
every Java version this repo builds (java/<N>/Dockerfile) points at our image,
listed newest-first so it is the panel's default. Upstream Java versions we
don't build are kept after ours, still pointing at the upstream image.
"""
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EGGS = ROOT / "eggs"
OUT = EGGS / "out"
IMAGE = "ghcr.io/tscmc/ptero-yolks:java_{}"
RAW_BASE = "https://raw.githubusercontent.com/TSCMC/ptero-yolks/main/eggs/out/{}.json"
UPSTREAM_JAVA = re.compile(r":java_(\d+)$")


def built_versions():
    return sorted(
        (int(p.parent.name) for p in ROOT.glob("java/*/Dockerfile") if p.parent.name.isdigit()),
        reverse=True,
    )


def rewrite_images(upstream, ours):
    images = {f"Java {v}": IMAGE.format(v) for v in ours}
    for label, image in upstream.items():
        m = UPSTREAM_JAVA.search(image)
        if m and int(m.group(1)) in ours:
            continue
        images.setdefault(label, image)
    return images


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "egg-sync"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def main():
    ours = built_versions()
    sources = json.loads((EGGS / "sources.json").read_text())
    OUT.mkdir(exist_ok=True)

    for name, url in sources.items():
        egg = fetch(url)
        if egg.get("meta", {}).get("version") != "PTDL_v2":
            sys.exit(f"{name}: expected a PTDL_v2 egg, got {egg.get('meta')}")
        egg["docker_images"] = rewrite_images(egg.get("docker_images", {}), ours)
        egg["meta"]["update_url"] = RAW_BASE.format(name)
        (OUT / f"{name}.json").write_text(json.dumps(egg, indent=4, ensure_ascii=False) + "\n")
        print(f"{name}: {', '.join(egg['docker_images'])}")

    # drop eggs that were removed from sources.json
    for stale in OUT.glob("*.json"):
        if stale.stem not in sources:
            stale.unlink()
            print(f"{stale.stem}: removed")


if __name__ == "__main__":
    main()

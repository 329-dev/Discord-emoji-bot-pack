#!/usr/bin/env python3
"""Build a static catalog and downloadable ZIP archives from repository assets."""
import json
import re
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "_site"
CATEGORIES = json.loads((ROOT / "categories.json").read_text(encoding="utf-8"))
LICENSES = ["CREDITS.md", "artwork/icon-sources.json", "artwork/project-sources.json", "LICENSE-LUCIDE.md", "LICENSE-TABLER.md", "artwork/LICENSE-LUCIDE.txt", "artwork/brands/SOURCES.md", "artwork/brands/LICENSE-SIMPLE-ICONS.txt"]
EXTENSIONS = {".png", ".gif"}


def archive(path, files):
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for file in files:
            z.write(file, file.relative_to(ROOT).as_posix())


def main():
    if len(set(CATEGORIES)) != len(CATEGORIES) or any(
        not re.fullmatch(r"[a-z0-9_]+", category) for category in CATEGORIES
    ):
        raise SystemExit("Invalid category names in categories.json")

    groups = []
    assets = []
    for category in CATEGORIES:
        folder = ROOT / category
        if not folder.is_dir():
            raise SystemExit("Missing category: " + category)
        files = sorted(p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in EXTENSIONS)
        if not files:
            raise SystemExit("Empty category: " + category)
        groups.append((category, files))
        assets.extend(files)

    # Keep the human-readable index synchronized with actual filenames.
    index_text = (ROOT / "EMOJI_LIST.md").read_text(encoding="utf-8")
    index = {}
    for match in re.finditer(r"^## (.+)\n\n([^\n]+)", index_text, re.M):
        index[match.group(1)] = re.findall(r"\x60([^\x60]+)\x60", match.group(2))
    for category, files in groups:
        if sorted(index.get(category, [])) != sorted(p.stem for p in files):
            raise SystemExit("Emoji index differs from files in " + category)

    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT / "website", OUT)
    downloads = OUT / "downloads"
    downloads.mkdir()
    catalog = []
    licenses = [ROOT / name for name in LICENSES]
    for category, files in groups:
        dest = OUT / category
        dest.mkdir()
        for file in files:
            shutil.copy2(file, dest / file.name)
        catalog.append({"category": category, "files": [p.name for p in files]})
        archive(downloads / (category + ".zip"), files + licenses + [ROOT / "README.md"])
    (OUT / "catalog.json").write_text(json.dumps(catalog, separators=(",", ":")), encoding="utf-8")
    archive(downloads / "discord-bot-emoji-pack.zip",
            assets + licenses + [ROOT / "README.md", ROOT / "EMOJI_LIST.md"])
    from build_credits import build_credits
    build_credits(OUT)
    (OUT / ".nojekyll").touch()
    print(f"Built {len(assets)} icons in {len(groups)} categories at {OUT}")


if __name__ == "__main__":
    main()

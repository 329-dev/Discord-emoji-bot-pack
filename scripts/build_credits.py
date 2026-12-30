#!/usr/bin/env python3
"""Build a public index of recorded artwork sources and unresolved entries."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def build_credits(out):
    data = json.loads((ROOT / "artwork/icon-sources.json").read_text(encoding="utf-8"))
    project = json.loads((ROOT / "artwork/project-sources.json").read_text(encoding="utf-8"))
    categories = json.loads((ROOT / "categories.json").read_text(encoding="utf-8"))
    sources = {}
    for category, icons in data["groups"].items():
        for name, source in icons.items():
            sources[category + "/" + name + ".png"] = {"kind": "lucide", "source": source}
    for spec in data["animations"]:
        sources["animations/" + spec["name"] + ".gif"] = {"kind": "lucide", "source": spec["icon"]}
    for filename, source in project.items():
        sources[filename] = {"kind": "project", "source": source}

    entries = []
    for category in categories:
        for path in sorted((ROOT / category).iterdir()):
            if not path.is_file() or path.suffix.lower() not in {".png", ".gif"}:
                continue
            filename = category + "/" + path.name
            fallback = {"kind": "brand", "source": "SOURCES.md"} if category == "platform_logos" else {"kind": "review", "source": ""}
            entries.append({"file": filename, **sources.get(filename, fallback)})
    (out / "artwork-credits.json").write_text(json.dumps(entries), encoding="utf-8")
    return len(entries)

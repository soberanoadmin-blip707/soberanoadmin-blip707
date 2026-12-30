#!/usr/bin/env python3
"""Validate canonical OMNEXIS SVG assets using only the Python standard library."""
from pathlib import Path
import json
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "assets" / "brand" / "v1"
MANIFEST = ASSET_DIR / "asset-manifest.json"
FORBIDDEN = {"script", "foreignObject", "image", "iframe", "audio", "video"}
EXPECTED = {"#F5C040", "#FFF0A6", "#B77A19", "#D8CBA8", "#08090C", "#17191E"}

def validate_svg(path: Path) -> list[str]:
    errors = []
    try:
        root = ET.parse(path).getroot()
    except (ET.ParseError, OSError) as exc:
        return [f"{path.relative_to(ROOT)}: XML parse failed: {exc}"]
    if not root.tag.endswith("svg"):
        errors.append(f"{path.name}: root element is not svg")
    if not root.attrib.get("viewBox"):
        errors.append(f"{path.name}: missing viewBox")
    title = root.find("{http://www.w3.org/2000/svg}title")
    desc = root.find("{http://www.w3.org/2000/svg}desc")
    if title is None or not (title.text or "").strip():
        errors.append(f"{path.name}: missing accessible title")
    if desc is None or not (desc.text or "").strip():
        errors.append(f"{path.name}: missing accessible description")
    for node in root.iter():
        local = node.tag.rsplit("}", 1)[-1]
        if local in FORBIDDEN:
            errors.append(f"{path.name}: forbidden element <{local}>")
        for key, value in node.attrib.items():
            if key.rsplit("}", 1)[-1].lower().startswith("on"):
                errors.append(f"{path.name}: event-handler attribute {key}")
            if key in {"href", "{http://www.w3.org/1999/xlink}href"} and not value.startswith("#"):
                errors.append(f"{path.name}: external reference {value}")
    return errors

def main() -> int:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    errors = []
    for name in manifest["files"]:
        path = ASSET_DIR / name
        if not path.is_file():
            errors.append(f"missing asset: {name}")
        else:
            errors.extend(validate_svg(path))
    if manifest.get("version") != "1.0.0":
        errors.append("unexpected manifest version")
    if manifest.get("status") != "proposed_pending_review":
        errors.append("identity must remain proposed until human approval")
    if errors:
        print("\n".join(f"FAIL: {item}" for item in errors))
        return 1
    print(f"PASS: {len(manifest['files'])} SVG assets parsed; manifest valid; approval gate preserved.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

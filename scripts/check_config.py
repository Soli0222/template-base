"""Validate the repository JSON and release version."""
import json
from pathlib import Path
import re


root = Path(__file__).resolve().parents[1]
manifest = root / ".release-please-manifest.json"
for path in sorted(set(root.glob("*.json")) | {manifest}):
    try:
        json.loads(path.read_text())
    except (OSError, ValueError) as error:
        raise SystemExit(f"{path.name}: {error}") from error

if not re.fullmatch(r"\d+\.\d+\.\d+\n?", (root / "version.txt").read_text()):
    raise SystemExit("version.txt: expected MAJOR.MINOR.PATCH")

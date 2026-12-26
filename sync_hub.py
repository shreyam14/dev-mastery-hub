#!/usr/bin/env python3
"""Validate lessons JSON in index.html and mirror both index.html lessons & README.md
into this conversation's Antigravity artifacts so local/GitHub stay 100% synced.
"""
import json
import re
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent
ARTIFACT_DIR = Path(
    "/home/antigravity/.gemini/jetski/brain/v1/default/"
    "jetski_remote_agents_3p_devbox/bcb18958-f2bc-4ccf-8dda-c4902e26fe2f"
)

PATTERN = re.compile(
    r'(<script id="lessons-data" type="application/json">)(.*?)(</script>)',
    re.S,
)

index_html = (REPO_DIR / "index.html").read_text(encoding="utf-8")
match = PATTERN.search(index_html)
if not match:
    raise SystemExit("ERROR: lessons-data script tag missing in index.html")

# Strict JSON validation (fails fast before any commit/push!)
lessons = json.loads(match.group(2))
if not isinstance(lessons, list):
    raise SystemExit("ERROR: lessons-data must be a JSON array")

print(f"JSON valid: {len(lessons)} lesson(s) -> latest: {lessons[0]['id'] if lessons else 'none'}")

if ARTIFACT_DIR.exists():
    # Sync JSON into Antigravity artifact reader if present
    reader_artifact = ARTIFACT_DIR / "dev_mastery_reader.html"
    if reader_artifact.exists():
        art_html = reader_artifact.read_text(encoding="utf-8")
        art_match = PATTERN.search(art_html)
        if art_match:
            new_art_html = (
                art_html[: art_match.start(2)]
                + match.group(2)
                + art_html[art_match.end(2) :]
            )
            reader_artifact.write_text(new_art_html, encoding="utf-8")
            print("Synced -> dev_mastery_reader.html artifact")

    # Sync README.md into dev_mastery_progress.md artifact
    readme_text = (REPO_DIR / "README.md").read_text(encoding="utf-8")
    (ARTIFACT_DIR / "dev_mastery_progress.md").write_text(readme_text, encoding="utf-8")
    print("Synced -> dev_mastery_progress.md artifact")

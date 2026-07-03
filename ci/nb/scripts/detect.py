"""Detect changed notebook files and resolve them to manifest projects.

Diffs the commit, filters to notebooks/, cross-references against the
manifest, and writes affected_projects.json for downstream stages.
Fails if any changed notebook path is not registered in the manifest.
"""

import json
import os
import subprocess
import sys
import yaml

before = os.environ["CI_COMMIT_BEFORE_SHA"]
after = os.environ["CI_COMMIT_SHA"]
manifest_file = os.environ["NOTEBOOK_MANIFEST_FILE"]

with open(manifest_file) as f:
    manifest = yaml.safe_load(f)

changed = subprocess.check_output(
    ["git", "diff", "--name-only", before, after],
    text=True
).splitlines()

notebook_changes = [p for p in changed if p.startswith("notebooks/")]

matched = []
unmatched = []

manifest_changed = False

for path in notebook_changes:
    if path == manifest_file:
        manifest_changed = True
        continue
    found = False
    for project in manifest["projects"]:
        root = project["project_path"].rstrip("/") + "/"
        if path.startswith(root) or path == project["project_path"]:
            matched.append(project)
            found = True
            break
    if not found:
        unmatched.append(path)

dedup = []
seen = set()
for p in matched:
    if p["project_name"] not in seen:
        dedup.append(p)
        seen.add(p["project_name"])

if unmatched:
    print("Notebook changes found but not mapped in manifest:")
    for p in unmatched:
        print("  -", p)
    sys.exit(1)

with open("affected_projects.json", "w") as f:
    json.dump(dedup, f, indent=2)

print("Changed files:")
for p in changed:
    print("  -", p)

if manifest_changed:
    print(f"Manifest changed: {manifest_file}")

print(f"Affected projects: {len(dedup)}")

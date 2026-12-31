#!/usr/bin/env python3
"""Uploads the files to the release "files" and counts how often they were downloaded there.

GitHub counts downloads of release files itself, so the app does not need to report anything. Replacing a file starts its
counter again, that is why stats.json keeps the total. Runs in GitHub Actions and uses the gh command.
"""
import json
import os
import shutil
import subprocess
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RELEASE = "files"


def gh(*arguments, check=True):
    return subprocess.run(["gh", *arguments], cwd=ROOT, check=check, capture_output=True, text=True).stdout


def main():
    release = gh("release", "view", RELEASE, "--json", "assets", check=False)
    if not release:
        gh("release", "create", RELEASE, "--title", "Files for the app", "--notes", "The app loads these files. The code is in the repository.")
        release = '{"assets": []}'
    assets = {asset["name"]: asset for asset in json.loads(release)["assets"]}

    with open(os.path.join(ROOT, "index.json"), encoding="utf-8") as file:
        entries = json.load(file)["entries"]
    stats_path = os.path.join(ROOT, "stats.json")
    stats = json.load(open(stats_path, encoding="utf-8")) if os.path.exists(stats_path) else {}

    with tempfile.TemporaryDirectory() as folder:
        for entry in entries:
            name = entry["id"] + ".json"
            asset = assets.get(name)
            known = stats.setdefault(entry["id"], {"total": 0, "last": 0, "sha256": ""})
            if asset:
                # "last" is what the counter showed the last time
                known["total"] += max(asset["downloadCount"] - known["last"], 0)
                known["last"] = asset["downloadCount"]
            if not asset or known["sha256"] != entry["sha256"]:
                path = os.path.join(folder, name)
                shutil.copyfile(os.path.join(ROOT, entry["file"]), path)
                gh("release", "upload", RELEASE, path, "--clobber")
                known["last"] = 0
                known["sha256"] = entry["sha256"]
                print("uploaded", name)

    with open(stats_path, "w", encoding="utf-8", newline="\n") as file:
        json.dump(stats, file, indent=2, sort_keys=True)
        file.write("\n")


if __name__ == "__main__":
    main()

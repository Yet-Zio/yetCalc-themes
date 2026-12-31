#!/usr/bin/env python3
"""Checks the themes and writes index.json.

  python scripts/catalog.py check      only looks for mistakes
  python scripts/catalog.py build      also writes index.json

Needs Python 3.9 or newer and nothing else.
"""
import datetime
import hashlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KIND = "themes"
FILE = "theme.json"
DOWNLOAD = "https://github.com/Yet-Zio/yetCalc-themes/releases/download/files/"
COLORS = ["background", "keypad", "box", "pressed", "text", "secondaryText", "accent", "clear", "equals", "equalsText"]
LICENSES = ["CC0-1.0", "CC-BY-4.0", "CC-BY-SA-4.0", "MIT", "Apache-2.0", "GPL-3.0-only", "GPL-3.0-or-later", "Unlicense"]
MAX_BYTES = 100_000


def read(path):
    with open(path, encoding="utf-8") as file:
        text = file.read()
    # The template of the app explains the colors in lines that start with //
    return json.loads("\n".join(line for line in text.split("\n") if not line.lstrip().startswith("//")))


def check(name, data):
    """Returns the mistakes of one theme."""
    problems = []
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{1,39}", name):
        problems.append("the folder name may only have a-z, 0-9 and -, with 2 to 40 characters")
    for key, length in (("name", 40), ("author", 60), ("license", 40)):
        value = data.get(key)
        if not isinstance(value, str) or not value.strip() or len(value) > length:
            problems.append(f'"{key}" is missing or longer than {length} characters')
    for key, length in (("description", 300), ("contact", 200), ("version", 20)):
        if not isinstance(data.get(key, ""), str) or len(data.get(key, "")) > length:
            problems.append(f'"{key}" is longer than {length} characters')
    if data.get("license") not in LICENSES:
        problems.append('"license" has to be one of ' + ", ".join(LICENSES))
    for color in COLORS:
        if not re.fullmatch(r"#[0-9A-Fa-f]{6}", str(data.get(color, ""))):
            problems.append(f'"{color}" has to be a color like "#FF8800"')
    return problems


def entry(name, data):
    return {"colors": {color: data[color].upper() for color in COLORS}}


# ---- The same for themes and extensions ----


def load(path, default):
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return default


def main(command):
    folder = os.path.join(ROOT, KIND)
    index_path = os.path.join(ROOT, "index.json")
    old = {item["id"]: item for item in load(index_path, {"entries": []})["entries"]}
    downloads = load(os.path.join(ROOT, "stats.json"), {})
    entries, names, failed = [], {}, False

    for name in sorted(os.listdir(folder)):
        path = os.path.join(folder, name, FILE)
        try:
            with open(path, "rb") as file:
                content = file.read()
            data = read(path)
            problems = check(name, data) if isinstance(data, dict) else ["this is not a JSON object"]
        except FileNotFoundError:
            content, data, problems = b"", {}, [f"{FILE} is missing"]
        except (UnicodeDecodeError, json.JSONDecodeError) as error:
            content, data, problems = b"", {}, [f"the file cannot be read: {error}"]
        others = [file for file in os.listdir(os.path.join(folder, name)) if file != FILE]
        if others:
            problems.append("there may be no other files: " + ", ".join(others))
        if b"\r" in content:
            problems.append("lines have to end with LF, not CRLF")
        if len(content) > MAX_BYTES:
            problems.append("the file is too large")
        title = str(data.get("name", "")).strip().lower()
        if title in names:
            problems.append(f"{names[title]} has the same name")
        names[title] = name
        for problem in problems:
            print(f"{KIND}/{name}: {problem}")
        if problems:
            failed = True
            continue

        item = {
            "id": name, "file": f"{KIND}/{name}/{FILE}", "sha256": hashlib.sha256(content).hexdigest(),
            "name": data["name"].strip(), "author": data["author"].strip(), "contact": data.get("contact", ""),
            "description": data.get("description", ""), "license": data["license"], "version": data.get("version", "1.0"),
            "added": old.get(name, {}).get("added") or datetime.date.today().isoformat(),
            "downloads": downloads.get(name, {}).get("total", 0),
        }
        item.update(entry(name, data))
        entries.append(item)

    if failed:
        sys.exit(1)
    print(f"{len(entries)} {KIND} are fine")
    if command == "build":
        with open(index_path, "w", encoding="utf-8", newline="\n") as file:
            json.dump({"format": 1, "download": DOWNLOAD, "entries": entries}, file, ensure_ascii=False, indent=2)
            file.write("\n")


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("check", "build"):
        sys.exit(__doc__)
    main(sys.argv[1])

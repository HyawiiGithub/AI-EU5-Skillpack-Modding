#!/usr/bin/env python3
"""Regenerate the vanilla branch index files from a game install.

Usage:
    python3 tools/build_vanilla_indexes.py <game_in_game_dir> [--index-dir DIR] [--patch PATCH] [--build BUILD]

The index files must already exist in --index-dir. The script keeps the
existing folder descriptions and key folder labels, and updates the counts,
file lists, totals, and patch lines from the game install.
"""

import argparse
import os
import re
import sys


INDEXES = {
    "common": {
        "file": "VANILLA-INDEX.md",
        "title": "VANILLA-INDEX",
        "intro": (
            "This index lists the `game/in_game/common/` subfolders on the `vanilla` branch "
            "with file counts. Use it to jump to the right folder before you search or open files."
        ),
        "root": False,
    },
    "events": {
        "file": "VANILLA-EVENTS-INDEX.md",
        "title": "VANILLA-EVENTS-INDEX",
        "intro": (
            "This index lists the `game/in_game/events/` subfolders on the `vanilla` branch "
            "with file counts. Use it to jump to the right event folder before you search or open files."
        ),
        "root": True,
        "root_key": "files directly in events/",
        "root_title": "events/",
        "root_default_desc": "Root event files",
    },
    "gui": {
        "file": "VANILLA-GUI-INDEX.md",
        "title": "VANILLA-GUI-INDEX",
        "intro": (
            "This index lists the `game/in_game/gui/` subfolders on the `vanilla` branch "
            "with file counts. Use it to jump to the right GUI folder before you search or open files."
        ),
        "root": True,
        "root_key": "files directly in gui/",
        "root_title": "gui/",
        "root_default_desc": "Root GUI files",
    },
}


def read_text(path):
    with open(path, encoding="utf-8", newline="") as handle:
        return handle.read()


def section(text, heading):
    start = text.find(heading)
    if start == -1:
        return ""
    body_start = start + len(heading)
    next_heading = text.find("\n## ", body_start)
    if next_heading == -1:
        return text[body_start:]
    return text[body_start:next_heading]


def parse_all_subfolders(text):
    counts = {}
    descriptions = {}
    body = section(text, "## All subfolders")
    for folder, count, description in re.findall(
        r"^\| `([^`]+)` \| (\d+) \| (.*?) \|$", body, re.MULTILINE
    ):
        counts[folder] = int(count)
        descriptions[folder] = description
    return counts, descriptions


def parse_key_folders(text):
    rows = []
    body = section(text, "## Key folders")
    for need, folder, _ in re.findall(
        r"^\| (.*?) \| `([^`]+)` \| (\d+) \|$", body, re.MULTILINE
    ):
        rows.append((need, folder))
    return rows


def parse_patch_build(text):
    match = re.search(
        r"Assumed patch: \*\*EU5 ([0-9.]+)\*\* \(build ([0-9]+)\)\.",
        text,
    )
    if not match:
        return None, None
    return match.group(1), match.group(2)


def count_files(root):
    total = 0
    for _, _, filenames in os.walk(root):
        total += len(filenames)
    return total


def scan_folder(path):
    if not os.path.isdir(path):
        raise SystemExit(f"Game folder not found: {path}")
    entries = os.listdir(path)
    subfolders = sorted(
        (name for name in entries if os.path.isdir(os.path.join(path, name))),
        key=str.lower,
    )
    root_files = sorted(
        (name for name in entries if os.path.isfile(os.path.join(path, name))),
        key=str.lower,
    )
    counts = {}
    for name in subfolders:
        counts[name + "/"] = count_files(os.path.join(path, name))
    return counts, root_files


def render_index(kind, config, text, counts, root_files, patch, build):
    newline = "\r\n" if "\r\n" in text else "\n"
    normalized = text.replace("\r\n", "\n")
    old_counts, descriptions = parse_all_subfolders(normalized)
    key_rows = parse_key_folders(normalized)
    if not key_rows:
        raise SystemExit(f"Key folders table not found in {config['file']}")

    key_table_rows = []
    for need, folder in key_rows:
        if config["root"] and folder == config["root_title"]:
            count = len(root_files)
        else:
            count = counts.get(folder, 0)
            if folder not in counts:
                print(f"warning: key folder not in game install: {folder}", file=sys.stderr)
        key_table_rows.append(f"| {need} | `{folder}` | {count} |")

    root_count = len(root_files)
    subfolder_rows = []
    new_folders = []
    removed_folders = sorted(
        (
            folder
            for folder in old_counts
            if folder != config.get("root_key") and folder not in counts
        ),
        key=str.lower,
    )
    for folder in sorted(counts, key=str.lower):
        description = descriptions.get(folder)
        if description is None:
            description = "New folder - add a one-line description"
            new_folders.append(folder)
        subfolder_rows.append(f"| `{folder}` | {counts[folder]} | {description} |")

    if config["root"]:
        root_key = config["root_key"]
        root_desc = descriptions.get(root_key, config["root_default_desc"])
        subfolder_rows.append(f"| `{root_key}` | {root_count} | {root_desc} |")

    subfolder_count = len(counts)
    subfolder_files = sum(counts.values())
    total_files = subfolder_files + root_count

    if config["root"]:
        subfolder_intro = (
            f"`game/in_game/{kind}/` has {subfolder_count} subfolders and {total_files} files, "
            f"including {root_count} files directly in `{kind}/`."
        )
        total_line = (
            f"Total: {subfolder_count} subfolders, {root_count} root files, {total_files} files."
        )
    else:
        subfolder_intro = (
            f"`game/in_game/{kind}/` has {subfolder_count} subfolders and {total_files} files."
        )
        total_line = f"Total: {subfolder_count} subfolders, {total_files} files."

    orientation = (
        f"Orientation: {subfolder_count} subfolders and {total_files} files in "
        f"`game/in_game/{kind}` for v{patch}. Confirm names against `script_docs` for the target patch."
    )

    lines = [
        f"# {config['title']}",
        "",
        "**Built By Hyawii and Jarvis :D Updated Every EU5 Update**",
        "",
        "Repository: https://github.com/HyawiiGithub/AI-EU5-Skillpack-Modding",
        "",
        f"Assumed patch: **EU5 {patch}** (build {build}).",
        "",
        config["intro"],
        "",
        "Counts include only the text files copied to this branch. Binary files and `gfx/` are not included.",
        "",
        "## How to use",
        "",
        "1. Find the system in the request.",
        "2. Open the matching folder from the table below.",
        "3. Read the smallest file that answers the question. Do not load the whole folder.",
        "4. Confirm API names against `script_docs` for the target patch.",
        "",
        "## Key folders",
        "",
        "| Need | Folder | Files |",
        "| --- | --- | --- |",
        *key_table_rows,
        "",
        "## All subfolders",
        "",
        subfolder_intro,
        "",
        "| Subfolder | Files | Description |",
        "| --- | --- | --- |",
        *subfolder_rows,
        "",
        total_line,
        "",
    ]

    if config["root"]:
        lines.extend(
            [
                f"## Root files in `{kind}/`",
                "",
                f"These {root_count} files are directly in `game/in_game/{kind}/`.",
                "",
                "| File |",
                "| --- |",
                *[f"| `{name}` |" for name in root_files],
                "",
            ]
        )

    lines.append(orientation)
    output = newline.join(lines) + newline

    for folder in new_folders:
        print(
            f"warning: {config['file']}: new folder needs a description: {folder}",
            file=sys.stderr,
        )
    for folder in removed_folders:
        print(
            f"warning: {config['file']}: folder no longer in game install: {folder}",
            file=sys.stderr,
        )

    changed = []
    for folder in sorted(counts, key=str.lower):
        old = old_counts.get(folder)
        if old is not None and old != counts[folder]:
            changed.append(f"{folder} {old} -> {counts[folder]}")
    if config["root"]:
        old = old_counts.get(config["root_key"])
        if old is not None and old != root_count:
            changed.append(f"{config['root_key']} {old} -> {root_count}")
    for item in changed:
        print(f"note: {config['file']}: count changed: {item}", file=sys.stderr)

    return output


def main():
    parser = argparse.ArgumentParser(
        description="Regenerate the vanilla branch index files from a game install."
    )
    parser.add_argument(
        "game_in_game_dir",
        help="Path to the game/in_game folder in the game install.",
    )
    parser.add_argument(
        "--index-dir",
        default=".",
        help="Folder with the existing VANILLA-*.md index files. Default: current folder.",
    )
    parser.add_argument("--patch", help="Game patch version, for example 1.5.0.")
    parser.add_argument("--build", help="Game build number, for example 12345678.")
    args = parser.parse_args()

    game_dir = os.path.abspath(args.game_in_game_dir)
    index_dir = os.path.abspath(args.index_dir)

    results = {}
    for kind, config in INDEXES.items():
        path = os.path.join(index_dir, config["file"])
        if not os.path.isfile(path):
            raise SystemExit(f"Index file not found: {path}")
        text = read_text(path)
        normalized = text.replace("\r\n", "\n")
        old_patch, old_build = parse_patch_build(normalized)
        if not old_patch or not old_build:
            raise SystemExit(f"Patch line not found in {path}")
        patch = args.patch or old_patch
        build = args.build or old_build

        counts, root_files = scan_folder(os.path.join(game_dir, kind))
        results[path] = render_index(
            kind, config, text, counts, root_files, patch, build
        )

    for path, output in results.items():
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(output)
        print(f"updated {path}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Module that contains the read-only scan for files whose app or command is no longer installed."""

import os
import plistlib
import re
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HOME = Path.home()
LIBRARY = HOME / "Library"
APP_ROOTS = [Path("/Applications"), HOME / "Applications", Path("/System/Applications"), Path("/System/Library/CoreServices")]
LOCATIONS = [LIBRARY / name for name in ("Application Support", "Preferences", "Containers", "Group Containers", "HTTPStorages")]
SUFFIX = re.compile(r"\.(plist|binarycookies|savedState)$")
APPLE_PREFIXES = (".globalpreferences", "com.apple.", "group.com.apple.", "systemgroup.", "apple")
SHARED = {".cache", ".config", ".local", ".Trash", ".ssh", ".gnupg"}
APPLE_NAMES = {
    "addressbook", "animoji", "askpermission", "byhost", "caches", "callhistorydb", "callhistorytransactions", "clouddocs",
    "contextstoreagent", "controlcenter", "crashreporter", "defaultstore", "defaultstoreshm", "defaultstorewal", "differentialprivacy",
    "diskimages", "familycircled", "fileprovider", "icloud", "icloudmailagent", "identityservicesd", "intelligenceflow", "knowledge",
    "loginwindow", "mbuseragent", "mobilesync", "networkserviceproxy", "pbs", "sesstorage", "sharedfilelistd", "spotlight", "syncservices",
}  # fmt: skip


def normalize(name: str) -> str:
    return re.sub(r"[^a-z0-9]", "", name.lower())


def run(*command: str) -> list[str]:
    try:
        return subprocess.run(command, capture_output=True, text=True, timeout=20).stdout.split("\n")
    except (OSError, subprocess.TimeoutExpired):
        return []


def entries(folder: Path) -> list[Path]:
    try:
        return sorted(folder.iterdir())
    except OSError as error:
        print(f"unreadable  {folder}: {error.strerror}")
        return []


def installed() -> tuple[set[str], set[str]]:
    ids, names = set(), set()
    for root in APP_ROOTS:
        for app in [*root.glob("*.app"), *root.glob("*/*.app")]:
            names.add(normalize(app.stem))
            try:
                info = plistlib.loads((app / "Contents/Info.plist").read_bytes())
            except (OSError, plistlib.InvalidFileException, ValueError):
                continue
            ids.add(str(info.get("CFBundleIdentifier", "")).lower())
            names |= {normalize(str(info.get(key, ""))) for key in ("CFBundleName", "CFBundleDisplayName", "CFBundleExecutable")}
    for kind in ("--cask", "--formula"):
        names |= {normalize(name) for name in run("brew", "list", kind)}
    folders = [*os.environ.get("PATH", "").split(":"), "/usr/libexec", HOME / ".local/bin", HOME / ".cargo/bin"]
    for folder in folders:
        try:
            names |= {normalize(name) for name in os.listdir(folder)}
        except OSError:
            continue
    for folder in ("/System/Library/LaunchAgents", "/System/Library/LaunchDaemons"):
        names |= {normalize(path.stem.split(".")[-1]) for path in Path(folder).glob("*.plist")}
    return ids - {""}, names - {""}


def owned(name: str, ids: set[str], names: set[str]) -> bool:
    label = SUFFIX.sub("", name).lower()
    key = normalize(label)
    if label.startswith(APPLE_PREFIXES) or key in APPLE_NAMES or key in names:
        return True
    label = re.sub(r"^(group\.|[a-z0-9]{10}\.)", "", label)
    if "." not in label:
        return False
    vendors = {".".join(item.split(".")[:2]) for item in ids}
    return label in ids or ".".join(label.split(".")[:2]) in vendors or normalize(label.split(".")[-1]) in names


def describe(path: Path) -> str:
    size = (run("du", "-sh", str(path))[0].split("\t")[0] or "?").strip()
    days = int((time.time() - path.lstat().st_mtime) / 86400)
    link = f" -> {os.readlink(path)}" if path.is_symlink() else ""
    return f"{size:>6}  {days:>4}d  {path}{link}"


def dead_agents() -> list[str]:
    found = []
    for folder in (LIBRARY / "LaunchAgents", Path("/Library/LaunchAgents"), Path("/Library/LaunchDaemons")):
        for path in folder.glob("*.plist"):
            try:
                job = plistlib.loads(path.read_bytes())
            except (OSError, plistlib.InvalidFileException, ValueError):
                continue
            program = job.get("Program") or (job.get("ProgramArguments") or [""])[0]
            if program.startswith("/") and not Path(program).exists():
                found.append(f"{path}  runs missing {program}")
    return found


def main() -> None:
    ids, names = installed()
    print(f"{len(ids)} apps, {len(names)} known names. Size, days since the last change, path.")
    groups = {folder: entries(folder) for folder in LOCATIONS}
    groups[HOME / ".config"] = entries(HOME / ".config")
    groups[HOME] = [path for path in entries(HOME) if path.name.startswith(".") and path.is_dir() and path.name not in SHARED]
    with ThreadPoolExecutor(max_workers=4) as pool:
        for folder, paths in groups.items():
            candidates = [path for path in paths if path.name != ".DS_Store" and not owned(path.name, ids, names)]
            print(f"\n== {folder} ({len(candidates)} of {len(paths)})")
            for line in pool.map(describe, candidates):
                print(line)
    print("\n== Startup Items With a Missing Program")
    print("\n".join(dead_agents()) or "none")


if __name__ == "__main__":
    main()

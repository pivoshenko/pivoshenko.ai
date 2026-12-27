---
name: macos-cleanup
description: Find what deleted apps and tools left behind on a Mac, and clear junk with Mole, after asking. Use for "clean my mac", "disk is full", "free up disk space", "remove app leftovers", "leftover configs", "clean up my dotfolders".
tags: [macos, cleanup]
updated_at: 2026-12-27
---

# macOS Cleanup

Mole clears the junk. This skill finds the leftovers that Mole does not look for, and proves whose they were.

## Flow

1. Scan, read-only and in parallel. A Mole preview can take minutes, so run both in the background:
   - `python3 <skill-dir>/scripts/leftovers.py`
   - `mo clean --dry-run`
   - `mo purge --dry-run`, for old build folders
   - `df -h /System/Volumes/Data`

   `mo` missing -> offer `brew install mole`, and go on with the leftovers

2. Judge every leftover candidate, as below
3. Report the free space, then Mole's totals by group, then a leftovers table: path, size, last change, former owner, evidence, verdict. Leave out nothing that was flagged
4. Ask with `AskUserQuestion`, multiSelect. Leftovers, junk, and build folders are separate options, and so is anything over 1 GB or that cannot be rebuilt
5. Remove what was confirmed:
   - Leftovers go to the Trash, never `rm`: `osascript -e 'tell app "Finder" to delete POSIX file "<absolute path>"'`
   - A login item -> `launchctl bootout gui/$(id -u)/<label>` first, then its file to the Trash
   - Junk -> `mo clean`. It takes everything in its preview, so protect what the user wants to keep with `mo clean --whitelist` first
   - Build folders -> the user runs `mo purge` and picks them, or names the ones to delete
6. Compare `df` with step 1. Little changed -> the Trash is not empty yet, or `tmutil listlocalsnapshots /` still holds the space

## Judge a Leftover

The script lists names that match no installed app, package, or command. That is a hint, not proof:

1. Name the owner, from the bundle identifier, the files inside, or a search. Unknown -> `ask`
2. Look for it under other names: `mdfind "kMDItemCFBundleIdentifier == '<id>'"`, `brew list`, `command -v`, and package managers such as npm, pnpm, uv, and cargo
3. Check that nothing uses it: a running process, a recent change, a project or shell config that names it, or a library inside another app
4. Look inside before the verdict:
   - `gone` - the owner is known, missing, and nothing uses it
   - `ask` - the owner is unclear, or the folder holds work, keys, sessions, or a browser profile. Say what is in it
   - `keep` - in use, part of macOS, or shared by a vendor whose other apps are installed

## Rules

- Nothing is removed during the scan, and nothing that the user did not confirm in this session
- Never touch `~/.ssh`, `~/.gnupg`, keychains, `.env` files, Mail, Photos, iCloud Drive, or a repository's tracked files
- Files that the user's dotfiles manage are changed there, not here. A symlink into a repository is one of them
- No `sudo` unless the user agrees. Never prune Docker volumes or delete device backups and simulators without a separate yes
- Unsure -> `ask`. A missed leftover costs nothing, a wrong delete does

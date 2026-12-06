#!/usr/bin/env python3
"""check_updates.py — is a newer release of academic-article-agents available?

Reads the installed family version (VERSION at the repository root) and asks the GitHub API
for the latest release. The repository is public, so no sign-in is needed; when the GitHub CLI
(`gh`) is signed in, or a GITHUB_TOKEN environment variable is set, the request uses it (a
higher rate limit). If the API cannot answer, it asks Git for the release tags of the clone you
installed from (`git ls-remote --tags`); that needs no extra tool.
Nothing about your work is sent: no profile data, no paths, no text.

Exit codes: 0 up to date (or newer), 1 an update is available, 2 could not check.
Stdlib only.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

REPO = "lb-rezende/academic-article-agents"
API = f"https://api.github.com/repos/{REPO}/releases/latest"
RELEASES = f"https://github.com/{REPO}/releases"


def installed_version() -> str | None:
    here = Path(__file__).resolve()
    for parent in here.parents:
        f = parent / "VERSION"
        if f.is_file():
            return f.read_text(encoding="utf-8").strip()
    return None


def parse(v: str) -> tuple[int, ...]:
    nums = re.findall(r"\d+", v.split("-", 1)[0])
    return tuple(int(n) for n in nums[:3]) + (0,) * (3 - len(nums[:3]))


def git_latest_tag() -> tuple[dict | None, str]:
    """Highest vX.Y.Z tag of this clone's origin, through Git's own access (no gh, no token)."""
    if not shutil.which("git"):
        return None, "no git"
    root = Path(__file__).resolve().parents[4] if len(Path(__file__).resolve().parents) > 4 else None
    url = None
    if root is not None:
        r = subprocess.run(["git", "-C", str(root), "remote", "get-url", "origin"], capture_output=True,
                           text=True, encoding="utf-8", errors="replace", timeout=20)
        url = r.stdout.strip() if r.returncode == 0 and r.stdout.strip() else None
    url = url or f"https://github.com/{REPO}.git"
    try:
        r = subprocess.run(["git", "ls-remote", "--tags", "--refs", url], capture_output=True,
                           text=True, encoding="utf-8", errors="replace", timeout=60)
    except (OSError, subprocess.TimeoutExpired) as e:
        return None, f"git ({e})"
    if r.returncode != 0:
        return None, "git refused"
    tags = re.findall(r"refs/tags/(v?\d+\.\d+\.\d+)\s*$", r.stdout, re.M)
    if not tags:
        return None, "git: no release tags"
    best = max(tags, key=parse)
    return {"tag_name": best, "html_url": f"{RELEASES}/tag/{best}"}, "git"


def latest_release() -> tuple[dict | None, str]:
    """(release JSON or None, how it was obtained / why it failed)."""
    if shutil.which("gh"):
        r = subprocess.run(["gh", "api", f"repos/{REPO}/releases/latest"], capture_output=True,
                           text=True, encoding="utf-8", errors="replace", timeout=20)
        if r.returncode == 0:
            return json.loads(r.stdout), "gh"
        # gh failed (not signed in, no access, or no release yet): fall through to the token
    headers = {"Accept": "application/vnd.github+json",
               "User-Agent": "academic-article-agents-check-updates"}
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(API, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            return json.load(r), "token" if token else "anonymous"
    except urllib.error.HTTPError as e:
        failed = f"http {e.code}"
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        failed = f"offline ({e})"
    data, how = git_latest_tag()           # the API did not answer: ask Git
    return (data, how) if data else (None, failed)


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    mine = installed_version()
    if not mine:
        print("Could not find the VERSION file of this installation.")
        return 2
    data, how = latest_release()
    if data is None:
        if how.startswith("offline"):
            print(f"Installed: {mine}. Could not reach GitHub: {how[9:-1]}. Check your connection.")
        elif how in ("http 404", "http 401", "http 403"):
            print(f"Installed: {mine}. Could not see the latest release. Either none is published "
                  f"yet, or GitHub refused the request (the anonymous rate limit is 60 requests "
                  f"an hour): check that `git pull` works in the folder you cloned, or sign in "
                  f"with `gh auth login` (GitHub CLI) or set GITHUB_TOKEN, then try again. "
                  f"Releases: {RELEASES}")
        else:
            print(f"Installed: {mine}. GitHub answered {how}; try again later.")
        return 2
    latest = str(data.get("tag_name", "")).lstrip("vV")
    if not latest:
        print(f"Installed: {mine}. The latest release has no version tag.")
        return 2
    if parse(latest) > parse(mine):
        print(f"Update available: {mine} -> {latest}")
        print(f"Release notes: {data.get('html_url') or RELEASES}")
        print("To update: run `git pull` in the folder where you cloned the repository, "
              "then `python install.py --check`.")
        return 1
    print(f"Up to date: {mine} (latest release {latest}).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

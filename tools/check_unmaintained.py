#!/usr/bin/env python3
"""Simple checker for archived / likely unmaintained GitHub repos.

Usage: GITHUB_TOKEN=... python3 tools/check_unmaintained.py repos.txt

Input: repos.txt - one line per repo. Accepts either "owner/repo" or full URL.

Output: TSV: owner/repo\tarchived\tpushed_at\treason
"""
import os
import sys
import re
from datetime import datetime, timezone, timedelta
try:
    import requests
except Exception:
    print("requests is required. Install with: pip install requests", file=sys.stderr)
    sys.exit(2)

API = "https://api.github.com/repos/{owner}/{repo}"

def parse_line(line):
    line = line.strip()
    if not line:
        return None
    # owner/repo
    m = re.match(r"^([\w\-\.]+)/([\w\-\.]+)$", line)
    if m:
        return m.group(1), m.group(2)
    # full URL
    m = re.search(r"github.com/([\w\-\.]+)/([\w\-\.]+)", line)
    if m:
        return m.group(1), m.group(2)
    return None

def check_repo(owner, repo, token, stale_days=365*2):
    url = API.format(owner=owner, repo=repo)
    headers = {"Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"token {token}"
    r = requests.get(url, headers=headers)
    if r.status_code == 404:
        return None, None, "not_found"
    data = r.json()
    archived = data.get("archived", False)
    pushed = data.get("pushed_at")
    reason = ""
    if archived:
        reason = "archived"
    else:
        if pushed:
            pushed_dt = datetime.fromisoformat(pushed.replace("Z", "+00:00"))
            age = datetime.now(timezone.utc) - pushed_dt
            if age > timedelta(days=stale_days):
                reason = f"no-recent-push:{age.days}d"
        else:
            reason = "no-push-info"
    return archived, pushed, reason

def main(argv):
    if len(argv) < 2:
        print("Usage: repos.txt", file=sys.stderr)
        return 2
    token = os.environ.get("GITHUB_TOKEN")
    infile = argv[1]
    if not os.path.exists(infile):
        print("Input file not found", file=sys.stderr)
        return 2
    with open(infile, "r", encoding="utf-8") as f:
        for line in f:
            parsed = parse_line(line)
            if not parsed:
                continue
            owner, repo = parsed
            try:
                archived, pushed, reason = check_repo(owner, repo, token)
            except Exception as e:
                print(f"{owner}/{repo}\tERROR\t{e}")
                continue
            if archived is None:
                print(f"{owner}/{repo}\tNOT_FOUND\t-\tnot_found")
            else:
                print(f"{owner}/{repo}\t{archived}\t{pushed or '-'}\t{reason or '-'}")
    return 0

if __name__ == '__main__':
    sys.exit(main(sys.argv))

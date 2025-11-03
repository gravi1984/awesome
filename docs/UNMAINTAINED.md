# Marking Unmaintained Repositories

This project indexes many third-party repositories. To help readers quickly assess project health we mark entries that are clearly unmaintained or archived.

When to mark an entry as unmaintained
- Repository is archived on GitHub (recommended).
- No commits or activity for a long time (configurable; e.g. 2+ years).
- The project README or issue threads state it is deprecated or unmaintained.

How to mark an entry in `readme.md`
- Add the text ` (unmaintained)` at the end of the entry description. Example:

```
- [Some Project](https://github.com/owner/some-project#readme) - Useful tool for X. (unmaintained)
```

Automated checks

A helper script is provided at `tools/check_unmaintained.py` to test a list of GitHub repositories and report which are archived or have low recent activity. The script uses the GitHub REST API and requires a token with public repo access in the `GITHUB_TOKEN` environment variable.

Usage

1. Create a file `repos.txt` with one `owner/repo` per line, or one full GitHub URL per line.
2. Run:

```bash
GITHUB_TOKEN=... python3 tools/check_unmaintained.py repos.txt
```

The script prints a tab-separated table: `owner/repo\tarchived\tpushed_at\treason` where `reason` is a short explanation ("archived", "no-recent-push").

Manual verification

Automated checks are heuristics — always verify findings by opening the repo page and reading recent activity, issues and PRs before marking entries in `readme.md`.

If you want, I can also add a small CI job that runs this script periodically and opens issues or PRs with suggested unmaintained entries for maintainer review.

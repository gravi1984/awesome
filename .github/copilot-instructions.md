## Repo summary

This repository is a curated index of "awesome-..." Markdown lists. The primary artifact is the root `readme.md` which links to many external "awesome" lists. Most changes are content edits to Markdown files — there is no application build system.

## What a coding agent should know (big picture)

- The repo is a content curation: source files are Markdown docs (root `readme.md`, `awesome.md`, `contributing.md`, `create-list.md`, `pull_request_template.md`, and `media/readme.md`). Agents should treat edits as documentation/content work, not code refactors.
- Entries in `readme.md` are organized into categories. New lists are added as a single bullet under the correct category and must follow the formatting rules in `pull_request_template.md` and `awesome.md`.

## Key developer workflows (explicit commands and checks)

- Validate a candidate awesome list locally with `awesome-lint` (project requires lists to pass it):
  - Install: `npm i -g awesome-lint` (or use your environment's npm/yarn)
  - Run: `awesome-lint path/to/other-list`
- Confirm the default branch is `main` before proposing changes.
- Use `gh` for quick PR/issue operations when authenticated:
  - List issues: `gh issue list --state open --limit 100`
  - Create PR: `gh pr create --fill`

## Project-specific conventions (do not invent these)

- PR title format: `Add Name of List` (must not include the word "Awesome", must be title-cased). See `pull_request_template.md` for examples.
- Entry format in `readme.md`: `- [Title](https://github.com/owner/awesome-foo#readme) - Short description.`
  - Description must start with uppercase and end with a period.
  - URL must end with `#readme`.
- New lists must have existed for at least 30 days before being proposed here (see `create-list.md`).
- No blockchain-related lists.
- License: recommend `CC0` and a `license` file in the repo root. Do not add a license section to the readme.

## Integration points & files to inspect for context

- `readme.md` — primary index and category structure (biggest file, many entries).
- `pull_request_template.md` — definitive PR checklist and list requirements (use for validations).
- `awesome.md` — manifesto and badges (branding and content style rules).
- `contributing.md` and `create-list.md` — contributor workflows and expectations.
- `media/readme.md` — logo/colors and media usage guidance.
- `.vscode/mcp.json` — IDE metadata; not required to run anything but referenced by some VS Code extensions.

## What to do when modifying content

1. Follow `pull_request_template.md` exactly for checklist items. If an item is required (e.g., `awesome-lint`), run it and fix issues before opening a PR.
2. Place the new entry at the bottom of the appropriate category in `readme.md`.
3. Use title-casing for entry titles and ensure descriptions are concise and factual.
4. Update `media/` only for logo/branding assets; do not alter the official badge images.

## Examples (from this repo)

- Correct entry example:
  - `- [iOS](https://github.com/vsouza/awesome-ios#readme) - Mobile operating system for Apple phones and tablets.`
- Bad PR title examples (to avoid): `Add Awesome Swift`, `update readme.md`, `add swift`.

## Where agents should NOT make decisions

- Do not change policy rules (30-day rule, license recommendations, or PR checklist). These are author-driven and enforced by maintainers.
- Avoid reorganizing categories unless explicitly requested and justified.

---
If you'd like, I can refine wording, add short link-checking scripts, or insert a minimal CI job that runs `awesome-lint` on proposed lists. What would you like me to improve or expand next?

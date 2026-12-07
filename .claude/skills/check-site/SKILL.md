---
name: check-site
description: Build accenture.github.io and verify it still matches its intended structure (navigation, pages, banners, archive notices, frozen post URLs, redirects, footer, brand rules, links, feed) and looks right. Use after any change to content/, layouts/, data/, assets/, static/ or hugo.toml, before committing or opening a PR, when asked to "check", "test" or "verify" the site, or when a change might affect URLs or page structure.
---

# Check the site

The intended structure of the site is written down twice, and they must agree:

- `docs/` (`site-structure.md`, `pages.md`, `design.md`) is the human-readable spec, derived from the 2026 Refresh brief.
- `expected-structure.json` (next to this file) is the machine-readable version that the checker enforces.

## 1. Run the structural checks (always)

```bash
python3 -I .claude/skills/check-site/scripts/check_site.py
```

This builds the site into a temporary directory with the CI flags (`--gc --minify --panicOnWarning`) and checks:

| Area | What must hold |
|---|---|
| build | Hugo builds with no errors and no warnings |
| nav | Every page has the same top navigation: About, Projects, Technology Inclusivity, Archive, Contact, GitHub, in that order. The current item is marked (Archive on every archived page) |
| pages | Each named page exists, with the right `<h1>`, banner, archived notice (yes/no) and required links/text |
| h1 | Every page has exactly one `<h1>` |
| posts | All 24 frozen post URLs exist; each has the archive banner and archived notice; no new posts |
| structure | No page exists outside the intended structure; `/404.html` exists; deleted pages (`/kubernetes`) stay deleted |
| redirects | Old Jekyll URLs redirect to the right new pages; old `?c=` category links are still forwarded |
| footer | Has the brief's text, the GitHub and Contact links, the © line; no social links; no "Proudly published" |
| links | Every internal link, anchor and image resolves (except known pre-existing breakage listed in the JSON) |
| third-party | No analytics, Disqus, jQuery, Bootstrap or script files |
| data | Projects page matches `data/projects.yaml`; inclusivity table matches `data/inclusivity.yaml`; post `authors`/`categories` exist in data; author social links are full URLs |
| brand | Square corners (`border-radius: 0` only), font stack starts with Graphik, brand purple defined, no purple in navigation styles |
| assets | No `Refresh/` originals published or tracked by git; no output file over 2 MB; Hugo version matches in workflow and devcontainer |

Options: `--public DIR` checks an existing build instead of building; `--keep` keeps the temporary build and prints its path.

Exit code 0 means everything passed. `WARN` lines are known, accepted issues and don't fail the run. Report any `FAIL` lines to the user with the fix you made or propose.

## 2. Look at it (after visual or template changes)

```bash
.claude/skills/check-site/scripts/screenshots.sh /tmp/site-shots   # or any output dir
```

This starts a temporary Hugo server and saves desktop (1440 px) and mobile (500 px) screenshots of every page type (about, projects, inclusivity, archive, blog, a post, a post with a table of contents, a category, conferences, authors, contact, 404). Open the PNGs that your change affects and check against `docs/design.md`:

- The banner is the right one for the page, and its baked-in Accenture logo is visible (top-left) and not covered.
- The page title sits below the banner, black on white, left-aligned and lined up with the navigation.
- Purple appears only on the primary button, link underlines and highlights, never in the navigation.
- Nothing overflows horizontally on mobile (the inclusivity table may scroll inside its own box).

Headless Chrome on macOS won't render narrower than about 500 px, so a 390 px screenshot looks clipped even when the layout is fine.

## 3. When the intended structure really changes

If the user deliberately adds, moves or removes a page, changes the navigation, or changes something the brief fixed:

1. Confirm with the user that the change is intended. The brief and the frozen post URLs are commitments.
2. Update `docs/` (the spec) and `expected-structure.json` (the checks) in the same change.
3. If a page moves, add an `aliases:` entry on the destination page and a `redirects` entry in the JSON.
4. Never remove a post URL from the JSON to make the checks pass. Never add a `known_broken_links` entry for breakage you introduced.

Re-run step 1 until it passes.

# CLAUDE.md

Source of https://accenture.github.io/, the public front door to Accenture's GitHub organisation. It's a small static site: about 8 pages plus a frozen blog archive (24 posts, 2016–2022). Owner: Oscar Renalias (Emerging Technology).

## Commands

```bash
hugo server                               # dev server, http://localhost:1313/
hugo --gc --minify --panicOnWarning       # the CI build; must pass with zero warnings
```

Hugo **extended** 0.166.0 (pinned in `.github/workflows/hugo.yml` and `.devcontainer/devcontainer.json`; keep the two in sync). The build has no Ruby, Node or npm. Don't add a JS toolchain or CSS framework.

## Deployment

GitHub Actions (`.github/workflows/hugo.yml`) builds every PR and deploys `master` to Pages. The Pages source must be "GitHub Actions". After each successful deploy the workflow tags the deployed commit `deploy-YYYYMMDD-HHMMSS` (UTC, annotated, created through the API). Don't create or delete `deploy-*` tags by hand. There are no PR preview deployments (considered and dropped in December 2026). `public/` and `resources/_gen/` are build output and are git-ignored.

## Layout

- `hugo.toml`: config, the **top navigation menu** (order is fixed by the brand brief), taxonomy permalinks, RSS at `/feed.xml`.
- `content/`: pages. `content/archive/blog/*.md` are the archived posts.
- `data/`: `projects.yaml` (Projects page), `authors.yaml`, `conferences.yaml`, `categories.yaml` (category slug → display name), `inclusivity.yaml` (guidebook table: category → groups sharing one explanation → terms).
- `layouts/`: Hugo ≥0.146 template structure (`_partials/`, `_shortcodes/`, `_markup/`). Page-specific templates are picked with `layout:` front matter (`projects`, `inclusivity`, `archive`, `conferences`, `authors`, `post`).
- `assets/css/main.css`: the only stylesheet. `assets/images/banners/`: banner images (processed to WebP at build time).
- `static/img/`: post images, author photos, project and conference logos, served as-is.
- `Refresh/`: the 2026 design brief and raw image originals. Git-ignored and excluded from the build. Never commit it or copy its `Images/` originals (7–25 MB) into the site.

## Rules that must not be broken

1. **Post URLs are permanent.** Every post has an explicit `url: /blog/YYYY/MM/DD/<slug>.html` matching the old Jekyll permalink. Never change or remove one; don't add a `[permalinks]` rule for posts.
2. **Moved pages keep redirects.** Old addresses are kept with `aliases:` in front matter: `/blog/` and `/blog/pageN/` → `/archive/blog/`, `/blog/categories/` → `/archive/blog/categories/` (`layouts/alias.html` also forwards the old `?c=<slug>` links), `/conferences/` → `/archive/conferences/`, `/contributors/` → `/archive/authors/`. If you move a page, add an alias.
3. **The blog is an archive.** Don't add posts or rewrite old ones beyond fixing broken markup or links. Everything under `/archive/` and every post shows the archived notice (`archived: true`, set by cascade for posts and categories).
4. **Category slugs must match `data/categories.yaml`.** Old links depend on them (e.g. `hl_fabric`).
5. **Authors** are referenced by `slug` in a post's `authors:` list. Links to an author go to `/archive/authors/#<slug>`. Social links in `authors.yaml` must be full `https://` URLs.

## Brand rules (from the Refresh brief)

- Font: Graphik, falling back to Arial. Semibold (600) for headings, regular for body. Text left-aligned.
- Type scale about 1.5× per step: 16 / 24 / 36 / 54 px; body text 16 px minimum.
- White background, black text. Purple `#A100FF` (white text on it, 5.3:1) only for highlights and the primary `.button`, **never for navigation**.
- Square corners everywhere: buttons, banners, images. No `border-radius`.
- Banners: `about-hero` (About), `archive-banner` (all archive pages and posts), `other-pages-banner` (Projects, Inclusivity, Contact). Pick one with `banner:` front matter. The Accenture logo is part of the banner image, so the header has text navigation only. Don't add a second logo.
- No social media links in the footer. No analytics, comment widgets or third-party scripts.

## Intended structure and checking changes

- `docs/` is the spec for what the site must contain: `site-structure.md` (navigation, URL map, redirects, archive, footer), `pages.md` (each page), `design.md` (brand, banners, layout). It's derived from the Refresh brief, so read it before changing pages, navigation or styling.
- After any change to `content/`, `layouts/`, `data/`, `assets/`, `static/` or `hugo.toml`, use the **check-site** skill (`.claude/skills/check-site/`). Run `python3 -I .claude/skills/check-site/scripts/check_site.py`, and for visual changes also `scripts/screenshots.sh`. It must pass before committing.
- If the intended structure really changes (with the owner's agreement), update `docs/` and `.claude/skills/check-site/expected-structure.json` together. Never edit the JSON just to make a check pass.

## Writing style for site copy

Use the copy supplied by the brand/communications team verbatim. Keep any new microcopy short and plain, and don't introduce marketing language.

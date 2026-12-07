# accenture.github.io: Hugo migration + Refresh

Tracking file for the migration from Jekyll to Hugo and the visual/content refresh
described in `Refresh/Accenture GitHub site refresh_LA10.26.docx`.
Delete this file once the work is merged and live.

**Status legend:** `[ ]` todo · `[~]` in progress · `[x]` done · `[!]` blocked / needs decision

**Where we are:** Phases 0–6 done on branch `hugo-refresh` (changes staged, not committed). Next: review, then Phase 7 cutover by the repo owner.

---

## Decisions

| # | Decision | Status |
|---|---|---|
| D1 | Move from Jekyll to Hugo, built and deployed with GitHub Actions | Decided |
| D2 | Do the migration and the Refresh in one pass; don't port the old Bootstrap 3 design | Decided |
| D3 | Post URLs stay exactly `/blog/YYYY/MM/DD/<slug>.html` (set explicitly per post) | Decided |
| D4 | Work on branch `hugo-refresh`; no commits or pushes without asking | Decided |
| D5 | Font: is a Graphik web font licence available? Shipped with the stack `Graphik, Arial, sans-serif` and no font files (Graphik is used only where it's installed locally) | Open: needs a licence answer |
| D6 | `/kubernetes`: unlisted "stealth" hiring page made for KubeCon in April 2018. It links to an old job ad for Germany/Austria/Switzerland and asks people to email CVs to Oscar and Jan Willies. Not in the brief. **Delete it, with no redirect** (decided 2026-12-07) | Decided |
| D7 | Blog categories: Hugo's built-in category pages at `/archive/blog/categories/<slug>/`. Old `/blog/categories/?c=<slug>` links are forwarded to the matching category page by `layouts/alias.html` | Done (default) |
| D8 | ADOP has been archived since 2020 but is still the About example and a listed project. Kept the brief's copy as written | Open: raise with the brief's author |
| D9 | Projects: renamed to Hyperledger Cacti and Hyperledger Bevel, with new repos and sites; current logos taken from the projects' own repos; AmpliGraph docs link unpinned | Done |
| D10 | Analytics and comments: dead Universal Analytics tag and Disqus dropped, with no replacement | Done |

## Target structure (Hugo)

```
hugo.toml                      # site config, menus (nav order), permalinks, taxonomies, outputs
content/
  _index.md                    # About (home), /
  projects.md                  # /projects/
  inclusivity.md               # /inclusivity/ (alias /inclusivity)
  contact.md                   # /contact/
  archive/_index.md            # /archive/
  archive/blog/_index.md       # /archive/blog/ (paginated, 5 per page)
  archive/blog/<post>.md       # url: /blog/YYYY/MM/DD/<slug>.html
  archive/conferences.md       # /archive/conferences/
  archive/authors.md           # /archive/authors/
data/  authors.yaml  projects.yaml  conferences.yaml  categories.yaml
layouts/  baseof, home, single, list, post, taxonomy/term, partials (header, footer, banner, archive-notice, author-byline)
assets/css/main.css            # one hand-written stylesheet, brand rules from the brief
static/img/...                 # only images still referenced, plus banners
.github/workflows/hugo.yml     # build + deploy to Pages
```

Redirects (Hugo `aliases`): `/blog/`, `/blog/pageN/` (N=2..5), `/blog/categories/`, `/conferences/`,
`/contributors`. (`/kubernetes` is deleted, not redirected; see D6.)

---

## Phase 0: Prep
- [x] Analyse current site, Refresh brief, banners, deployment (legacy Pages build from `master` root)
- [x] Hugo extended already installed: v0.166.0 (pin this in the workflow)
- [x] Create branch `hugo-refresh`
- [x] URL inventory: 24 posts + 11 pages, all checked as 200 on the live site (list in the Notes below). Old pagination is `/blog/page2/` … `/blog/page5/`

## Phase 1: Hugo skeleton
- [x] `hugo.toml`: baseURL, title, timezone, goldmark `unsafe = true` (posts contain raw HTML), highlight config, pagination 5, taxonomies `categories`, RSS published at `/feed.xml`
- [x] Menu in config, in brief order: About, Projects, Technology Inclusivity, Archive, Contact, GitHub (external)
- [x] `.gitignore`: `public/`, `resources/`, `.hugo_build.lock`, `Refresh/`

## Phase 2: Content migration
- [x] Data files: `authors`, `projects`, `conferences`, `categories` → `data/*.yaml`
- [x] Posts (24) → `content/archive/blog/`, with a conversion script (kept in scratchpad, not the repo):
  - [x] explicit `url:` matching the old permalink
  - [x] `categories:` space-separated string → list; `author:` string/list → `authors:` list
  - [x] drop `layout:` and `comments:`
  - [x] `{% highlight x %}…{% endhighlight %}` → fenced code blocks (6 posts)
  - [x] `{{site.baseurl}}` and other Liquid in bodies → plain paths
  - [x] kramdown-only syntax (`{:class=…}`, `{:toc}`, IALs) → remove or convert
- [x] Drafts (4, from 2016–2018, never published): deleted rather than migrated; recoverable from git history
- [x] Post images: `img/posts/`, `img/author/`, `img/project/`, `img/conference/` → `static/img/`
- [x] Compare old and new URL inventories: every old post URL must exist in the new build

## Phase 3: Refresh content (from the brief, section 2)
- [x] About: new hero copy + DevOps paragraph, "Explore our projects" → `/projects/`, new About Accenture block
- [x] Projects: same wording; names and links per D9
- [x] Technology Inclusivity: new copy and table (fixes the copy-pasted "Violence" explanation)
- [x] Archive landing: intro + 3 blocks (Blog, Past conferences, Authors) with buttons
- [x] Blog Archive: title, intro, pagination, category links
- [x] Past Conferences: title + intro
- [x] Authors: title + intro; remove the bad Twitter values (Jorge Hidalgo, Julio Palma Vázquez, Mark Rendell); fix Oscar's LinkedIn URL (`/in/`)
- [x] Contact page
- [x] Archive notice on every archive page and post ("This page is archived… See our Projects.")
- [x] Author links → `/archive/authors/#<slug>`
- [x] Footer: no social links; "Browse more of our work…" line; © year set at build time; no "Proudly published with…" line (decided 2026-12-07)

## Phase 4: Design (brief, sections 3 and 4)
- [x] Banners → `static/img/banners/`, served with `<picture>` lg/sm (logo already in the image; alt text "Accenture")
  - About: `about-hero` · Archive pages: `archive-banner` · Projects/Inclusivity/Contact: `other-pages-banner`
- [x] Header: text navigation only (the banners carry the logo), mobile menu without JS
- [x] Type scale 16/24/36/54, semibold headings, left-aligned; font per D5
- [x] White background, black text, purple `#A100FF` only for highlights and the primary button (not nav); square corners
- [x] Favicon from `Refresh/GitHub avatar.png`
- [x] Code highlighting via Hugo's Chroma (inline styles, no extra CSS)
- [x] No jQuery, no Bootstrap, no external scripts

## Phase 5: Build, deploy, dev tooling
- [x] `.github/workflows/hugo.yml`: pinned Hugo version, `hugo --minify`, upload-pages-artifact, deploy-pages
- [x] Devcontainer: replace the Jekyll image with one that has Hugo extended; update `.vscode/tasks.json` (`hugo server -D`)
- [x] Remove Jekyll files: `_config.yml`, `_layouts`, `_includes`, `_sass`, `_posts`, `_drafts`, `_data`, `css/`, `fonts/`, `js/`, `feed.xml`, `blog/`, root `*.md` pages, `kubernetes.md` + `_layouts/kubernetes.html` + `img/kubecon/`, unused hero images
- [x] README: rewrite for Hugo (run locally, add a project, fix an author, archive policy)
- [x] `CLAUDE.md`: purpose, commands, structure, fixed rules (URLs, redirects, no raw images, brand rules), content workflow

## Phase 6: Verification
- [x] `hugo` builds with no errors or warnings (`--printPathWarnings`, `--panicOnWarning`)
- [x] URL parity: all old URLs resolve, either to the page itself or through an alias
- [x] Internal link and image check over `public/` (no 404s)
- [x] Visual check of each page type at desktop and mobile widths (About, Projects, Inclusivity, Archive, Blog list, a post with code, Conferences, Authors, Contact, a category page)
- [x] RSS validates and lists posts
- [x] Accessibility basics: alt text, heading order, contrast, keyboard nav

## Phase 7: Cutover (needs the repo owner; not done by Claude)
- [ ] Review the branch; commit and open a PR (only when asked)
- [ ] Repo Settings → Pages → Source: **GitHub Actions** (switch at merge time; until then the legacy build keeps serving `master`)
- [ ] Merge, watch the workflow, smoke-test the live site, and check that a `deploy-*` tag was created (if an org/repo tag ruleset blocks it, allow GitHub Actions to create `deploy-*` tags)
- [ ] Update the GitHub org avatar with `Refresh/GitHub avatar.png` (org settings)
- [ ] Delete `PLAN.md` and decide what to do with `Refresh/` (keep it out of git)

---

## Notes / log
- 2026-12-07: Plan written. Facts found during analysis: Pages uses the legacy build from `master` at the repo root; the old theme's LESS sources are not in the repo; ADOP has been archived since Dec 2020; Cactus is now `hyperledger-cacti/cacti` and BAF is now `hyperledger-bevel/bevel`; all 26 post authors exist in `authors.yml`.
- 2026-12-07: Phases 1–6 done. Build passes with `--panicOnWarning`. All 24 post URLs and every old page URL resolve, either directly or through an alias (`/kubernetes` is deleted on purpose and now shows the 404 page). Internal link check: only off-repo Pages sites remain (`/reactive-interaction-gateway/` and `/adop-docker-compose/` are live; the `/kx.as.code/` docs site has been taken down and was already dead before the migration).
- Extras done along the way: 404 page; keyboard-accessible mobile menu; one H1 per post (duplicate title headings removed, `#` section headings demoted); fixed 2 broken relative links in posts; "Behavorial" → "Behavior-Driven Development"; the Inclusivity "Contact us" goes to the guidebook feedback email (as in the brief's site flow).
- Open items for the owner: D5 font licence; D8 ADOP; confirm `Technology_ProjectElevate@accenture.com` is still monitored; confirm Oscar's LinkedIn URL (`/in/oscarrenalias/`); `LICENSE` file just says "tbd"; the kx.as.code post links to a dead docs site.
- 2026-12-07: Added `docs/` (spec derived from the brief) and the `check-site` skill (`.claude/skills/check-site/`). The checker builds the site and checks it against `expected-structure.json`; it was tested by breaking the site 8 different ways, and all 8 were caught. Running it found and fixed 2 bugs: a second H1 in the hiera post (underline-style heading) and category pages not highlighting Archive in the nav. kx.as.code links are kept as known warnings, because that repo is now private.
- 2026-12-07: PR preview deployments were considered (they'd need publishing from a `gh-pages` branch and would make previews public) and dropped by the owner. Added deployment tagging instead: the deploy job creates an annotated `deploy-YYYYMMDD-HHMMSS` tag on the deployed commit through the GitHub API (needs `contents: write`); the tag message includes the PR number and the run URL. Checked with actionlint; the PR lookup was tested against real commits.

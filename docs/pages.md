# Pages

Page by page: what each page is for, what it contains, and where its content lives. The copy itself is the brief's, used word for word, and lives in the files named here. These docs don't repeat it.

Banner names refer to the image sets in [design.md](design.md#banners).

---

## About: `/`

- **Banner:** `about-hero`
- **Content:** `content/_index.md`
- **Template:** `layouts/home.html`

Sections, in order:

1. **Hero heading:** "We believe in the power of open source" (the page's `<h1>`).
2. **Hero text:** two paragraphs: the open source commitment, then the Accenture DevOps Platform as an example.
3. **Primary button:** "Explore our projects" → `/projects/`. This replaces the old "Read our blog" button. It's set in front matter (`button:`) and placed with the `{{< button >}}` shortcode.
4. **About Accenture:** an `<h2>` and the company description from the brief (approximately 814,000 people; revenue of about $74 billion in fiscal 2026), ending with a link to accenture.com.

> **Open point:** the Accenture DevOps Platform (ADOP) repository has been archived on GitHub since December 2020. It's still the brief's example and still a featured project. Raise this with the brief's author.

---

## Projects: `/projects/`

- **Banner:** `other-pages-banner`
- **Content:** `content/projects.md` (title), `data/projects.yaml` (the list)
- **Template:** `layouts/projects.html`

A grid of project cards in the order listed in the data file. Each card has a logo, name, one-line description, a **GitHub repository** link and, if there is one, a **Website** link.

The brief asks for no wording changes, but for a check that the five projects and their names and logos are current. Result of that check (December 2026):

| Project | Status |
|---|---|
| Reactive Interaction Gateway | Active; unchanged |
| AmpliGraph | Active; docs link no longer pinned to the old 1.0.3 docs |
| Accenture DevOps Platform | Repository archived since 2020 (see the open point above) |
| Hyperledger Cacti | Renamed from Hyperledger *Cactus*; new repo, site and logo |
| Hyperledger Bevel | Renamed from *Blockchain Automation Framework*; new repo, docs and logo |

---

## Technology Inclusivity: `/inclusivity/`

- **Banner:** `other-pages-banner`
- **Content:** `content/inclusivity.md` (title and intro), `data/inclusivity.yaml` (the table)
- **Template:** `layouts/inclusivity.html`

1. **Title:** "Technology Inclusivity Language Guidebook" (the menu label stays "Technology Inclusivity").
2. **Intro:** three paragraphs from the brief.
3. **Table** with four columns: Category · Non-inclusive term · Replacement · Explanation. Categories: Race, Ethnicity & National Origin; Gender & Sexuality; Ability Status & (Dis)abilities; Violence. Terms that share an explanation are grouped, and the template merges their cells. Replacements are separated with " · ". On narrow screens the table scrolls sideways inside its own box.
4. **Closing paragraph:** the guidebook is a living document. "Contact us" links to the guidebook team's feedback address (`feedbackEmail` in front matter), as the brief's site flow says.

> **Open point:** confirm that `Technology_ProjectElevate@accenture.com` (from the previous version of the page) is still monitored.

---

## Archive: `/archive/`

- **Banner:** `archive-banner`
- **Archived notice:** no (the intro already explains the archive)
- **Content:** `content/archive/_index.md`
- **Template:** `layouts/archive.html`

1. **Title:** "Archive"
2. **Intro:** "The content in these pages reflects Accenture's open source activity and the technology landscape at the time it was published."
3. **Three blocks**, each with a heading, a sentence and a primary button. They're defined in front matter under `blocks:`.

| Block | Button | Goes to |
|---|---|---|
| Blog (2016–2022) | Browse the blog archive | `/archive/blog/` |
| Past conferences | View past conferences | `/archive/conferences/` |
| Authors | Meet the authors | `/archive/authors/` |

---

## Blog Archive: `/archive/blog/`

- **Banner:** `archive-banner`
- **Archived notice:** yes
- **Content:** `content/archive/blog/_index.md`; posts are `content/archive/blog/*.md`
- **Template:** `layouts/section.html`

1. **Title:** "Blog Archive" (was "Blog").
2. **Intro:** "An archive of posts from Accenture's open source community, published between 2016 and 2022. The posts are no longer updated."
3. **Categories:** every category that has posts, with a post count. Each links to its category page.
4. **Post list:** newest first, 5 per page. Each entry shows the date, title, authors (photo and name, linked to their entry on the Authors page) and categories.
5. **Pagination:** "Newer posts · Page X of Y · Older posts".

### Blog posts: `/blog/YYYY/MM/DD/<slug>.html`

- **Banner:** `archive-banner`
- **Archived notice:** yes
- **Template:** `layouts/post.html`

Date, title, authors, categories, then the post body, then links to the newer and older posts.

- Each post's address is fixed by `url:` in its front matter and must not change.
- The post title is the page's only `<h1>`. Older posts that used `#` headings for sections have them shown one level lower.
- Comments (Disqus) were removed.

The brief doesn't say which banner posts get. They use the archive banner, as part of the archive.

### Category pages: `/archive/blog/categories/` and `/archive/blog/categories/<slug>/`

- **Banner:** `archive-banner`
- **Archived notice:** yes
- **Templates:** `layouts/taxonomy.html`, `layouts/term.html`

These pages list the categories, then the posts in the chosen category. Category display names come from `data/categories.yaml`.

---

## Past Conferences: `/archive/conferences/`

- **Banner:** `archive-banner`
- **Archived notice:** yes
- **Content:** `content/archive/conferences.md`, `data/conferences.yaml`
- **Template:** `layouts/conferences.html`

1. **Title:** "Past Conferences" (was "Conferences").
2. **Intro:** "A record of conferences and events Accenture has taken part in between 2016 and 2022. Details are no longer updated."
3. **One entry per event:** logo, name (linked to the event site if there is one), location, date, tagline and video link where known.

---

## Authors: `/archive/authors/`

- **Banner:** `archive-banner`
- **Archived notice:** yes
- **Content:** `content/archive/authors.md`, `data/authors.yaml`
- **Template:** `layouts/authors.html`

1. **Title:** "Authors" (was "Contributors").
2. **Intro:** "The engineers who wrote for the Accenture open source blog. Roles and details are shown as of the time of writing."
3. **One entry per author:** photo, name, bio, profile links (GitHub, LinkedIn, X/Twitter, Facebook, where present), and their posts. Each entry has the anchor `#<slug>`, which posts link to.

Data fixes the brief asked for, all done:

- The Twitter/X links for Jorge Hidalgo, Julio Palma Vázquez and Mark Rendell were bare handles that pointed back to accenture.github.io. They're removed.
- Oscar Renalias's LinkedIn link pointed to an error page. It's corrected to `https://www.linkedin.com/in/oscarrenalias/` (to be confirmed by Oscar).
- Links from posts to author bios point to `/archive/authors/#<slug>`.

---

## Contact: `/contact/`

- **Banner:** `other-pages-banner`
- **Content:** `content/contact.md`

1. **Title:** "Contact"
2. **Intro:** "Questions about Accenture's open source work? Start here."
3. **Main contact:** Oscar Renalias, Senior Technology Architect, Emerging Technology, with an email link.
4. **Questions about a project:** open an issue in that project's GitHub repository; links to the Projects page.

---

## Not found: `/404.html`

There's no banner. The page has a short message and links to the home page, Projects and Archive. The brief doesn't mention it; it was added because GitHub Pages needs one for unknown addresses, including the deleted `/kubernetes`.

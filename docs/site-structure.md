# Site structure

## Purpose

accenture.github.io is the front door to Accenture's open source work on GitHub. It leads with current work (About, Projects, Technology Inclusivity) and keeps older material (blog, conferences, authors) in a clearly labelled archive. Contact and GitHub end the visitor's journey.

## Site flow

Visitors move through the navigation in this order. The first three items are current content, Archive holds everything older, and Contact and GitHub close the journey.

| # | Page | Address | What the visitor gets | Leads to |
|---|---|---|---|---|
| 1 | About | `/` | Open source commitment, a DevOps example, a short company description | Projects (button), GitHub, Archive, Contact, accenture.com |
| 2 | Projects | `/projects/` | Current open source projects | Each project's GitHub repository |
| 3 | Technology Inclusivity | `/inclusivity/` | Inclusive language guidebook | Feedback email for the guidebook team |
| 4 | Archive | `/archive/` | Older content, clearly labelled as no longer updated | Blog, Past conferences, Authors, Projects |
| 4a | Blog | `/archive/blog/` | Posts from 2016 to 2022, with pagination and categories | Individual posts at `/blog/YYYY/MM/DD/…` |
| 4b | Past conferences | `/archive/conferences/` | Events Accenture has taken part in | External event sites |
| 4c | Authors | `/archive/authors/` | Bios of the people who wrote the posts | Their posts, GitHub and social profiles |
| 5 | Contact | `/contact/` | Main contact, where to send project questions | Contact email, project repos |
| 6 | GitHub | github.com/accenture | Accenture's code on GitHub (external link) | Accenture GitHub |

## Navigation

The top navigation, in this exact order:

**About · Projects · Technology Inclusivity · Archive · Contact · GitHub**

- Blog, Past conferences and Authors are **not** in the top navigation. They are reached from the Archive page.
- GitHub is an external link to `https://github.com/accenture`.
- The current section is shown in bold with a black underline. Purple is never used in the navigation (see [design.md](design.md)).
- Archive pages, blog posts and category pages highlight **Archive**.
- The navigation is defined in `hugo.toml` under `[menus]`.

## URL map

| URL | Page | Notes |
|---|---|---|
| `/` | About | |
| `/projects/` | Projects | |
| `/inclusivity/` | Technology Inclusivity | The old `/inclusivity` (no slash) forwards here automatically on GitHub Pages |
| `/archive/` | Archive landing | |
| `/archive/blog/` | Blog Archive | 5 posts per page; later pages at `/archive/blog/page/N/` |
| `/archive/blog/categories/` | All categories | |
| `/archive/blog/categories/<slug>/` | Posts in one category | Slugs come from `data/categories.yaml` and match the old site |
| `/blog/YYYY/MM/DD/<slug>.html` | Individual posts | **Permanent.** These are the original addresses and must never change |
| `/archive/conferences/` | Past Conferences | |
| `/archive/authors/` | Authors | Each author has an anchor: `/archive/authors/#<slug>` |
| `/contact/` | Contact | |
| `/feed.xml` | RSS feed of the archived posts | Address kept from the old site |
| `/404.html` | Not-found page | Served by GitHub Pages for any unknown address |

Posts keep their old `/blog/…` addresses even though the blog listing moved to `/archive/blog/`. Inbound links from search engines and other sites keep working.

## Redirects from the old site

| Old address | Now goes to |
|---|---|
| `/blog/`, `/blog/page2/` … `/blog/page5/` | `/archive/blog/` |
| `/blog/categories/` | `/archive/blog/categories/` |
| `/blog/categories/?c=<slug>` | `/archive/blog/categories/<slug>/` |
| `/conferences/` | `/archive/conferences/` |
| `/contributors` | `/archive/authors/` |

Redirects are Hugo `aliases:` in the destination page's front matter. The `?c=` forwarding lives in `layouts/alias.html`.

## Removed

| Old address | Why |
|---|---|
| `/kubernetes` | An unlisted 2018 KubeCon hiring page with an expired job link. Not in the brief; deleted by the site owner's decision (December 2026). No redirect. |

## The archive

- Everything under `/archive/` except the landing page, every blog post and every category page shows this notice at the top:

  > This page is archived and is no longer updated. Looking for current work? See our Projects.

- The blog is frozen: no new posts, and no edits to old posts beyond fixing broken markup or links.
- Author details are shown as they were at the time of writing.

## Footer

On every page:

- "Browse more of our work or follow along on **GitHub**. Questions? **Get in touch**." (links: github.com/accenture, `/contact/`)
- "© *year* Accenture. All Rights Reserved."

Social media logos and links were removed, as the brief asks. The brief's "Proudly published with Jekyll" line is **also removed**: the site no longer runs on Jekyll, and the owner decided not to name the generator at all.

# accenture.github.io

Source for [accenture.github.io](https://accenture.github.io/), the front door to Accenture's open source work on GitHub.

The site is built with [Hugo](https://gohugo.io/) (extended edition) and deployed to GitHub Pages by GitHub Actions on every push to `master`.

## Run it locally

Install Hugo extended, version 0.166.0 or later (`brew install hugo` on macOS, or see the [Hugo install guide](https://gohugo.io/installation/)), then:

```bash
hugo server          # live preview at http://localhost:1313/
hugo --gc --minify   # production build into ./public
```

No Ruby, Node or other tooling is needed. The repo also includes a dev container (`.devcontainer/`) for Codespaces or VS Code with Hugo preinstalled.

## How the site is organised

| Page | URL | Where to edit |
|---|---|---|
| About (home) | `/` | `content/_index.md` |
| Projects | `/projects/` | `data/projects.yaml` (the list), `content/projects.md` (title, intro) |
| Technology Inclusivity | `/inclusivity/` | `content/inclusivity.md` (intro), `data/inclusivity.yaml` (table) |
| Archive landing | `/archive/` | `content/archive/_index.md` |
| Blog archive | `/archive/blog/` | `content/archive/blog/` (one file per post) |
| Past conferences | `/archive/conferences/` | `data/conferences.yaml` |
| Authors | `/archive/authors/` | `data/authors.yaml` |
| Contact | `/contact/` | `content/contact.md` |

The top navigation is defined in `hugo.toml` (`[menus]`). Templates live in `layouts/`, the stylesheet is `assets/css/main.css`, and the banner images are in `assets/images/banners/`.

## Common changes

### Add or update a featured project

Edit `data/projects.yaml`. Each entry has a `title`, a one-line `description`, a `logo` (put the file in `static/img/project/`), a `github` repository URL and, optionally, a `website`. Projects appear in the order they are listed.

### Fix an author's details

Edit the author's entry in `data/authors.yaml`. Social links must be full URLs (`https://...`). A bare handle will be treated as a path on this site.

### The blog is an archive

The blog (2016–2022) is no longer updated, and every archived page shows a notice saying so. **Do not change the URL of an existing post.** Each post's `url:` front matter keeps its original address (`/blog/YYYY/MM/DD/<slug>.html`) so that inbound links keep working.

## Deployment

`.github/workflows/hugo.yml` builds the site on every pull request and on pushes to `master`, and deploys `master` to GitHub Pages. It also rebuilds every 1 January so the footer year stays current. The repository's Pages source must be set to **GitHub Actions** (Settings → Pages).

Every successful live deployment is tagged on the deployed commit as `deploy-YYYYMMDD-HHMMSS` (UTC). The tag message records the PR (if any) and a link to the workflow run. To see what's live and what was live before:

```bash
git fetch --tags
git tag --list 'deploy-*' --sort=-creatordate | head   # newest first
git show deploy-20261207-153012                         # details of one deployment
```

To roll back, revert the bad change on `master` (preferred). For an emergency, open an earlier deployment's workflow run (linked in its tag message) and choose **Re-run all jobs**: that redeploys that run's commit and tags it again.

Old addresses from the previous Jekyll site (`/blog/`, `/conferences/`, `/contributors`, `/blog/categories/`) redirect to their new locations through Hugo `aliases` in the front matter of the destination pages.

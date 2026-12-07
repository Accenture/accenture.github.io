# Design

From section 4 of the brief ("Quick brand guidance"), the banner set (section 3 and `Refresh/Banners preview.pdf`) and the wireframes in that PDF. The rules are applied in `assets/css/main.css`.

## Brand rules

### Typography

- **Font:** Graphik, with Arial as the fallback (`--font: Graphik, Arial, Helvetica, sans-serif`).
- **Weights:** semibold (600) for headlines, subheadings and section headings; regular for body text, captions and footnotes.
- **Alignment:** all text is left-aligned.
- **Scale:** each heading level is about 1.5× the one below.

| Element | Size |
|---|---|
| Body text | 16 px (1 rem) minimum |
| `h3`, card titles, post titles in lists | 24 px |
| `h2`; also `h1` on screens under 640 px and on posts | 36 px |
| `h1` page titles on screens 640 px and wider | 54 px |

> **Open point:** Graphik is a licensed font. No font files are shipped, so visitors see Arial unless Graphik is installed on their machine. To use Graphik for everyone, get the licensed web font files from Accenture brand and add them with `@font-face`.

### Colour

| Role | Value |
|---|---|
| Background | White `#fff` |
| Text | Black `#000` |
| Brand purple | `#A100FF`. Only for highlights (link underlines, the archived-notice bar, focus outlines) and the primary button |
| Primary button | Purple background, white text (5.3:1 contrast), darker purple `#7500C0` on hover |
| Secondary text | Grey `#555` (7.4:1 contrast) for dates and other metadata |

**Purple is never used for navigation.** The navigation is black on white, and the current page is shown with bold text and a black underline.

### Shape

Square corners on buttons, banners, images, tags and boxes. The stylesheet uses no `border-radius` other than 0.

## Banners

Each banner comes in two sizes: **lg** for desktop and wide screens, **sm** for phones and narrow screens. **The Accenture logo is part of the image** (top-left). The site header therefore has text navigation only and doesn't repeat the logo.

| Banner | Photo | Files (`assets/images/banners/`) | Size (lg / sm) | Used on |
|---|---|---|---|---|
| `about-hero` | Anemone | `about-hero-lg.jpg`, `about-hero-sm.jpg` | 2400×1000 / 900×700 | About |
| `archive-banner` | Archi (upper crop) | `archive-banner-lg.jpg`, `archive-banner-sm.jpg` | 2400×600 / 900×400 | Archive landing, Blog Archive, posts, categories, Past Conferences, Authors |
| `other-pages-banner` | People | `other-pages-banner-lg.jpg`, `other-pages-banner-sm.jpg` | 2400×600 / 900×400 | Projects, Technology Inclusivity, Contact |

- Pages choose a banner with `banner:` front matter.
- At build time Hugo makes WebP versions (1200, 1600 and 2400 px wide for lg; 900 px for sm). The browser picks lg from 640 px wide.
- On very wide screens banner height is capped (560 px for About, 360 px for the others). The image is cropped from the top-left so the logo always stays visible.
- The original photos (`Refresh/Banner files/Images/`, 7–25 MB each) are source material only. They're never committed or published.

## Layout (from the wireframes)

1. Text navigation bar across the top.
2. Full-width banner directly below it.
3. Page title below the banner, black on white, left-aligned with the navigation. Titles are never placed over the image.
4. Content in a readable column (about 46 rem wide), left-aligned. Grids (project cards, archive blocks) and the inclusivity table use the full content width (72 rem).
5. Footer with a thin top rule.

On phones, the navigation collapses behind a "Menu" button. This works without JavaScript and with the keyboard.

## Other images

| Image | Location | Notes |
|---|---|---|
| Favicon, Apple touch icon | `static/favicon-32.png`, `static/apple-touch-icon.png` | Made from `Refresh/GitHub avatar.png` (the purple ">" mark) |
| GitHub organisation avatar | Set in GitHub org settings, not in this repo | Use `Refresh/GitHub avatar.png` (500×500) |
| Project logos | `static/img/project/` | Shown up to 5 rem tall |
| Author photos | `static/img/author/` | Shown square: 40 px in bylines, 120 px on the Authors page |
| Post images | `static/img/posts/<post>/` | Centred within the post column |

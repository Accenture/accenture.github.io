# Site documentation

What accenture.github.io is meant to look like and contain. The source is the design brief *Accenture GitHub site refresh* (LA, October 2026), kept with its banner files in the git-ignored `Refresh/` folder. Where the built site departs from the brief, or covers something the brief leaves open, these docs say so and give the reason.

| Document | Covers |
|---|---|
| [site-structure.md](site-structure.md) | Site flow, navigation, URL map, redirects, the archive, footer |
| [pages.md](pages.md) | Page by page: purpose, banner, sections, where the content lives |
| [design.md](design.md) | Brand rules, banners and images, layout |

## Keeping the site and the spec in line

The rules in these docs are also written as machine-checkable expectations in `.claude/skills/check-site/expected-structure.json`. To check the site against them, run:

```bash
python3 -I .claude/skills/check-site/scripts/check_site.py
```

If the intended structure changes, update these docs and the JSON file in the same change. For how to build and edit the site, see the [README](../README.md).

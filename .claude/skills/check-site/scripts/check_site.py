#!/usr/bin/env python3
"""Build accenture.github.io and check it against the intended structure.

Usage (from anywhere):
    python3 -I .claude/skills/check-site/scripts/check_site.py [--public DIR] [--keep]

  --public DIR  check an existing build in DIR instead of building (skips the build step)
  --keep        keep the temporary build directory and print its path

The intended structure is in ../expected-structure.json (human-readable: docs/).
Exits 0 when every check passes, 1 when any check fails. Warnings never fail the run.
Standard library only.
"""
import argparse, glob, json, os, re, shutil, subprocess, sys, tempfile, urllib.parse
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
REPO = Path(__file__).resolve().parents[4]
BASE = "https://accenture.github.io"

failures, warnings = [], []
def fail(check, msg): failures.append(f"[{check}] {msg}")
def warn(check, msg): warnings.append(f"[{check}] {msg}")


# ---------------------------------------------------------------- HTML parsing
class Page(HTMLParser):
    """Collects what the checks need from one HTML file."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.h1 = []; self._in_h1 = 0; self._h1buf = ""
        self.nav = []; self._nav_depth = 0; self._in_a = None
        self.banners = []; self.archived_notice = False; self.is_alias = False
        self.refs = []; self.ids = set(); self.scripts = []
        self.footer_text = ""; self.footer_links = []; self._footer = 0
        self.text = []
        self.tbody_rows = 0; self._tbody = 0
        self.cards = []  # projects: list of lists of hrefs

    def handle_starttag(self, tag, attrs):
        a = dict(attrs); cls = (a.get("class") or "").split()
        if "id" in a: self.ids.add(a["id"])
        if tag == "meta" and (a.get("http-equiv") or "").lower() == "refresh": self.is_alias = True
        if tag == "h1": self._in_h1 += 1; self._h1buf = ""
        if tag == "nav" and a.get("aria-label") == "Main": self._nav_depth = 1
        elif tag == "nav" and self._nav_depth: self._nav_depth += 1
        if tag == "a":
            self._in_a = {"href": a.get("href", ""), "text": "", "current": a.get("aria-current") == "page"}
            if self._footer: self.footer_links.append(a.get("href", ""))
            if self.cards and self._card_open: self.cards[-1].append(a.get("href", ""))
        if tag == "div" and "banner" in cls:
            self.banners += [c[len("banner-"):] for c in cls if c.startswith("banner-")]
        if "archived-notice" in cls: self.archived_notice = True
        if tag == "footer": self._footer += 1
        if tag == "tbody": self._tbody += 1
        if tag == "tr" and self._tbody: self.tbody_rows += 1
        if tag == "li" and "card" in cls: self.cards.append([]); self._card_open = True
        if tag == "script":
            self.scripts.append(a.get("src", ""))
        for k in ("href", "src"):
            if a.get(k): self.refs.append(a[k])
        srcset = a.get("srcset") or ""
        if srcset:
            self.refs += re.findall(r"(\S+)\s+\d+w", srcset) or [srcset.split()[0]]

    _card_open = False

    def handle_endtag(self, tag):
        if tag == "h1" and self._in_h1:
            self._in_h1 -= 1; self.h1.append(re.sub(r"\s+", " ", self._h1buf).strip())
        if tag == "nav" and self._nav_depth: self._nav_depth -= 1
        if tag == "a" and self._in_a is not None:
            if self._nav_depth:
                self.nav.append({"label": self._in_a["text"].strip(), "href": self._in_a["href"], "current": self._in_a["current"]})
            self._in_a = None
        if tag == "footer": self._footer -= 1
        if tag == "tbody": self._tbody -= 1
        if tag == "li" and self._card_open: self._card_open = False

    def handle_data(self, data):
        if self._in_h1: self._h1buf += data
        if self._in_a is not None: self._in_a["text"] += data
        if self._footer: self.footer_text += data
        self.text.append(data)


def url_to_file(public, url):
    path = urllib.parse.unquote(url.split("#")[0].split("?")[0])
    full = public / path.lstrip("/")
    if path.endswith("/"): return full / "index.html"
    if full.is_file(): return full
    if (full / "index.html").is_file(): return full / "index.html"
    if Path(str(full) + ".html").is_file(): return Path(str(full) + ".html")
    return full


def file_to_url(public, f):
    rel = "/" + str(f.relative_to(public)).replace(os.sep, "/")
    return rel[: -len("index.html")] if rel.endswith("/index.html") or rel == "/index.html" else rel


def norm_href(h):
    if h.startswith(BASE): h = h[len(BASE):] or "/"
    return h


# ---------------------------------------------------------------- build
def build(dest):
    if not shutil.which("hugo"):
        sys.exit("hugo not found on PATH: install Hugo extended (see README.md)")
    cmd = ["hugo", "--gc", "--minify", "--panicOnWarning", "--source", str(REPO),
           "--destination", str(dest), "--baseURL", BASE + "/"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = (r.stdout + r.stderr).strip()
    if r.returncode != 0:
        fail("build", "hugo build failed:\n" + out)
        return False
    for line in out.splitlines():
        if "WARN" in line: fail("build", line)
    return True


# ---------------------------------------------------------------- checks
def check_output(public, m):
    pages = {}
    for f in public.rglob("*.html"):
        p = Page(); p.feed(f.read_text(encoding="utf-8")); pages[file_to_url(public, f)] = p
    real = {u: p for u, p in pages.items() if not p.is_alias and u != "/404.html"}

    # Navigation: identical on every page, in the brief's order.
    want_nav = m["nav"]
    for u, p in real.items():
        got = [{"label": n["label"], "href": norm_href(n["href"])} for n in p.nav]
        if got != want_nav:
            fail("nav", f"{u}: navigation is {[n['label'] for n in got]} -> expected {[n['label'] for n in want_nav]} (labels, order and links must match)")
            break

    # The current section is marked in the navigation: Archive for every archived page.
    for u, p in real.items():
        current = [n["label"] for n in p.nav if n.get("current")]
        spec = next((s for s in m["pages"] if s["url"] == u), None)
        expect = None
        if p.archived_notice or u == "/archive/": expect = ["Archive"]
        elif spec: expect = [n["label"] for n in m["nav"] if n["href"] == u]
        if expect is not None and current != expect:
            fail("nav", f"{u}: current navigation item is {current or 'none'}, expected {expect}")

    # Every real page: exactly one <h1>, and no forbidden third-party code.
    for u, p in real.items():
        if len(p.h1) != 1: fail("h1", f"{u}: has {len(p.h1)} <h1> elements (expected exactly 1)")
    # Checked against loaded URLs (href/src), not page text: archived posts may mention these names.
    for u, p in pages.items():
        for r in p.refs:
            for bad in m["forbidden_in_html"]:
                if bad in r.lower(): fail("third-party", f"{u}: loads or links {r} ('{bad}' is not allowed)")
        for s in p.scripts:
            if s: fail("third-party", f"{u}: loads script file {s} (the site uses no script files)")

    # Named pages.
    for spec in m["pages"]:
        u = spec["url"]; p = real.get(u)
        if p is None: fail("pages", f"{u}: missing from the build"); continue
        if p.h1 and p.h1[0] != spec["h1"]: fail("pages", f"{u}: <h1> is '{p.h1[0]}', expected '{spec['h1']}'")
        if p.banners != [spec["banner"]]: fail("banner", f"{u}: banner is {p.banners or 'none'}, expected {spec['banner']}")
        if p.archived_notice != spec["archived"]:
            fail("archived", f"{u}: archived notice {'present' if p.archived_notice else 'missing'}, expected {'present' if spec['archived'] else 'absent'}")
        hrefs = {norm_href(r) for r in p.refs}
        for link in spec.get("must_link", []):
            if link not in hrefs: fail("pages", f"{u}: no link to {link}")
        text = " ".join(p.text)
        for t in spec.get("must_contain", []):
            if t not in text: fail("pages", f"{u}: missing text '{t}'")

    # Posts: frozen URL list, archive banner + notice, bylines that resolve.
    authors_ids = real.get("/archive/authors/", Page()).ids
    want_posts = set(m["posts"]["urls"])
    for u in sorted(want_posts):
        p = real.get(u)
        if p is None: fail("posts", f"{u}: post URL no longer exists (post URLs are permanent)"); continue
        if p.banners != [m["posts"]["banner"]]: fail("banner", f"{u}: banner is {p.banners or 'none'}, expected {m['posts']['banner']}")
        if not p.archived_notice: fail("archived", f"{u}: archived notice missing")
        for r in p.refs:
            r = norm_href(r)
            if r.startswith("/archive/authors/#") and r.split("#", 1)[1] not in authors_ids:
                fail("authors", f"{u}: byline links to {r}, which has no matching entry on /archive/authors/")

    # Generated archive pages (categories, pagination) are archived too.
    for u, p in real.items():
        if any(u.startswith(px) for px in m["generated_page_prefixes"]):
            if p.banners != ["archive-banner"]: fail("banner", f"{u}: banner is {p.banners or 'none'}, expected archive-banner")
            if not p.archived_notice: fail("archived", f"{u}: archived notice missing")

    # Nothing outside the intended structure.
    known = {s["url"] for s in m["pages"]} | want_posts | {"/404.html"}
    for u in sorted(real):
        if u in known or any(u.startswith(px) for px in m["generated_page_prefixes"]): continue
        if re.match(r"^/blog/\d{4}/\d{2}/\d{2}/", u):
            fail("posts", f"{u}: new post. The blog is a frozen archive; adding posts changes the intended structure (update docs/ and expected-structure.json if this is deliberate)")
        else:
            fail("structure", f"{u}: page not in the intended structure (update docs/ and expected-structure.json if this is deliberate)")

    # Redirects from the old Jekyll URLs.
    for old, new in m["redirects"].items():
        f = url_to_file(public, old)
        if not f.is_file(): fail("redirects", f"{old}: missing (should redirect to {new})"); continue
        html = f.read_text(encoding="utf-8")
        mt = re.search(r'http-equiv="?refresh"?\s+content="?0;\s*url=([^">\s]+)', html, re.I)
        if not mt or norm_href(mt.group(1)) != new:
            fail("redirects", f"{old}: redirects to {mt.group(1) if mt else 'nothing'}, expected {new}")
    if "/blog/categories/" in m["redirects"] and url_to_file(public, "/blog/categories/").is_file():
        html = url_to_file(public, "/blog/categories/").read_text(encoding="utf-8")
        if "URLSearchParams" not in html:
            fail("redirects", "/blog/categories/: no longer forwards old ?c=<slug> links to category pages (layouts/alias.html)")
    for gone in m["removed"]:
        if url_to_file(public, gone).is_file(): fail("removed", f"{gone}: exists, but was deliberately deleted")
    if not (public / "404.html").is_file(): fail("structure", "/404.html missing")

    # Footer.
    fm = m["footer"]
    for u, p in real.items():
        ft = re.sub(r"\s+", " ", p.footer_text)
        links = {norm_href(h) for h in p.footer_links}
        probs = [f"missing '{t}'" for t in fm["must_contain"] if t not in ft]
        probs += [f"no link to {l}" for l in fm["must_link"] if l not in links]
        probs += [f"contains '{t}'" for t in fm["must_not_contain"] if t.lower() in (ft + " ".join(links)).lower()]
        if probs: fail("footer", f"{u}: " + "; ".join(probs)); break

    # Internal links and images.
    allowed = tuple(m["same_domain_other_repos"])
    broken = set()
    for u, p in pages.items():
        src_file = url_to_file(public, u)
        for r in p.refs:
            r = norm_href(r)
            if r.startswith(("http://", "https://", "//", "mailto:", "#", "data:", "javascript:")): continue
            if r.startswith(allowed): continue
            target = r if r.startswith("/") else "/" + os.path.normpath(os.path.join(os.path.dirname(str(src_file.relative_to(public))), r))
            t = url_to_file(public, target)
            if not t.exists(): broken.add((u, r))
            elif "#" in r and t.suffix == ".html" and r.split("#", 1)[1]:
                frag = urllib.parse.unquote(r.split("#", 1)[1])
                tp = pages.get(file_to_url(public, t))
                if tp and frag not in tp.ids: broken.add((u, r))
    known = m.get("known_broken_links", {})
    for u, r in sorted(broken):
        entry = known.get(u)
        if isinstance(entry, dict) and r in entry.get("links", []):
            warn("links", f"{u}: known broken link {r} ({entry.get('reason', 'see expected-structure.json')})")
        else:
            fail("links", f"{u}: broken link or image {r}")

    # Projects page matches data/projects.yaml; inclusivity table matches data/inclusivity.yaml.
    n_projects = len(re.findall(r"^- slug:", (REPO / "data/projects.yaml").read_text(), re.M))
    pp = real.get("/projects/")
    if pp:
        if len(pp.cards) != n_projects: fail("projects", f"/projects/ shows {len(pp.cards)} projects, data/projects.yaml has {n_projects}")
        for i, links in enumerate(pp.cards):
            if not any("github.com" in l for l in links): fail("projects", f"/projects/ card {i+1} has no GitHub repository link")
    n_terms = len(re.findall(r"^\s+- term:", (REPO / "data/inclusivity.yaml").read_text(), re.M))
    ip = real.get("/inclusivity/")
    if ip and ip.tbody_rows != n_terms:
        fail("inclusivity", f"/inclusivity/ table has {ip.tbody_rows} rows, data/inclusivity.yaml has {n_terms} terms")

    # Feed.
    feed = public / m["feed"]["path"].lstrip("/")
    try:
        items = ET.parse(feed).getroot().findall("./channel/item")
        if len(items) != len(want_posts): fail("feed", f"{m['feed']['path']}: {len(items)} items, expected {len(want_posts)}")
    except (ET.ParseError, FileNotFoundError) as e:
        fail("feed", f"{m['feed']['path']}: {e}")

    # Published files: no design originals, nothing huge.
    for f in public.rglob("*"):
        if not f.is_file(): continue
        name = f.name.lower()
        if any(b in name for b in m["forbidden_output_names"]):
            fail("assets", f"{file_to_url(public, f)}: looks like a Refresh/ original or brief file; it must not be published")
        if f.stat().st_size > m["max_output_file_bytes"]:
            fail("assets", f"{file_to_url(public, f)}: {f.stat().st_size // 1024} KB, over the {m['max_output_file_bytes'] // 1000} KB limit")


def check_sources(m):
    # Post front matter: explicit, frozen URL; known authors and categories.
    cat_slugs = set(re.findall(r"slug:\s*(\S+)", (REPO / "data/categories.yaml").read_text()))
    authors_txt = (REPO / "data/authors.yaml").read_text(encoding="utf-8")
    author_slugs = set(re.findall(r"^- slug:\s*(\S+)", authors_txt, re.M))
    want = set(m["posts"]["urls"])
    seen = set()
    for f in sorted(glob.glob(str(REPO / "content/archive/blog/*.md"))):
        if f.endswith("_index.md"): continue
        fm = re.match(r"---\n(.*?)\n---", Path(f).read_text(encoding="utf-8"), re.S)
        name = os.path.basename(f)
        if not fm: fail("front-matter", f"{name}: no front matter"); continue
        fm = fm.group(1)
        u = re.search(r"^url:\s*(\S+)", fm, re.M)
        if not u: fail("front-matter", f"{name}: no explicit url: (posts must keep their original URL)"); continue
        seen.add(u.group(1))
        if u.group(1) not in want: fail("front-matter", f"{name}: url {u.group(1)} is not one of the frozen post URLs")
        for key, known, label in (("authors", author_slugs, "data/authors.yaml"), ("categories", cat_slugs, "data/categories.yaml")):
            v = re.search(rf"^{key}:\s*(\[.*?\])\s*$", fm, re.M)
            vals = json.loads(v.group(1)) if v else []
            for s in vals:
                if s not in known: fail("front-matter", f"{name}: {key} '{s}' is not defined in {label}")
    for u in sorted(want - seen): fail("front-matter", f"no post file has url {u}")

    # Author social links must be full URLs (bare handles resolve to this site).
    for key, val in re.findall(r"^\s+(twitter|linkedin|facebook|github):[ \t]*(\S+)[ \t]*$", authors_txt, re.M):
        if not val.startswith("https://") and not val.startswith("http://"):
            fail("authors", f"data/authors.yaml: {key} '{val}' is not a full URL")

    # Brand rules in the stylesheet.
    css = (REPO / "assets/css/main.css").read_text(encoding="utf-8")
    css_nc = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    for v in re.findall(r"border-radius\s*:\s*([^;}]+)", css_nc):
        if v.strip() not in ("0", "0px", "none"): fail("brand", f"main.css: border-radius {v.strip()} (corners must be square)")
    fonts = re.search(r"--font\s*:\s*([^;]+);", css_nc)
    if not fonts or not fonts.group(1).strip().startswith(m["brand"]["first_font"]):
        fail("brand", f"main.css: --font must start with {m['brand']['first_font']}")
    if m["brand"]["purple"] not in css_nc.lower(): fail("brand", f"main.css: brand purple {m['brand']['purple']} not defined")
    for sel, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css_nc):
        if re.search(r"\.nav(-list|\b)", sel) and not sel.strip().startswith("@"):
            decls = [d for d in body.split(";") if d.strip() and not d.strip().startswith("outline")]
            if any("--purple" in d or m["brand"]["purple"] in d.lower() for d in decls):
                fail("brand", f"main.css: '{sel.strip()}' uses purple; purple is not used for navigation")

    # Refresh/ originals must stay out of git and out of the build.
    gi = (REPO / ".gitignore").read_text()
    if "/Refresh/" not in gi and "Refresh/" not in gi: fail("assets", ".gitignore no longer excludes Refresh/")
    r = subprocess.run(["git", "-C", str(REPO), "ls-files", "Refresh"], capture_output=True, text=True)
    if r.stdout.strip(): fail("assets", "files under Refresh/ are tracked by git")

    # Hugo version pinned consistently.
    wf = (REPO / ".github/workflows/hugo.yml").read_text()
    dc = (REPO / ".devcontainer/devcontainer.json").read_text()
    v1 = re.search(r"HUGO_VERSION:\s*([\d.]+)", wf); v2 = re.search(r'"version":\s*"([\d.]+)"', dc)
    if not (v1 and v2 and v1.group(1) == v2.group(1)):
        fail("tooling", f"Hugo version differs: workflow {v1 and v1.group(1)}, devcontainer {v2 and v2.group(1)}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--public", help="check an existing build instead of building")
    ap.add_argument("--keep", action="store_true", help="keep the temporary build directory")
    args = ap.parse_args()
    m = json.loads((SKILL / "expected-structure.json").read_text(encoding="utf-8"))

    tmp = None
    if args.public:
        public = Path(args.public).resolve()
    else:
        tmp = Path(tempfile.mkdtemp(prefix="site-check-")); public = tmp / "public"
        if not build(public):
            report(); return 1
    try:
        check_output(public, m)
        check_sources(m)
    finally:
        if tmp and not args.keep: shutil.rmtree(tmp, ignore_errors=True)
        elif tmp: print(f"build kept at {public}")
    return report()


def report():
    for w in warnings: print("WARN ", w)
    for f in failures: print("FAIL ", f)
    if failures:
        print(f"\n{len(failures)} check(s) failed.")
        return 1
    print("All site checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

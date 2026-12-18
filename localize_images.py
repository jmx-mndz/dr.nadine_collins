"""Download every remote photo the site uses into assets/img/photos/ and point the pages at the local copies.

Run this on your own computer BEFORE Kajabi and the old WordPress site are cancelled:
    python3 localize_images.py
Needs Python 3 only (no extra packages). Re-run build.py first if you edited it.
"""
import os, re, glob, urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "assets", "img", "photos")
os.makedirs(OUT, exist_ok=True)
pattern = re.compile(r"https://(?:nadinecollins\.com/wp-content/uploads|kajabi-storefronts-production\.kajabi-cdn\.com)/[^\"')\s]+")

pages = glob.glob(os.path.join(ROOT, "*.html"))
urls = set()
for p in pages:
    urls.update(pattern.findall(open(p, encoding="utf-8").read()))

mapping = {}
for u in sorted(urls):
    name = re.sub(r"[^A-Za-z0-9._-]", "-", u.split("/")[-1])
    dest = os.path.join(OUT, name)
    try:
        if not os.path.exists(dest):
            req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=60) as r, open(dest, "wb") as f:
                f.write(r.read())
        mapping[u] = "assets/img/photos/" + name
        print("ok  ", name)
    except Exception as e:
        print("FAIL", u, e)

for p in pages:
    html = open(p, encoding="utf-8").read()
    for u, local in mapping.items():
        html = html.replace(u, local)
    open(p, "w", encoding="utf-8").write(html)
print("\nDone: %d images saved, %d pages updated." % (len(mapping), len(pages)))

"""Check external links: ext_links.py <urls.txt> <out.tsv>. YouTube via oEmbed; others GET."""
import sys, re, concurrent.futures as cf, urllib.request, urllib.error, urllib.parse, ssl
urls = [u for u in open(sys.argv[1]).read().split() if u]
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) link-check"}
def yt_id(u):
    m = re.search(r'(?:youtu\.be/|embed/|[?&]v=|shorts/)([A-Za-z0-9_-]{11})', u)
    return m.group(1) if m else None
def get(u, method="GET"):
    req = urllib.request.Request(u, headers=UA, method=method)
    try:
        with urllib.request.urlopen(req, timeout=20) as r: return r.status, r.geturl()
    except urllib.error.HTTPError as e: return e.code, ""
    except Exception as e: return "ERR " + type(e).__name__ + " " + str(e)[:60], ""
def check(u):
    vid = yt_id(u) if re.search(r'youtu', u) else None
    if vid:
        s, _ = get("https://www.youtube.com/oembed?format=json&url=" + urllib.parse.quote(f"https://www.youtube.com/watch?v={vid}"))
        return u, f"yt {s}"
    if re.search(r'youtube\.com/(playlist|@|channel)', u):
        s, _ = get(u); return u, f"ytpage {s}"
    s, final = get(u)
    return u, str(s)
with cf.ThreadPoolExecutor(8) as ex, open(sys.argv[2], "w") as out:
    for u, s in ex.map(check, urls):
        out.write(f"{s}\t{u}\n")

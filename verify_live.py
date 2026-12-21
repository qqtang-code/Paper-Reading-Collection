"""End-to-end live check: every page + every referenced image on GitHub Pages."""
import re, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor

BASE = "https://qqtang-code.github.io/Paper-Reading-Collection"
PAGES = [
    "/",
    "/attention-kv-cache/declarative-attention/",
    "/attention-kv-cache/declarative-attention/Declarative-Attention论文精读_HTML.html",
    "/attention-kv-cache/declarative-attention/en.html",
    "/attention-kv-cache/random-attention/",
    "/attention-kv-cache/random-attention/en.html",
    "/attention-kv-cache/elastic-attention/",
    "/attention-kv-cache/elastic-attention/Elastic-Attention论文精读_HTML.html",
    "/attention-kv-cache/elastic-attention/en.html",
    "/attention-kv-cache/hysparse2/",
    "/attention-kv-cache/hysparse2/en.html",
    "/attention-kv-cache/cowindow-attention/",
    "/attention-kv-cache/cowindow-attention/CoWindow-Attention论文精读_HTML.html",
    "/attention-kv-cache/cowindow-attention/en.html",
    "/attention-kv-cache/pisa/",
    "/attention-kv-cache/pisa/en.html",
    "/attention-kv-cache/ksa-v2/",
    "/attention-kv-cache/ksa-v2/KSA-V2论文精读_HTML.html",
    "/attention-kv-cache/ksa-v2/en.html",
    "/attention-kv-cache/prism-attention/",
    "/attention-kv-cache/prism-attention/en.html",
    "/attention-kv-cache/dosa/",
    "/attention-kv-cache/dosa/DoSA论文精读_HTML.html",
    "/attention-kv-cache/dosa/en.html",
    "/attention-kv-cache/msa2/",
    "/attention-kv-cache/msa2/en.html",
    "/efficient-inference/freetoken/",
    "/efficient-inference/freetoken/en.html",
    "/efficient-inference/reset/",
    "/efficient-inference/reset/en.html",
    "/efficient-inference/deepseek-v41-flash/",
    "/efficient-inference/deepseek-v41-flash/DeepSeek-V4.1-Flash论文精读_HTML.html",
    "/efficient-inference/deepseek-v41-flash/en.html",
    "/efficient-inference/kite/",
    "/efficient-inference/kite/en.html",
    "/efficient-inference/pp-serving/",
    "/efficient-inference/pp-serving/en.html",
    "/efficient-inference/star/",
    "/efficient-inference/star/en.html",
    "/efficient-inference/minimax-m4/",
    "/efficient-inference/minimax-m4/en.html",
    "/efficient-inference/ainfer-pd/",
    "/efficient-inference/ainfer-pd/en.html",
    "/efficient-inference/mflashkv/",
    "/efficient-inference/mflashkv/en.html",
    "/efficient-inference/pd-next/",
    "/efficient-inference/pd-next/en.html",
    "/benchmarks/mmlongembed/",
    "/benchmarks/mmlongembed/en.html",
    "/benchmarks/longharness/",
    "/benchmarks/longharness/en.html",
]
# moved pages keep old URLs alive via redirect stubs
REDIRECTS = [
    "/efficient-inference/declarative-attention/",
    "/efficient-inference/declarative-attention/Declarative-Attention论文精读_HTML.html",
    "/efficient-inference/declarative-attention/en.html",
    "/efficient-inference/random-attention/",
    "/efficient-inference/random-attention/en.html",
    "/efficient-inference/elastic-attention/",
    "/efficient-inference/elastic-attention/Elastic-Attention论文精读_HTML.html",
    "/efficient-inference/elastic-attention/en.html",
]

def get(url, tries=3):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "verify/1.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as e:
            return e.code, b""
        except Exception as e:  # transient TLS/network drops: retry
            last = e
    raise last

def check_page(p):
    url = BASE + urllib.parse.quote(p)
    code, body = get(url)
    if code != 200:
        return 1, 1, f"!! PAGE {code} {p}"
    imgs = sorted(set(re.findall(r'src="(figs/[^"]+)"', body.decode("utf-8", "ignore"))))
    d = p.rsplit("/", 1)[0] + "/" if p.endswith(".html") else p
    bad = []
    if p in ("/efficient-inference/pd-next/", "/efficient-inference/pd-next/en.html"):
        expected = ({f"figs/fig{i}.png" for i in range(1, 22)}
                    | {f"figs/table{i}.png" for i in range(1, 10)}
                    | {"figs/algo1.png", "figs/limits.svg"})
        bad.extend((item, "missing from HTML") for item in sorted(expected - set(imgs)))
    for im in imgs:
        try:
            icode, _ = get(BASE + urllib.parse.quote(d + im))
        except urllib.error.HTTPError as e:
            icode = e.code
        if icode != 200:
            bad.append((im, icode))
    report = [f"OK  {code} {p:70s} imgs={len(imgs)} bad={len(bad)}"]
    report.extend(f"    !! {im} -> {ic}" for im, ic in bad)
    return 1 + len(imgs), len(bad), "\n".join(report)


# Check all pages and their images, including the shared assets of both editions.
total, fail = 0, 0
with ThreadPoolExecutor(max_workers=12) as pool:
    for count, failures, report in pool.map(check_page, PAGES):
        print(report)
        total += count
        fail += failures

for p in REDIRECTS:
    url = BASE + urllib.parse.quote(p)
    code, body = get(url)
    total += 1
    ok = code == 200 and b"location.replace" in body
    if not ok:
        fail += 1
        print(f"!! REDIRECT {code} {p}")
    else:
        print(f"OK  {code} {p:70s} redirect-stub")
print(f"=== TOTAL requests={total}, failures={fail} ===")
if fail:
    raise SystemExit(1)

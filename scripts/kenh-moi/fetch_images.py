# Chạy trong GitHub Actions: tìm ảnh thật (giấy phép tự do) trên Wikimedia Commons cho từng khóa
import json, re, time, urllib.request, urllib.parse, os, html
UA = "BKTVideoBot/1.0 (https://bachkhoatrithuc.com; educational videos)"
Q = json.load(open("data/kenh-moi/img-queries.json"))
OUT = "media/kenh-moi/img"; os.makedirs(OUT, exist_ok=True)
credits = json.load(open(f"{OUT}/credits.json")) if os.path.exists(f"{OUT}/credits.json") else {}
def get(url):
    for t in range(5):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            return urllib.request.urlopen(req, timeout=60).read()
        except Exception as e:
            print("retry", e); time.sleep(5 * (t + 1))
    return None
def strip(s): return html.unescape(re.sub(r"<[^>]+>", "", s or "")).strip()
for key, queries in Q.items():
    if any(k.startswith(key + "_") for k in credits): continue
    n = 0
    for q in queries:
        p = {"action": "query", "generator": "search", "gsrsearch": f"filetype:bitmap {q}", "gsrnamespace": 6, "gsrlimit": 12,
             "prop": "imageinfo", "iiprop": "url|extmetadata|size|mime", "iiurlwidth": 1600, "format": "json"}
        js = {}
        for t in range(3):
            raw = get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(p))
            js = json.loads(raw) if raw else {}
            if "query" in js or ("error" not in js and raw): break
            print("api-retry", key, q, (raw or b"")[:150]); time.sleep(15 * (t + 1))
        pages = sorted(js.get("query", {}).get("pages", {}).values(), key=lambda x: x.get("index", 99))
        print("search", key, q, len(pages))
        for pg in pages:
            ii = pg["imageinfo"][0]; m = ii.get("extmetadata", {})
            lic = strip(m.get("LicenseShortName", {}).get("value", ""))
            if ii.get("mime") not in ("image/jpeg", "image/png") or ii["width"] < 900 or ii["height"] < 500: continue
            if not re.search(r"CC|Public domain|PD", lic, re.I) or re.search(r"NC|ND", lic): continue
            data = get(ii["thumburl"]);
            if not data: continue
            n += 1; k = f"{key}_{n}"
            open(f"{OUT}/{k}.jpg", "wb").write(data)
            credits[k] = {"title": pg["title"], "artist": strip(m.get("Artist", {}).get("value", ""))[:80] or "Không rõ tác giả", "license": lic, "page": ii.get("descriptionurl"), "q": q}
            print(k, pg["title"], lic); time.sleep(1)
            if n >= 3: break
        if n >= 3: break
        time.sleep(1)
json.dump(credits, open(f"{OUT}/credits.json", "w"), ensure_ascii=False, indent=1)

"""Embed every scheduled YouTube video whose publish time has passed into its WP article(s).
Usage: python3 embed_due.py <lich.json>   (idempotent; wp_embed skips posts that already have the video)
lich.json: [{"key","yt","date":"YYYY-MM-DD","time":"HH:MM" (VN, GMT+7),"slugs":[...],"kind":"reel|long","label"}]"""
import sys, json, subprocess, urllib.request, datetime, os
VN = datetime.timezone(datetime.timedelta(hours=7))
now = datetime.datetime.now(VN)
here = os.path.dirname(os.path.abspath(__file__))
for e in json.load(open(sys.argv[1])):
    if not e.get("yt"):
        continue
    t = datetime.datetime.fromisoformat(f'{e["date"]}T{e["time"]}:00+07:00')
    if t > now:
        continue
    for slug in e["slugs"]:
        ids = e.get("post_ids", {})
        pid = ids.get(slug)
        if not pid:
            r = json.load(urllib.request.urlopen(f"https://bachkhoatrithuc.com/wp-json/wp/v2/posts?slug={slug}&status=publish,future&context=edit&_fields=id"))
            if not r:
                print("no post", slug); continue
            pid = r[0]["id"]
        args = ["python3", os.path.join(here, "wp_embed.py"), str(pid), e["yt"], e["label"]] + (["short"] if e["kind"] == "reel" else [])
        out = subprocess.run(args, capture_output=True, text=True)
        print(e["key"], slug, pid, (out.stdout + out.stderr).strip()[-200:])

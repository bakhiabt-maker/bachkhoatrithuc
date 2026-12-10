"""Insert a YouTube video block into a WordPress post (after the first paragraph).
Usage: python3 wp_embed.py <post_id> <youtube_id> "<heading>" [short]
Auth: the session proxy injects the WP Authorization header for bachkhoatrithuc.com."""
import sys, json, urllib.request
pid, vid, label = sys.argv[1], sys.argv[2], sys.argv[3]
API = f"https://bachkhoatrithuc.com/wp-json/wp/v2/posts/{pid}"
raw = json.load(urllib.request.urlopen(API + "?context=edit&_fields=content"))["content"]["raw"]
if vid in raw:
    print("already embedded"); sys.exit()
short = len(sys.argv) > 4 and sys.argv[4] == "short"
ratio, maxw = ("177.78%", "340px") if short else ("56.25%", "100%")
block = (f'\n<!-- bkt-video {vid} -->\n<p><strong>🎬 {label}</strong></p>\n'
         f'<div class="bkt-video" style="max-width:{maxw};margin:0 auto 1.5em"><div style="position:relative;padding-bottom:{ratio};height:0;overflow:hidden;border-radius:12px">'
         f'<iframe src="https://www.youtube-nocookie.com/embed/{vid}" title="{label}" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0" '
         f'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div></div>\n'
         f'<!-- /bkt-video -->\n')
i = raw.find("</p>")
new = raw[:i + 4] + block + raw[i + 4:] if i >= 0 else block + raw
req = urllib.request.Request(API, data=json.dumps({"content": new}).encode(), method="POST", headers={"Content-Type": "application/json"})
r = json.load(urllib.request.urlopen(req))
print("ok", r["id"], r["status"], r["link"])

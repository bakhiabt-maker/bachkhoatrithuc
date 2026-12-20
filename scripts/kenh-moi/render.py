import sys, json, subprocess, os, math
sys.path.insert(0, "/tmp/nk")
from scripts import BY_ID, CH, IMGS
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, soundfile as sf
B = json.load(open("/home/user/bachkhoatrithuc/brand/kenh-moi/src/brand.json"))
vid = sys.argv[1]; V = BY_ID[vid]; c = B[V["ch"]]; chn = CH[V["ch"]]
LONG = V["kind"] == "long"; W, H = (1920, 1080) if LONG else (1080, 1920)
F = lambda w, s: ImageFont.truetype(f"/tmp/fonts/BVP-{w}.ttf", s)
hx = lambda h: tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
BG1, BG2, ACC, SOFT = hx(c["bg1"]), hx(c["bg2"]), hx(c["acc"]), hx(c["soft"])
MARK = Image.open(f"/home/user/bachkhoatrithuc/brand/kenh-moi/{V['ch']}/watermark.png").convert("RGBA")
items = json.load(open(f"/tmp/nk/a/{vid}.json"))
from PIL import ImageOps
IMGD = "/home/user/bachkhoatrithuc/media/kenh-moi/img"; CRED = json.load(open(IMGD + "/credits.json"))
KEYS = IMGS[vid]
def photo(i):
    k = KEYS[i]; im = Image.open(f"{IMGD}/{k}.jpg").convert("RGB"); c_ = CRED[k]
    return im, f"Ảnh: {c_['artist']} / Wikimedia Commons, {c_['license']}"
def rounded(im, r):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.size[0]-1, im.size[1]-1), r, fill=255)
    im = im.convert("RGBA"); im.putalpha(m); return im
def credit_text(d, xy, txt, anchor="la", size=22):
    f = F("Medium", size)
    while f.getlength(txt) > (W - 120) and len(txt) > 20: txt = txt[:-4] + "…"
    d.text(xy, txt, font=f, fill=(255, 255, 255, 190), anchor=anchor)
def photo_bg(i, dark=0.55):
    im, cr = photo(i); bg = ImageOps.fit(im, (W, H), Image.LANCZOS).convert("RGBA")
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(shade)
    for y in range(H):
        a = int(255 * (dark * 0.6 + dark * 0.8 * (y / H)))
        sd.line([(0, y), (W, y)], fill=(*BG2, min(a, 235)))
    return Image.alpha_composite(bg, shade), cr
def background():
    y, x = np.mgrid[0:H, 0:W]; t = ((x / W) + (y / H)) / 2
    img = (np.array(BG1)[None, None] * (1 - t[..., None]) + np.array(BG2)[None, None] * t[..., None])
    gx, gy = 0.85 * W, 0.18 * H; d = np.sqrt((x - gx) ** 2 + (y - gy) ** 2) / (0.45 * max(W, H))
    g = np.clip(1 - d, 0, 1)[..., None] ** 2 * 0.35; img = img * (1 - g) + np.array(ACC)[None, None] * g
    im = Image.fromarray(img.clip(0, 255).astype("uint8")).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for i in range(0, W, 64): d.line([(i, 0), (i, H)], fill=(255, 255, 255, 12))
    for j in range(0, H, 64): d.line([(0, j), (W, j)], fill=(255, 255, 255, 12))
    return Image.alpha_composite(im, ov)
BG = background()
def wrap(text, font, maxw):
    out = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split():
            t = (cur + " " + w).strip()
            if font.getlength(t) <= maxw or not cur: cur = t
            else: out.append(cur); cur = w
        out.append(cur)
    return out
def header(im):
    d = ImageDraw.Draw(im); s = 84 if not LONG else 72; x0, y0 = (60, 80) if not LONG else (60, 44)
    im.alpha_composite(MARK.resize((s, s), Image.LANCZOS), (x0, y0))
    d.text((x0 + s + 22, y0 + s // 2), chn["name"], font=F("ExtraBold", 44 if not LONG else 38), fill="white", anchor="lm", stroke_width=4, stroke_fill=(0, 0, 0))
def footer(im, k, n):
    d = ImageDraw.Draw(im)
    if LONG:
        d.text((W - 60, 44 + 36), chn["handle"], font=F("Medium", 30), fill=SOFT, anchor="rm")
        x0, x1, y = 60, W - 60, H - 40
    else:
        d.text((W // 2, H - 120), chn["handle"], font=F("Medium", 38), fill=SOFT, anchor="mm")
        x0, x1, y = 120, W - 120, H - 190
    d.rounded_rectangle((x0, y - 4, x1, y + 4), 4, fill=(255, 255, 255, 50))
    d.rounded_rectangle((x0, y - 4, x0 + (x1 - x0) * k / n, y + 4), 4, fill=ACC)
def title_card():
    im, cr = photo_bg(0, 0.85); header(im); d = ImageDraw.Draw(im)
    credit_text(d, (60, H - 50), cr)
    maxw = W - 140 if not LONG else 1500; paras = V["hook"].upper().split("\n"); f = F("ExtraBold", 112)
    lines = []; acc_from = 0
    for pi, p in enumerate(paras):
        if pi == len(paras) - 1: acc_from = len(lines)
        lines += wrap(p, f, maxw)
    lh = f.size * 1.3
    top = H / 2 - len(lines) * lh / 2 - (40 if not LONG else 20)
    for i, l in enumerate(lines):
        d.text((W / 2, top + i * lh), l, font=f, fill="white" if i < acc_from else ACC, anchor="mt", stroke_width=6, stroke_fill=BG2)
    y = top + len(lines) * lh + 40
    d.rounded_rectangle((W / 2 - 80, y, W / 2 + 80, y + 12), 6, fill=ACC)
    return im
def slide(it, k, n, end=False):
    if end:
        im, cr = photo_bg(k, 0.7)
    else:
        im = BG.copy(); ph, cr = photo(k)
        if LONG:
            pw = 860; p = ImageOps.fit(ph, (pw, H), Image.LANCZOS).convert("RGBA")
            fade = Image.new("L", (pw, H), 255); fd = ImageDraw.Draw(fade)
            for x in range(pw - 220, pw): fd.line([(x, 0), (x, H)], fill=int(255 * (pw - x) / 220))
            p.putalpha(fade); im.alpha_composite(p, (0, 0))
        else:
            p = rounded(ImageOps.fit(ph, (960, 640), Image.LANCZOS), 36); im.alpha_composite(p, (60, 210))
    header(im); d = ImageDraw.Draw(im)
    if LONG: credit_text(d, (30, H - 70), cr, size=20)
    else: credit_text(d, (W // 2, 870), cr, anchor="mt", size=24)
    if end:
        m = MARK.resize((300, 300) if not LONG else (240, 240), Image.LANCZOS)
        im.alpha_composite(m, (W // 2 - m.size[0] // 2, H // 2 - m.size[1] - 40))
        f = F("Bold", 60 if not LONG else 54); ls = wrap(it["text"], f, W - 200 if not LONG else 1400)
        for i, l in enumerate(ls): d.text((W / 2, H / 2 + 20 + i * f.size * 1.3), l, font=f, fill="white", anchor="mt")
        footer(im, n, n); return im
    big = it["big"]; f = F("Bold", 62 if not LONG else 56)
    if LONG:
        fb = F("ExtraBold", 150 if len(big) <= 6 else 104)
        while fb.getlength(big) > 900 and fb.size > 60: fb = F("ExtraBold", fb.size - 6)
        ls = wrap(it["text"], f, 900); lh = f.size * 1.38; th = len(ls) * lh
        top = H / 2 - (th + fb.size + 40) / 2
        d.text((900, top), big, font=fb, fill=ACC, anchor="lt")
        for i, l in enumerate(ls): d.text((900, top + fb.size + 50 + i * lh), l, font=f, fill="white")
    else:
        fb = F("ExtraBold", 170)
        while fb.getlength(big) > W - 160 and fb.size > 60: fb = F("ExtraBold", fb.size - 8)
        ls = wrap(it["text"], f, W - 220); lh = f.size * 1.36; th = len(ls) * lh
        y0 = 1010; d.text((W / 2, y0), big, font=fb, fill=ACC, anchor="mm")
        cy = y0 + 130; card = Image.new("RGBA", (W, H), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
        cd.rounded_rectangle((70, cy, W - 70, cy + th + 90), 36, fill=(0, 0, 0, 70)); im.alpha_composite(card); d = ImageDraw.Draw(im)
        for i, l in enumerate(ls): d.text((W / 2, cy + 45 + i * lh), l, font=f, fill="white", anchor="mt")
    footer(im, k, n); return im
os.makedirs(f"/tmp/nk/r/{vid}", exist_ok=True); R = f"/tmp/nk/r/{vid}"
segs = []; n = len(items)
title_dur = 1.6 if not LONG else 2.5
title_card().convert("RGB").save(f"{R}/s00.png"); segs.append((f"{R}/s00.png", title_dur))
GAP = 0.35
for k, it in enumerate(items):
    p = f"{R}/s{k+1:02d}.png"; slide(it, k + 1, n, end=(k == n - 1)).convert("RGB").save(p); segs.append((p, it["dur"] + GAP))
# voice track
sr = items[0]["sr"]; voice = [np.zeros(int(sr * (title_dur - 0.2)), "float32")]
for it in items:
    x, _ = sf.read(it["wav"], dtype="float32"); voice += [x, np.zeros(int(sr * GAP), "float32")]
voice = np.concatenate(voice); total = len(voice) / sr + 1.5
sf.write(f"{R}/voice.wav", voice, sr)
subprocess.run(["python3", "/tmp/nk/music.py", str(total), "reel" if not LONG else "long", f"{R}/music.wav"], check=True)
# clips
lst = open(f"{R}/list.txt", "w")
for i, (p, dur) in enumerate(segs):
    if i == len(segs) - 1: dur += 1.5
    out = f"{R}/c{i:02d}.mp4"
    vf = f"scale={W}:{H},format=yuv420p" + (",fade=t=in:st=0:d=0.25" if i > 0 else "")
    zoom = f",zoompan=z='min(1+0.0004*on,1.05)':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={W}x{H}:fps=25"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "25", "-t", f"{dur:.3f}", "-i", p,
                    "-vf", vf, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-r", "25", out], check=True)
    lst.write(f"file '{out}'\n")
lst.close()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{R}/list.txt", "-c", "copy", f"{R}/video.mp4"], check=True)
OUT = sys.argv[2]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{R}/video.mp4", "-i", f"{R}/voice.wav", "-i", f"{R}/music.wav",
  "-filter_complex", "[1:a]aresample=48000,volume=1.0[v];[2:a]aresample=48000,volume=0.16[m];[v][m]amix=inputs=2:duration=longest:normalize=0[a]",
  "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", OUT], check=True)
print(OUT, os.path.getsize(OUT) // 1024, "KB")

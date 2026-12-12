import sys, json, subprocess, math, wave
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
sys.path.insert(0, "/tmp/work")
from videos import BY_ID
V = BY_ID[sys.argv[1]]
VID = V["id"]
MODE = V["kind"]
OUT = sys.argv[2]
IMG = V["images"]
REEL_TITLE = V.get("hook", "")
LONG_TITLE = V.get("title", "")
FPS = 25
W, H = (1080, 1920) if MODE == "reel" else (1920, 1080)
items = json.load(open(f"/tmp/work/v/{VID}.json"))

COBALT = (29, 63, 176); INK = (14, 27, 77); VERM = (240, 80, 47); SOFT = (220, 228, 255)
F = lambda w, s: ImageFont.truetype(f"/tmp/fonts/BVP{w}.ttf", s)

# ---------- logo ----------
import cairosvg, io
def mark(size):
    svg = open("/home/user/repo/brand/logo-mark.svg").read()
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(), output_width=size))).convert("RGBA")
def logo(h, on_dark=True):
    m = mark(h)
    f1, f2 = F(800, int(h * 0.44)), F(500, int(h * 0.26))
    t1, t2 = "BÁCH KHOA", "TRI THỨC · MỖI NGÀY"
    w = h + int(h * 0.22) + int(max(f1.getlength(t1), f2.getlength(t2) + len(t2) * h * 0.05)) + 10
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); im.alpha_composite(m, (0, 0))
    d = ImageDraw.Draw(im); x = h + int(h * 0.22)
    d.text((x, int(h * 0.04)), t1, font=f1, fill=(255, 255, 255) if on_dark else INK)
    # letter-spaced tagline
    xx = x + 2
    for ch in t2:
        d.text((xx, int(h * 0.60)), ch, font=f2, fill=(255, 180, 163) if on_dark else VERM)
        xx += f2.getlength(ch) + h * 0.05
    return im

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if font.getlength(t) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def chunks(text, font, maxw, maxlines):
    """split a sentence into pieces that each fit in maxlines"""
    if len(wrap(text, font, maxw)) <= maxlines: return [text]
    import re
    parts = re.split(r"(?<=[,.?!:])\s+", text)
    out, cur = [], ""
    for p in parts:
        t = (cur + " " + p).strip()
        if len(wrap(t, font, maxw)) <= maxlines: cur = t
        else:
            if cur: out.append(cur)
            cur = p
    if cur: out.append(cur)
    res = []
    for o in out:  # still too long: split by words
        ls = wrap(o, font, maxw)
        while len(ls) > maxlines:
            res.append(" ".join(ls[:maxlines])); ls = ls[maxlines:]
        res.append(" ".join(ls))
    return res

def rounded(im, r):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.size[0] - 1, im.size[1] - 1), r, fill=255)
    im = im.convert("RGBA"); im.putalpha(m); return im

def cover(im, w, h):
    return ImageOps.fit(im, (w, h), Image.LANCZOS)

def blurred_bg(im, w, h, dark=0.45):
    bg = cover(im.convert("RGB"), w // 4, h // 4).filter(ImageFilter.GaussianBlur(12)).resize((w, h), Image.BILINEAR)
    return Image.blend(bg, Image.new("RGB", (w, h), INK), dark)

# ---------- timeline ----------
GAP = 0.35
t = 0.6
for i, it in enumerate(items):
    k = it["key"]
    pre = 0.0
    if k == "CH": pre = 0.5
    nxt = items[i + 1]["key"] if i + 1 < len(items) else None
    post = GAP
    if k in ("CH", "INTRO") or (nxt and nxt != k): post = 0.6
    if k in ("END", "OUTRO"): post = 2.5
    it["start"] = t; it["vstart"] = t + pre; t = t + pre + it["dur"] + post; it["end"] = t
TOTAL = t
print("total", round(TOTAL, 1))

# shots: merge consecutive items with same key
shots = []
for it in items:
    if shots and shots[-1]["key"] == it["key"] and it["key"] not in ("CH",):
        shots[-1]["end"] = it["end"]
    else:
        shots.append({"key": it["key"], "start": it["start"], "end": it["end"], "text": it["text"]})

# ---------- shot base images (larger than frame, for slow zoom) ----------
Z = 1.10
BW, BH = int(W * Z), int(H * Z)

def card(kind, text):
    bg = Image.new("RGB", (BW, BH), INK)
    g = Image.linear_gradient("L").resize((BW, BH)).rotate(0)
    bg = Image.composite(Image.new("RGB", (BW, BH), COBALT), bg, g.point(lambda v: 255 - v))
    mars = Image.open(IMG[V.get("cover") or list(IMG)[0]][0]).convert("RGB")
    d = ImageDraw.Draw(bg)
    if MODE == "long":
        if kind in ("INTRO", "CH"):
            m = ImageOps.fit(mars, (int(BH * 0.95),) * 2, Image.LANCZOS)
            mask = Image.new("L", m.size, 0); ImageDraw.Draw(mask).ellipse((0, 0) + m.size, fill=150 if kind == "INTRO" else 90)
            bg.paste(m, (BW - int(m.size[0] * 0.78), (BH - m.size[1]) // 2), mask)
        lg = logo(90 if kind != "OUTRO" else 150)
        if kind == "OUTRO":
            bg.paste(lg, ((BW - lg.size[0]) // 2, int(BH * 0.30)), lg)
            f = F(800, 64); s = "Đăng ký kênh để xem thêm"
            d.text(((BW - f.getlength(s)) / 2, BH * 0.30 + 220), s, font=f, fill="white")
            f2 = F(600, 50); s2 = "bachkhoatrithuc.com"; tw = f2.getlength(s2)
            x0 = (BW - tw) / 2; y0 = BH * 0.30 + 330
            d.rounded_rectangle((x0 - 36, y0 - 18, x0 + tw + 36, y0 + 72), 40, fill=VERM)
            d.text((x0, y0), s2, font=f2, fill="white")
        else:
            x = int(BW * 0.09)
            bg.paste(lg, (x, int(BH * 0.16)), lg)
            lines = text.split("\n")
            if kind == "CH":
                f1 = F(600, 50); d.text((x, BH * 0.40), lines[0].upper(), font=f1, fill=(255, 180, 163))
                f2 = F(800, 92); y = BH * 0.40 + 80
                for ln in wrap(lines[1], f2, BW * 0.55):
                    d.text((x, y), ln, font=f2, fill="white"); y += 112
                d.rectangle((x, y + 30, x + 160, y + 42), fill=VERM)
            else:
                f1 = F(800, 150); d.text((x, BH * 0.36), lines[0], font=f1, fill="white")
                f2 = F(600, 72); d.text((x, BH * 0.36 + 190), lines[1], font=f2, fill=SOFT)
                d.rectangle((x, BH * 0.36 + 300, x + 200, BH * 0.36 + 314), fill=VERM)
    else:  # reel END
        lg = logo(150)
        bg.paste(lg, ((BW - lg.size[0]) // 2, int(BH * 0.34)), lg)
        f = F(800, 70); y = BH * 0.34 + 260
        for s in ["Theo dõi để biết thêm", "điều thú vị mỗi ngày!"]:
            d.text(((BW - f.getlength(s)) / 2, y), s, font=f, fill="white"); y += 95
        f2 = F(600, 46); s2 = "bachkhoatrithuc.com"; tw = f2.getlength(s2); x0 = (BW - tw) / 2; y0 = y + 60
        d.rounded_rectangle((x0 - 36, y0 - 16, x0 + tw + 36, y0 + 66), 40, fill=VERM)
        d.text((x0, y0), s2, font=f2, fill="white")
    return bg

def shot_long(key):
    path, credit, mode = IMG[key]
    im = Image.open(path).convert("RGB")
    if mode == "cover":
        return cover(im, BW, BH)
    bg = blurred_bg(im, BW, BH)
    r = min(BW * 0.92 / im.size[0], BH * 0.80 / im.size[1])
    fg = im.resize((int(im.size[0] * r), int(im.size[1] * r)), Image.LANCZOS)
    fg = rounded(fg, 14)
    bg.paste(fg, ((BW - fg.size[0]) // 2, int((BH - fg.size[1]) / 2 - BH * 0.04)), fg)
    return bg

def shot_reel_bg(key):
    im = Image.open(IMG[key][0]).convert("RGB")
    return blurred_bg(im, W, H, 0.55)

def reel_fg(key):
    im = Image.open(IMG[key][0]).convert("RGB")
    bw, bh = 980, 900
    r = min(bw / im.size[0], bh / im.size[1])
    return im.resize((int(im.size[0] * r), int(im.size[1] * r)), Image.LANCZOS)

for s in shots:
    if s["key"] in IMG:
        if MODE == "long": s["base"] = shot_long(s["key"])
        else: s["bg"] = shot_reel_bg(s["key"]); s["fg"] = reel_fg(s["key"])
    else:
        s["base"] = card(s["key"], LONG_TITLE if s["key"] == "INTRO" else s["text"])

# ---------- static overlay ----------
static = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(static)
if MODE == "long":
    grad = Image.linear_gradient("L").resize((W, 380))
    blk = Image.new("RGBA", (W, 380), INK + (0,)); blk.putalpha(grad.point(lambda v: int(v * 0.85)))
    static.alpha_composite(blk, (0, H - 380))
    top = Image.linear_gradient("L").rotate(180).resize((W, 160))
    blk2 = Image.new("RGBA", (W, 160), (0, 0, 0, 0)); blk2.putalpha(top.point(lambda v: int(v * 0.45)))
    static.alpha_composite(blk2, (0, 0))
    lg = logo(56); static.alpha_composite(lg, (44, 36))
else:
    lg = logo(96); static.alpha_composite(lg, ((W - lg.size[0]) // 2, 90))
    f = F(800, 84); y = 250
    for ln in REEL_TITLE.split("\n"):
        tw = f.getlength(ln); sd.text(((W - tw) / 2, y), ln, font=f, fill="white", stroke_width=3, stroke_fill=INK); y += 104
    sd.rectangle((W / 2 - 80, y + 18, W / 2 + 80, y + 30), fill=VERM)
    f2 = F(600, 40); s2 = "bachkhoatrithuc.com"; tw = f2.getlength(s2); x0 = (W - tw) / 2; y0 = 1790
    sd.rounded_rectangle((x0 - 30, y0 - 14, x0 + tw + 30, y0 + 60), 36, fill=VERM)
    sd.text((x0, y0), s2, font=f2, fill="white")

# ---------- subtitles ----------
subs = []
if MODE == "long":
    SF = F(600, 46); MAXW = 1500; MAXL = 2
else:
    SF = F(800, 60); MAXW = 940; MAXL = 3
for it in items:
    if it["key"] in ("CH",) or (MODE == "long" and it["key"] == "OUTRO") or (MODE == "reel" and it["key"] == "END"):
        continue
    parts = chunks(it["text"], SF, MAXW, MAXL)
    tot = sum(len(p) for p in parts); t0 = it["vstart"]
    for p in parts:
        d = it["dur"] * len(p) / tot
        lines = wrap(p, SF, MAXW); lh = int(SF.size * 1.3)
        im = Image.new("RGBA", (W, lh * len(lines) + 60), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
        bw = max(SF.getlength(l) for l in lines) + 70
        dd.rounded_rectangle(((W - bw) / 2, 0, (W + bw) / 2, lh * len(lines) + 40), 28, fill=INK + ((225,) if MODE == "reel" else (175,)))
        for j, l in enumerate(lines):
            dd.text(((W - SF.getlength(l)) / 2, 20 + j * lh), l, font=SF, fill="white",
                    stroke_width=2 if MODE == "long" else 0, stroke_fill=(0, 0, 0))
        y = (H - 70 - im.size[1]) if MODE == "long" else 1460
        subs.append((t0, t0 + d, im, y)); t0 += d

credits = {}
if MODE == "long":
    cf = F(500, 22)
    for k, (p, c, m) in IMG.items():
        s = "Ảnh: " + c; im = Image.new("RGBA", (int(cf.getlength(s)) + 30, 40), (0, 0, 0, 0))
        ImageDraw.Draw(im).rounded_rectangle((0, 0) + (im.size[0] - 1, 39), 20, fill=(0, 0, 0, 110))
        ImageDraw.Draw(im).text((15, 7), s, font=cf, fill=(255, 255, 255, 220)); credits[k] = im
    chlabels = {}
    cur = None
    for s in shots:
        if s["key"] == "CH": cur = s["text"].replace("\n", " · ")
        s["chapter"] = cur
    lf = F(600, 24)
    def chip(text):
        im = Image.new("RGBA", (int(lf.getlength(text)) + 36, 44), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, im.size[0] - 1, 43), 22, fill=VERM + (235,)); d.text((18, 8), text, font=lf, fill="white"); return im

# ---------- frame renderer ----------
def ease(x): return 0.5 - 0.5 * math.cos(math.pi * min(1, max(0, x)))

def shot_frame(si, t):
    s = shots[si]; p = (t - s["start"]) / max(0.1, s["end"] - s["start"]); p = min(1.0, max(0.0, p))
    if "base" in s:
        b = s["base"]
        z = 1.0 + 0.09 * p if si % 2 == 0 else 1.09 - 0.09 * p   # zoom in / out
        cw, ch = W / z, H / z
        cx = BW / 2 + (BW - cw) / 2 * (0.25 if si % 3 == 0 else -0.25 if si % 3 == 1 else 0) * (p - 0.5)
        cy = BH / 2
        box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
        return b.resize((W, H), Image.BILINEAR, box=box)
    # reel image shot
    fr = s["bg"].copy(); fg = s["fg"]
    z = 1.0 + 0.10 * p
    cw, ch = fg.size[0] / z, fg.size[1] / z
    box = ((fg.size[0] - cw) / 2, (fg.size[1] - ch) / 2, (fg.size[0] + cw) / 2, (fg.size[1] + ch) / 2)
    im = rounded(fg.resize(fg.size, Image.BILINEAR, box=box), 30)
    x = (W - fg.size[0]) // 2; y = 520 + (900 - fg.size[1]) // 2
    fr.paste(im, (x, y), im)
    return fr

XF = 0.6
si = 0
pipe = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                         "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", f"/tmp/work/v/{VID}_video.mp4"], stdin=subprocess.PIPE)
nf = int(TOTAL * FPS)
for n in range(nf):
    t = n / FPS
    while si + 1 < len(shots) and t >= shots[si + 1]["start"]: si += 1
    fr = shot_frame(si, t)
    if si > 0 and t - shots[si]["start"] < XF:
        fr = Image.blend(shot_frame(si - 1, t), fr, ease((t - shots[si]["start"]) / XF))
    s = shots[si]
    is_card = s["key"] not in IMG
    fr = fr.convert("RGBA")
    if not (is_card and MODE == "reel"):
        if MODE == "reel" or not is_card:
            fr.alpha_composite(static)
        if MODE == "long" and not is_card:
            c = credits[s["key"]]; fr.alpha_composite(c, (W - c.size[0] - 30, 30))
            if s.get("chapter"):
                ch_ = chip(s["chapter"]); fr.alpha_composite(ch_, (44, 108))
        for (a, b, im, y) in subs:
            if a - 0.05 <= t < b + 0.15:
                al = min(1, (t - a + 0.05) / 0.15, (b + 0.15 - t) / 0.15)
                if al < 1:
                    im2 = im.copy(); im2.putalpha(im.getchannel("A").point(lambda v: int(v * al))); im = im2
                if MODE == "long" and is_card:  # intro card: subtitle bottom
                    pass
                fr.alpha_composite(im, (0, int(y)))
                break
    # fade out only: first frame must be the title card (no black cover on FB/YouTube)
    if t > TOTAL - 0.8:
        k = min(1, (TOTAL - t) / 0.8)
        fr = Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 255)), fr, max(0, k))
    pipe.stdin.write(fr.convert("RGB").tobytes())
    if n % 250 == 0: print(f"{n}/{nf}", flush=True)
pipe.stdin.close(); pipe.wait()

# ---------- audio ----------
SR = sf.info(items[0]["wav"]).samplerate
voice = np.zeros(int((TOTAL + 1) * SR), dtype=np.float32)
for it in items:
    a, sr = sf.read(it["wav"], dtype="float32"); assert sr == SR
    i = int(it["vstart"] * SR); voice[i:i + len(a)] += a
sf.write(f"/tmp/work/v/{VID}_voice.wav", voice[:int(TOTAL * SR)], SR)
subprocess.run(["python3", "/tmp/work/music.py", str(TOTAL), MODE, f"/tmp/work/v/{VID}_music.wav", str(sum(map(ord, VID)))], check=True)
mv = "0.55" if MODE == "reel" else "0.45"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"/tmp/work/v/{VID}_video.mp4", "-i", f"/tmp/work/v/{VID}_voice.wav", "-i", f"/tmp/work/v/{VID}_music.wav",
    "-filter_complex",
    f"[1:a]aresample=44100,aformat=channel_layouts=stereo,highpass=f=70,acompressor=threshold=0.1:ratio=3,asplit[v1][v2];"
    f"[2:a]aecho=0.8:0.6:70|140:0.25|0.15,volume={mv}[m];"
    f"[m][v1]sidechaincompress=threshold=0.02:ratio=8:attack=30:release=600[md];"
    f"[v2][md]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11[a]",
    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT], check=True)
print("done", OUT)

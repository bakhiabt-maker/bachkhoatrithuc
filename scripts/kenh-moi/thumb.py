"""Ảnh bìa video bắt mắt: ảnh thật sáng + chữ to + màu kênh (không nền đen)."""
import json, math, random
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter, ImageEnhance
ROOT = "/home/user/bachkhoatrithuc"
B = json.load(open(f"{ROOT}/brand/kenh-moi/src/brand.json"))
IMGD = f"{ROOT}/media/kenh-moi/img"
F = lambda w, s: ImageFont.truetype(f"/tmp/fonts/BVP-{w}.ttf", int(s))
hx = lambda h: tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
INK = (20, 24, 32)

def pal(ch):
    c = B[ch]; return hx(c["main"]), hx(c["deep"]), hx(c["hi"]), hx(c["pop"])

def pop_photo(k, size):
    im = Image.open(f"{IMGD}/{k}.jpg").convert("RGB"); im = ImageOps.fit(im, size, Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(1.25); im = ImageEnhance.Contrast(im).enhance(1.08)
    return ImageEnhance.Brightness(im).enhance(1.05)

def sunburst(W, H, main, deep, cx, cy, n=22):
    im = Image.new("RGB", (W, H), main); d = ImageDraw.Draw(im); R = 2 * max(W, H)
    for i in range(n):
        a0 = 2 * math.pi * i / n; a1 = a0 + math.pi / n
        d.polygon([(cx, cy), (cx + R * math.cos(a0), cy + R * math.sin(a0)), (cx + R * math.cos(a1), cy + R * math.sin(a1))], fill=deep)
    glow = Image.new("L", (W, H), 0); ImageDraw.Draw(glow).ellipse((cx - W * .45, cy - W * .45, cx + W * .45, cy + W * .45), fill=150)
    glow = glow.filter(ImageFilter.GaussianBlur(W * .12))
    return Image.composite(Image.new("RGB", (W, H), main), im, glow).convert("RGBA")

def card(photo, border, rot, shadow=True):
    w, h = photo.size; c = Image.new("RGBA", (w + 2 * border, h + 2 * border), (255, 255, 255, 255)); c.paste(photo, (border, border))
    out = Image.new("RGBA", (c.width + 80, c.height + 80), (0, 0, 0, 0))
    if shadow:
        s = Image.new("RGBA", out.size, (0, 0, 0, 0)); ImageDraw.Draw(s).rectangle((50, 55, 50 + c.width, 55 + c.height), fill=(0, 0, 0, 110))
        out.alpha_composite(s.filter(ImageFilter.GaussianBlur(14)))
    out.alpha_composite(c, (40, 40)); return out.rotate(rot, Image.BICUBIC, expand=True)

def text_line(im, xy, t, font, fill, stroke, sw, anchor="la", shadow=True):
    d = ImageDraw.Draw(im)
    if shadow: d.text((xy[0] + sw * .9, xy[1] + sw * 1.1), t, font=font, fill=(0, 0, 0, 120), anchor=anchor, stroke_width=sw, stroke_fill=(0, 0, 0, 120))
    d.text(xy, t, font=font, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=stroke)

def fit_font(t, w, maxs, mins=40, kind="Black"):
    s = maxs
    while s > mins and F(kind, s).getlength(t) > w: s -= 4
    return F(kind, s)

def badge(im, ch, xy, h):
    name = B[ch]["name"].upper(); main, deep, hi, pop = pal(ch)
    mark = Image.open(f"{ROOT}/brand/kenh-moi/{ch}/watermark.png").convert("RGBA").resize((h - 12, h - 12), Image.LANCZOS)
    f = F("Black", h * .46); w = int(f.getlength(name)) + h + 36
    d = ImageDraw.Draw(im); x, y = xy
    d.rounded_rectangle((x + 4, y + 6, x + w + 4, y + h + 6), h // 2, fill=(0, 0, 0, 90))
    d.rounded_rectangle((x, y, x + w, y + h), h // 2, fill=(255, 255, 255))
    im.alpha_composite(mark, (x + 6, y + 6)); d.text((x + h + 8, y + h / 2), name, font=f, fill=deep, anchor="lm")

def sticker(im, text, center, r, color, rot=-12):
    s = Image.new("RGBA", (r * 2 + 20, r * 2 + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    pts = []
    for i in range(36):
        a = 2 * math.pi * i / 36; rr = r if i % 2 == 0 else r * .9
        pts.append((r + 10 + rr * math.cos(a), r + 10 + rr * math.sin(a)))
    d.polygon(pts, fill=color); d.ellipse((10 + r * .17, 10 + r * .17, 10 + r * 1.83, 10 + r * 1.83), outline=(255, 255, 255), width=max(3, r // 22))
    lines = text.split("\n"); f = F("Black", r * (.42 if len(lines) == 1 else .33)); lh = f.size * 1.22
    for i, l in enumerate(lines):
        d.text((r + 10, r + 10 + (i - (len(lines) - 1) / 2) * lh), l, font=f, fill="white", anchor="mm")
    s = s.rotate(rot, Image.BICUBIC, expand=True); im.alpha_composite(s, (int(center[0] - s.width / 2), int(center[1] - s.height / 2)))

def make(spec, ch, W, H):
    """spec: {lines:[l1,l2,..], hl: index highlighted, photos:[keys], sticker:"MẸO\\nHAY", big: optional '7'}"""
    main, deep, hi, pop = pal(ch); vertical = H > W
    if not vertical:
        im = sunburst(W, H, main, deep, W * .78, H * .5)
        ph = spec["photos"]
        if len(ph) >= 4:
            cw, chh = int(W * .25), int(H * .36); pos = [(.50, .06, -4), (.76, .04, 5), (.51, .50, 4), (.75, .52, -5)]
            for k, (px, py, rot) in zip(ph[:4], pos):
                c = card(pop_photo(k, (cw, chh)), 10, rot); im.alpha_composite(c, (int(W * px) - 40, int(H * py) - 30))
        else:
            c = card(pop_photo(ph[0], (int(W * .50), int(H * .78))), 14, -4); im.alpha_composite(c, (int(W * .47), int(H * .06)))
        # left text panel
        x0 = int(W * .045); maxw = W * .50
        badge(im, ch, (x0, int(H * .045)), int(H * .085))
        lines = list(spec["lines"]); ty = H * .2; hl = spec.get("hl", -1)
        if spec.get("big"):
            fb = F("Black", H * .48); bw = fb.getlength(spec["big"])
            text_line(im, (x0, H * .17), spec["big"], fb, hi, INK, 12)
            sx = x0 + bw + 28; side = spec.get("side", [])
            for j, l in enumerate(side):
                f = fit_font(l, maxw - bw - 28, H * .17)
                text_line(im, (sx, H * .22 + j * H * .2), l, f, "white", INK, max(6, f.size // 12))
            ty = H * .73
        for i, l in enumerate(lines):
            f = fit_font(l, maxw, H * (.20 if len(lines) <= 2 else .145), kind="Black")
            if i == hl:
                w = f.getlength(l); d = ImageDraw.Draw(im)
                d.rounded_rectangle((x0 - 14, ty - 8, x0 + w + 18, ty + f.size * 1.25), 14, fill=pop)
                text_line(im, (x0, ty), l, f, "white", INK, 0, shadow=False)
            else:
                text_line(im, (x0, ty), l, f, "white" if i % 2 == 0 else hi, INK, max(6, f.size // 12))
            ty += f.size * 1.28
        if spec.get("sticker"): sticker(im, spec["sticker"], (W * .9, H * .82), int(H * .13), pop)
    else:
        im = sunburst(W, H, main, deep, W * .5, H * .38)
        ph = spec["photos"]
        c = card(pop_photo(ph[0], (int(W * .80), int(W * .80))), 18, -3); im.alpha_composite(c, (int(W / 2 - c.width / 2), int(H * .12)))
        if len(ph) > 1:
            c2 = card(pop_photo(ph[1], (int(W * .36), int(W * .36))), 12, 7); im.alpha_composite(c2, (int(W * .62), int(H * .36)))
        badge(im, ch, (int(W * .06), int(H * .04)), int(H * .05))
        lines = spec.get("vlines", spec["lines"]); ty = H * .615
        for i, l in enumerate(lines):
            f = fit_font(l, W * .9, H * .095, kind="Black")
            if i == spec.get("hl", -1):
                w = f.getlength(l); d = ImageDraw.Draw(im)
                d.rounded_rectangle((W / 2 - w / 2 - 24, ty - 10, W / 2 + w / 2 + 24, ty + f.size * 1.25), 20, fill=pop)
                text_line(im, (W / 2, ty), l, f, "white", INK, 0, anchor="mt", shadow=False)
            else:
                text_line(im, (W / 2, ty), l, f, "white" if i % 2 == 0 else hi, INK, max(7, f.size // 11), anchor="mt")
            ty += f.size * 1.3
        if spec.get("sticker"): sticker(im, spec["sticker"], (W * .2, H * .47), int(W * .13), pop, rot=10)
    return im

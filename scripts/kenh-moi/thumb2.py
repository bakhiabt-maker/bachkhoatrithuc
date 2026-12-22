"""Ảnh bìa kiểu 2 (user 22/12): ảnh thật tràn khung, chữ thật to, vòng tròn đỏ + mũi tên, gây tò mò.
spec: {lines:[...], hl: dòng nền đỏ, bg: ảnh nền, focus:(x,y) điểm giữa ảnh nền (0..1),
       circle:(x,y,r) vòng đỏ trên khung (0..1, r theo H), insets:[ảnh nhỏ], sticker:"..", big:"5"}"""
import math
from PIL import Image, ImageDraw, ImageEnhance, ImageOps
import thumb as T

YEL = (255, 226, 26)
RED = (235, 30, 45)


def photo(k, size, focus=(.5, .5)):
    im = Image.open(f"{T.IMGD}/{k}.jpg").convert("RGB")
    im = ImageOps.fit(im, size, Image.LANCZOS, centering=focus)
    im = ImageEnhance.Color(im).enhance(1.35)
    im = ImageEnhance.Contrast(im).enhance(1.12)
    return ImageEnhance.Brightness(im).enhance(1.08).convert("RGBA")


def ring(im, cx, cy, r, w):
    d = ImageDraw.Draw(im)
    d.ellipse((cx - r + 4, cy - r + 6, cx + r + 4, cy + r + 6), outline=(0, 0, 0, 110), width=w)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=RED, width=w)


def arrow(im, p0, p1, w):
    d = ImageDraw.Draw(im)
    a = math.atan2(p1[1] - p0[1], p1[0] - p0[0]); L = w * 3.2
    tip = p1; base = (p1[0] - L * math.cos(a), p1[1] - L * math.sin(a))
    left = (base[0] + L * .6 * math.cos(a + math.pi / 2), base[1] + L * .6 * math.sin(a + math.pi / 2))
    right = (base[0] - L * .6 * math.cos(a + math.pi / 2), base[1] - L * .6 * math.sin(a + math.pi / 2))
    for off, col in (((5, 7), (0, 0, 0, 110)), ((0, 0), RED)):
        sh = lambda p: (p[0] + off[0], p[1] + off[1])
        d.line([sh(p0), sh(base)], fill=col, width=w)
        d.polygon([sh(tip), sh(left), sh(right)], fill=col)


def panel(W, H, pts, main, deep):
    """Mảng màu kênh có tia nắng mờ, cắt theo đa giác pts."""
    sb = T.sunburst(W, H, main, deep, W * .2, H * .5, n=26)
    mask = Image.new("L", (W, H), 0); ImageDraw.Draw(mask).polygon(pts, fill=255)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0)); out.paste(sb, (0, 0), mask)
    edge = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(edge).line(pts[1:3], fill="white", width=10)
    out.alpha_composite(edge)
    return out


def lines_block(im, lines, hl, x, y, maxw, size, anchor="la", color2=YEL):
    d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        f = T.fit_font(l, maxw, size)
        w = f.getlength(l)
        if i == hl:
            x0 = x if anchor[0] == "l" else x - w / 2
            d.rounded_rectangle((x0 - 16, y - 6, x0 + w + 16, y + f.size * 1.22), 16, fill=RED)
            T.text_line(im, (x, y), l, f, "white", T.INK, max(5, f.size // 16), anchor=anchor)
        else:
            T.text_line(im, (x, y), l, f, "white" if i % 2 == 0 else color2, T.INK, max(7, f.size // 10), anchor=anchor)
        y += f.size * 1.27
    return y


def make(spec, ch, W, H):
    main, deep, hi, pop = T.pal(ch)
    im = photo(spec["bg"], (W, H), spec.get("focus", (.5, .5)))
    if W > H:
        pw = W * .53
        im.alpha_composite(panel(W, H, [(0, 0), (pw, 0), (pw - W * .09, H), (0, H)], main, deep))
        x0 = int(W * .04)
        T.badge(im, ch, (x0, int(H * .04)), int(H * .075))
        y = H * .17; maxw = pw - W * .13
        if spec.get("big"):
            fb = T.F("Black", H * .5); bw = fb.getlength(spec["big"])
            T.text_line(im, (x0, H * .12), spec["big"], fb, YEL, T.INK, 14)
            for j, l in enumerate(spec.get("side", [])):
                f = T.fit_font(l, maxw - bw - 20, H * .16)
                T.text_line(im, (x0 + bw + 22, H * .19 + j * H * .19), l, f, "white", T.INK, max(7, f.size // 10))
            y = H * .70
        lines_block(im, spec["lines"], spec.get("hl", -1), x0, y, maxw, H * (.18 if len(spec["lines"]) <= 2 else .165))
        ins = spec.get("insets", [])
        for j, k in enumerate(ins[:2]):
            s = int(H * .34); c = T.card(photo(k, (s, s)), 9, (-6, 5)[j])
            cx, cy = (W * .80, H * .62) if j == 0 else (W * .62, H * .66)
            im.alpha_composite(c, (int(cx - c.width / 2), int(cy - c.height / 2)))
            if j == 0 and spec.get("ring_inset"): ring(im, int(cx), int(cy), int(s * .62), 12)
        if spec.get("circle"):
            cx, cy, r = spec["circle"]; cx, cy, r = int(W * cx), int(H * cy), int(H * r)
            ring(im, cx, cy, r, 13)
            ax = cx - r - W * .13; ay = cy + (H * .18 if cy < H * .5 else -H * .18)
            arrow(im, (max(int(pw - W * .05), int(ax)), int(ay)), (int(cx - r * .8), int(cy + (r * .5 if cy < H * .5 else -r * .5))), 16)
        if spec.get("sticker"): T.sticker(im, spec["sticker"], (W * .88, H * .2), int(H * .14), RED, rot=10)
    else:
        top = H * .60
        im.alpha_composite(panel(W, H, [(0, H), (0, top + H * .03), (W, top - H * .03), (W, H)], main, deep))
        T.badge(im, ch, (int(W * .06), int(H * .035)), int(H * .045))
        if spec.get("vcircle"):
            cx, cy, r = spec["vcircle"]; ring(im, int(W * cx), int(H * cy), int(W * r), 14)
        ins = spec.get("insets", [])
        if ins:
            s = int(W * .36); c = T.card(photo(ins[0], (s, s)), 12, 6)
            im.alpha_composite(c, (int(W * .60), int(top - c.height * .78)))
        lines = spec.get("vlines", spec["lines"])
        lines_block(im, lines, spec.get("vhl", spec.get("hl", -1)), W / 2, top + H * .06, W * .9, H * .09, anchor="mt")
        if spec.get("sticker"): T.sticker(im, spec["sticker"], (W * .2, top - H * .07), int(W * .14), RED, rot=-10)
    return im.convert("RGB")

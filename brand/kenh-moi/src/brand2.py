"""Bộ nhận diện v2 (bắt mắt): nền màu sáng tia nắng, ảnh thật, chữ to. Chạy: python3 brand/kenh-moi/src/brand2.py"""
import sys, json
sys.path.insert(0, "/home/user/bachkhoatrithuc/scripts/kenh-moi")
import thumb as T
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
ROOT = T.ROOT; B = T.B
PH = {
 "hieu-doi": ["stopwatch_1", "b-banknotes_2", "handshake_1", "cooking_3", "classroom_3", "coffee2_1"],
 "doi-co-gi-hay": ["b-lantern_1", "b-streetfood_1", "b-travel_2", "b-festival_2", "b-travel_3", "vendor2_1"],
 "mot-chut-tri-thuc": ["b-galaxy_3", "b-globe_1", "b-microscope_2", "b-map_3", "b-books_2", "b-galaxy_2"],
 "mo-mang": ["b-map_1", "b-books_1", "b-museum_2", "b-globe_3", "b-travel_1", "b-microscope_1"],
}
SLOGAN = {"hieu-doi": "Hiểu thêm một chút, sống khéo hơn một chút", "doi-co-gi-hay": "Đời có bao điều hay, xem là mê",
          "mot-chut-tri-thuc": "Mỗi ngày một chút, giỏi lên mỗi ngày", "mo-mang": "Mở mang đầu óc, nhìn rộng thế giới"}

def icon_only(ch):
    """Avatar v1 (flat bright bg + icon) -> RGBA icon with bg removed."""
    a = Image.open(f"{ROOT}/brand/kenh-moi/{ch}/avatar-v1.png").convert("RGBA"); arr = np.array(a).astype(int)
    bg = arr[5, 5, :3]; diff = np.abs(arr[..., :3] - bg).sum(-1)
    arr[..., 3] = np.where(diff < 30, 0, 255); return Image.fromarray(arr.astype("uint8"))

def avatar(ch, S=1024):
    main, deep, hi, pop = T.pal(ch)
    im = T.sunburst(S, S, main, deep, S / 2, S / 2, n=18)
    d = ImageDraw.Draw(im); r = S * .40
    sh = Image.new("RGBA", (S, S), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((S/2 - r + 10, S/2 - r + 18, S/2 + r + 10, S/2 + r + 18), fill=(0, 0, 0, 90))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
    d.ellipse((S/2 - r, S/2 - r, S/2 + r, S/2 + r), fill=(255, 255, 255), outline=hi, width=int(S * .025))
    ic = icon_only(ch); ic = ic.crop(ic.getbbox()); k = (S * .52) / max(ic.size); ic = ic.resize((int(ic.width * k), int(ic.height * k)), Image.LANCZOS)
    # icon on white: recolor white parts of icon to main so it shows
    arr = np.array(ic).astype(int); wh = (arr[..., :3].min(-1) > 225) & (arr[..., 3] > 0)
    arr[wh, :3] = main; ic = Image.fromarray(arr.astype("uint8"))
    im.alpha_composite(ic, (int(S/2 - ic.width/2), int(S/2 - ic.height/2)))
    return im

def name_block(im, ch, cx, cy, maxw, size, tag=True):
    main, deep, hi, pop = T.pal(ch); name = B[ch]["name"].upper()
    f = T.fit_font(name, maxw, size); T.text_line(im, (cx, cy), name, f, "white", T.INK, max(8, f.size // 11), anchor="mm")
    if tag:
        t = SLOGAN[ch]; ft = T.F("Black", f.size * .36)
        while ft.getlength(t) > maxw * .95: ft = T.F("Black", ft.size - 2)
        w = ft.getlength(t); y = cy + f.size * .62; d = ImageDraw.Draw(im)
        d.rounded_rectangle((cx - w/2 - 30, y + 6, cx + w/2 + 34, y + ft.size * 1.55 + 6), ft.size, fill=(0, 0, 0, 80))
        d.rounded_rectangle((cx - w/2 - 34, y, cx + w/2 + 30, y + ft.size * 1.55), ft.size, fill=hi)
        d.text((cx, y + ft.size * .77), t, font=ft, fill=T.INK, anchor="mm")

def strip(im, ch, cy, h, xs, rots):
    for k, x, r in zip(PH[ch], xs, rots):
        c = T.card(T.pop_photo(k, (int(h * 1.33), h)), max(8, h // 30), r); im.alpha_composite(c, (int(x - c.width / 2), int(cy - c.height / 2)))

def yt_banner(ch):
    W, H = 2560, 1440; main, deep, hi, pop = T.pal(ch)
    im = T.sunburst(W, H, main, deep, W / 2, H / 2, n=28)
    for k, (x, y, r, h) in zip(PH[ch][4:6], [(420, 330, 5, 300), (2140, 1110, -5, 300)]):
        c = T.card(T.pop_photo(k, (int(h * 1.33), h)), 10, r); im.alpha_composite(c, (int(x - c.width/2), int(y - c.height/2)))
    strip(im, ch, H / 2, 320, [250, 580, 1980, 2310], [-6, 4, -4, 6])
    name_block(im, ch, W / 2, H / 2 - 28, 1080, 200)
    return im

def fb_cover(ch):
    W, H = 1640, 624; main, deep, hi, pop = T.pal(ch)
    im = T.sunburst(W, H, main, deep, W / 2, H * .3, n=24)
    xs = [250, 540, 820, 1100, 1390]; rots = [-6, 4, -3, 5, -5]
    for k, x, r in zip(PH[ch][:5], xs, rots):
        c = T.card(T.pop_photo(k, (300, 225)), 9, r); im.alpha_composite(c, (int(x - c.width / 2), int(H * .74 - c.height / 2)))
    name_block(im, ch, W / 2, H * .2, 1100, 150)
    return im

def yt_watermark(ch):
    a = avatar(ch, 300); m = Image.new("L", (300, 300), 0); ImageDraw.Draw(m).ellipse((0, 0, 299, 299), fill=255); a.putalpha(m); return a

if __name__ == "__main__":
    import os
    for ch in PH:
        o = f"{ROOT}/brand/kenh-moi/{ch}"
        if not os.path.exists(f"{o}/avatar-v1.png"): os.rename(f"{o}/avatar.png", f"{o}/avatar-v1.png")
        icon_src = f"{o}/avatar-v1.png"
        avatar.__globals__["ROOT"] = ROOT
    for ch in PH:
        o = f"{ROOT}/brand/kenh-moi/{ch}"
        avatar_img = avatar(ch).convert("RGB"); avatar_img.save(f"{o}/avatar.png")
        yt_banner(ch).convert("RGB").save(f"{o}/yt-banner.png")
        fb_cover(ch).convert("RGB").save(f"{o}/fb-cover.png")
        yt_watermark(ch).save(f"{o}/watermark-tron.png")
        print(ch, "ok")

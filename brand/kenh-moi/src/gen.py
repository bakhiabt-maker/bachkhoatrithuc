import json, os
C = {
 "hieu-doi": dict(name="Hiểu Đời", up="HIỂU ĐỜI", tag="HIỂU THÊM · SỐNG KHÉO HƠN",
   topics="Kỹ năng sống · Bài học xã hội · Kiến thức thực tế", bg1="#14684F", bg2="#0A2E24", acc="#F4B63F", soft="#FFE3A3", base="#0F4C3A",
   mark='<rect width="64" height="64" rx="16" fill="#0F4C3A"/><circle cx="32" cy="26" r="15" fill="#FFF4DC"/><path d="M25 37h14v6H25z" fill="#FFF4DC"/><rect x="25" y="45" width="14" height="4" rx="2" fill="#F4B63F"/><rect x="28" y="51" width="8" height="3.5" rx="1.75" fill="#F4B63F"/><path d="M32 39V25" stroke="#0F4C3A" stroke-width="2.4" stroke-linecap="round"/><path d="M32 32C26.5 31.5 23.5 27 24.5 21.5C29.5 21.5 33 25.5 32 32Z" fill="#14684F"/><path d="M32 27.5C36.5 27 39.5 23 38.8 18C34.5 18.2 31.3 21.8 32 27.5Z" fill="#F4B63F"/>'),
 "doi-co-gi-hay": dict(name="Đời Có Gì Hay", up="ĐỜI CÓ GÌ HAY", tag="KHÁM PHÁ · ĐỜI SỐNG QUANH TA",
   topics="Chuyện lạ · Phong tục · Ẩm thực · Thế giới quanh ta", bg1="#4A1F5C", bg2="#1E0F2B", acc="#FF5A36", soft="#FFD23F", base="#2B1640",
   mark='<rect width="64" height="64" rx="16" fill="#2B1640"/><circle cx="28" cy="28" r="14" fill="#3D2257" stroke="#FFF1E6" stroke-width="5"/><path d="M38.5 38.5L50 50" stroke="#FF5A36" stroke-width="7.5" stroke-linecap="round"/><path d="M28 18Q29.3 26.7 38 28Q29.3 29.3 28 38Q26.7 29.3 18 28Q26.7 26.7 28 18Z" fill="#FFD23F"/>'),
 "mot-chut-tri-thuc": dict(name="Một Chút Tri Thức", up="MỘT CHÚT TRI THỨC", tag="MỖI NGÀY · MỘT CHÚT HIỂU BIẾT",
   topics="Khoa học · Lịch sử · Địa lý · Hỏi đáp phổ thông", bg1="#5B2EDB", bg2="#1A1240", acc="#3EE0B5", soft="#B9F5E4", base="#5B2EDB",
   mark='<rect width="64" height="64" rx="16" fill="#5B2EDB"/><path d="M32 8C32 8 14 28 14 40A18 18 0 0 0 50 40C50 28 32 8 32 8Z" fill="#3EE0B5"/><path d="M32 38C28.5 35.2 24.5 34.6 21 35.2V46.5C24.5 46 28.5 46.6 32 49Z" fill="#FFFFFF"/><path d="M32 38C35.5 35.2 39.5 34.6 43 35.2V46.5C39.5 46 35.5 46.6 32 49Z" fill="#E6DDFF"/><circle cx="32" cy="27" r="3.2" fill="#5B2EDB"/>'),
 "mo-mang": dict(name="Mở Mang", up="MỞ MANG", tag="MỖI TẬP · MỘT CHÂN TRỜI",
   topics="Chuyên đề · Phân tích · Bình luận có tư liệu", bg1="#0B7A75", bg2="#062F3A", acc="#FFB020", soft="#FFE2A6", base="#0B5D66",
   mark='<rect width="64" height="64" rx="16" fill="#0B5D66"/><path d="M20 52L44 52L56 62L8 62Z" fill="#FFB020" opacity=".35"/><rect x="20" y="13" width="24" height="39" rx="2" fill="#FFB020"/><path d="M20 13L11 18V47L20 52Z" fill="#FFF4DC"/><path d="M44 13L53 18V47L44 52Z" fill="#BFE9E4"/><path d="M32 21Q33.3 29.7 42 31Q33.3 32.3 32 41Q30.7 32.3 22 31Q30.7 29.7 32 21Z" fill="#0B5D66"/>'),
}
CSS = open('/home/user/bachkhoatrithuc/brand/src/common.css').read().split('\n')[0]
def svg(m, s): return f'<svg width="{s}" height="{s}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">{m}</svg>'
def bg(c): return f'''<div style="position:absolute;inset:0;background:radial-gradient(circle at 85% 20%,{c['acc']}55,transparent 32%),radial-gradient(circle at 10% 90%,{c['soft']}2e,transparent 35%),linear-gradient(135deg,{c['bg1']},{c['bg2']})"></div><div style="position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.05) 1px,transparent 1px);background-size:64px 64px"></div>'''
head = f'<html><head><meta charset=utf-8><style>{CSS}*{{margin:0;box-sizing:border-box}}body{{font-family:"Be Vietnam Pro",sans-serif;overflow:hidden}}</style></head>'

AV = {
 "hieu-doi": ("#22A869", '<circle cx="32" cy="26" r="15" fill="#FFF8E6"/><path d="M25 37h14v6H25z" fill="#FFF8E6"/><rect x="25" y="45" width="14" height="4" rx="2" fill="#F4B63F"/><rect x="28" y="51" width="8" height="3.5" rx="1.75" fill="#F4B63F"/><path d="M32 39V25" stroke="#22A869" stroke-width="2.4" stroke-linecap="round"/><path d="M32 32C26.5 31.5 23.5 27 24.5 21.5C29.5 21.5 33 25.5 32 32Z" fill="#1E8F57"/><path d="M32 27.5C36.5 27 39.5 23 38.8 18C34.5 18.2 31.3 21.8 32 27.5Z" fill="#F4B63F"/>'),
 "doi-co-gi-hay": ("#FF6A3D", '<circle cx="28" cy="28" r="14" fill="#FFF1E6" stroke="#FFFFFF" stroke-width="5"/><path d="M38.5 38.5L50 50" stroke="#FFD23F" stroke-width="7.5" stroke-linecap="round"/><path d="M28 18Q29.3 26.7 38 28Q29.3 29.3 28 38Q26.7 29.3 18 28Q26.7 26.7 28 18Z" fill="#FF6A3D"/>'),
 "mot-chut-tri-thuc": ("#7B4DFF", '<path d="M32 8C32 8 14 28 14 40A18 18 0 0 0 50 40C50 28 32 8 32 8Z" fill="#3EE0B5"/><path d="M32 38C28.5 35.2 24.5 34.6 21 35.2V46.5C24.5 46 28.5 46.6 32 49Z" fill="#FFFFFF"/><path d="M32 38C35.5 35.2 39.5 34.6 43 35.2V46.5C39.5 46 35.5 46.6 32 49Z" fill="#EDE6FF"/><circle cx="32" cy="27" r="3.2" fill="#7B4DFF"/>'),
 "mo-mang": ("#14B3A9", '<path d="M20 52L44 52L56 62L8 62Z" fill="#FFB020" opacity=".45"/><rect x="20" y="13" width="24" height="39" rx="2" fill="#FFB020"/><path d="M20 13L11 18V47L20 52Z" fill="#FFF8E6"/><path d="M44 13L53 18V47L44 52Z" fill="#D6F5F2"/><path d="M32 21Q33.3 29.7 42 31Q33.3 32.3 32 41Q30.7 32.3 22 31Q30.7 29.7 32 21Z" fill="#14B3A9"/>'),
}
def avsvg(k, s, rx=16): bg, inner = AV[k]; return f'<svg width="{s}" height="{s}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="{rx}" fill="{bg}"/>{('<g transform="translate(6.4 6) scale(0.8)">'+inner+'</g>') if rx==0 else inner}</svg>'
out = {}
for k,c in C.items():
    n=len(c['up']); big = 140 if n<=9 else (120 if n<=13 else 104)
    pages = {
    'avatar': (1024,1024, f'<body style="width:1024px;height:1024px;background:{AV[k][0]};display:grid;place-items:center">{avsvg(k,1024,0)}</body>'),
    'yt-banner': (2560,1440, f'''<body style="width:2560px;height:1440px;position:relative;color:#fff">{bg(c)}
<div style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);display:flex;gap:52px;align-items:center;width:1546px;justify-content:center">
<div style="flex:none">{svg(c["mark"],250)}</div><div><div style="font-weight:800;font-size:{big}px;letter-spacing:-3px;line-height:1;white-space:nowrap">{c["up"]}</div>
<div style="font-weight:500;font-size:46px;letter-spacing:12px;color:{c["soft"]};margin-top:16px;white-space:nowrap">{c["tag"]}</div></div></div></body>'''),
    'fb-cover': (1640,624, f'''<body style="width:1640px;height:624px;position:relative;color:#fff">{bg(c)}
<div style="position:absolute;left:520px;right:60px;top:130px"><div style="font-weight:800;font-size:{int(big*0.78)}px;letter-spacing:-2px;line-height:1;white-space:nowrap">{c["up"]}</div>
<div style="font-weight:500;font-size:36px;letter-spacing:9px;color:{c["soft"]};margin-top:14px">{c["tag"]}</div>
<div style="font-family:Literata,serif;font-size:34px;color:#fff;opacity:.85;margin-top:36px">{c["topics"]}</div>
<div style="font-size:24px;margin-top:26px;opacity:.7">Một kênh trong gia đình Bách Khoa Tri Thức</div></div></body>'''),
    'watermark': (300,300, f'<body style="width:300px;height:300px;background:transparent">{avsvg(k,300)}</body>'),
    'yt-thumb-mau': (1280,720, f'''<body style="width:1280px;height:720px;position:relative;color:#fff">{bg(c)}
<div style="position:absolute;left:60px;top:60px;display:flex;gap:18px;align-items:center">{svg(c["mark"],80)}<div style="font-weight:800;font-size:34px">{c["name"]}</div></div>
<div style="position:absolute;left:60px;bottom:80px;width:1100px;font-weight:800;font-size:96px;line-height:1.05;letter-spacing:-2px">TIÊU ĐỀ VIDEO<br><span style="color:{c["acc"]}">VIẾT Ở ĐÂY</span></div></body>'''),
    }
    os.makedirs(f'out/{k}', exist_ok=True)
    open(f'out/{k}/logo.svg','w').write(svg(c['mark'],512).replace('width="512" height="512" ',''))
    for p,(w,h,b) in pages.items():
        open(f'out/{k}/{p}.html','w').write(head+b+'</html>'); out.setdefault(k,[]).append([p,w,h])
json.dump(out, open('pages.json','w'))
json.dump({k:{x:c[x] for x in ('name','tag','topics','bg1','bg2','acc','soft','base')} for k,c in C.items()}, open('brand.json','w'), ensure_ascii=False, indent=1)

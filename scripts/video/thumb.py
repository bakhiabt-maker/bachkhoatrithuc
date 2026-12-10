import sys; sys.argv=["x","long","/dev/null"]
exec(open("/tmp/work/render.py").read().split("# ---------- timeline")[0])
W,H=1280,720
bg=Image.new("RGB",(W,H),INK)
g=Image.linear_gradient("L").rotate(90).resize((W,H))
bg=Image.composite(bg,Image.new("RGB",(W,H),COBALT),g)
m=Image.open(IMG["mars1"][0]).convert("RGB").resize((760,760),Image.LANCZOS)
mask=Image.new("L",m.size,0); ImageDraw.Draw(mask).ellipse((70,70,690,690),fill=255)
bg.paste(m,(W-560,-20),mask)
d=ImageDraw.Draw(bg)
lg=logo(64); bg.paste(lg,(50,40),lg)
d.text((50,170),"SAO HỎA",font=F(800,150),fill="white",stroke_width=4,stroke_fill=INK)
d.rounded_rectangle((50,360,640,460),20,fill=VERM)
d.text((78,368),"3 BÍ ẨN LỚN",font=F(800,74),fill="white")
d.text((50,500),"Nước cổ · Núi cao nhất",font=F(600,48),fill=SOFT)
d.text((50,565),"Hai mặt trăng kỳ lạ",font=F(600,48),fill=SOFT)
bg.save("/tmp/work/thumb-sao-hoa.jpg",quality=92)
# reel thumb
W,H=1080,1920

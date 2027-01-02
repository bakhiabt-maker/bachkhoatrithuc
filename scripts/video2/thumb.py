import sys, json
sys.path.insert(0,'/tmp/work')
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
import videos_w2512 as A, videos_w0101 as B0, videos as B
sys.path.insert(0,'/tmp/thumb')
from picks import LP, SP
F='/tmp/fonts/BVP800.ttf'
V={v['id']:v for v in A.V+B0.V+B.V}
LONG={
 'l1225':('BÍ ẨN',['MẶT TRĂNG','TỪ ĐÂU MÀ CÓ?']),
 'l1226':('KHẢO CỔ',['3 PHÁT HIỆN','CHẤN ĐỘNG','THẾ GIỚI']),
 'l1227':('VIỆT NAM',['KỲ QUAN','MIỀN BẮC','ĐẸP NGỠ NGÀNG']),
 'l1228':('KHOA HỌC',['NƯỚC, GIÓ, NẮNG','BIẾN THÀNH','ĐIỆN THẾ NÀO?']),
 'l1229':('KỲ DIỆU',['VƯỢT NGÀN KM','ĐỂ TRỞ VỀ','NƠI SINH RA']),
 'l1230':('THỜI TIẾT',['TIA SÉT','NÓNG HƠN','MẶT TRỜI?']),
 'l1231':('LỊCH SỬ',['CUỘC ĐUA','LÊN','VŨ TRỤ']),
 'l0101':('VŨ TRỤ',['VŨ TRỤ','BẮT ĐẦU','TỪ ĐÂU?']),
 'l0102':('LỊCH SỬ',['VÌ SAO','VUA LÝ','DỜI ĐÔ?']),
 'l0103':('THIÊN TAI',['KHI','TRÁI ĐẤT','NỔI GIẬN']),
 'l0104':('CÔNG NGHỆ',['AI HỌC','KIỂU GÌ','MÀ GIỎI VẬY?']),
 'l0105':('SỨC KHỎE',['UỐNG KHÁNG SINH','CHỮA CÚM?','SAI RỒI!']),
 'l0106':('THIÊN NHIÊN',['CÂY','ĂN THỊT','CÓ THẬT?']),
 'l0107':('BÍ ẨN',['AI ĐÃ XÂY','KIM TỰ','THÁP?']),
 'l0108':('VŨ TRỤ',['CƠN BÃO','TO HƠN','TRÁI ĐẤT!']),
 'l0109':('SƠ CỨU',['LÀM SAI','CÓ THỂ','MẤT MẠNG!']),
 'l0110':('LỊCH SỬ',['ĐẾ CHẾ','SỤP ĐỔ','VÌ ĐÂU?']),
 'l0111':('KỲ QUAN',['THÁC NƯỚC','BIẾT','ĐI LÙI?']),
 'l0112':('CÔNG NGHỆ',['BẾP TỪ','SAO KHÔNG','NÓNG TAY?']),
 'l0113':('BÍ ẨN',['CUỐN SÁCH','KHÔNG AI','ĐỌC ĐƯỢC']),
 'l0114':('ĐẠI DƯƠNG',['CÚ ĐẤM','NHANH','NHƯ ĐẠN!']),
}
def cover(im,w,h):
    return ImageOps.fit(im.convert('RGB'),(w,h),Image.LANCZOS,centering=(0.5,0.45))
def fit_font(draw,text,maxw,start):
    s=start
    while s>30:
        f=ImageFont.truetype(F,s)
        if draw.textlength(text,font=f)<=maxw: return f
        s-=4
    return ImageFont.truetype(F,s)
def stroke_text(d,xy,t,f,fill,sw):
    d.text(xy,t,font=f,fill=fill,stroke_width=sw,stroke_fill=(0,0,0))
def logo(im,x,y,s):
    d=ImageDraw.Draw(im)
    f=ImageFont.truetype(F,s)
    w=d.textlength('BÁCH KHOA TRI THỨC',font=f)
    d.rounded_rectangle((x,y,x+w+2*s*0.8,y+s*1.9),radius=int(s*0.5),fill=(20,90,200))
    d.text((x+s*0.8,y+s*0.4),'BÁCH KHOA TRI THỨC',font=f,fill='white')
def tag(im,x,y,t,s):
    d=ImageDraw.Draw(im); f=ImageFont.truetype(F,s)
    w=d.textlength(t,font=f)
    d.rounded_rectangle((x,y,x+w+s*1.2,y+s*1.6),radius=int(s*0.35),fill=(230,30,40))
    d.text((x+s*0.6,y+s*0.22),t,font=f,fill='white')
def long_thumb(k):
    v=V[k]; t,lines=LONG[k]
    mk,ins=LP[k]; main=mk if mk.startswith('/') else v['images'][mk][0]
    W,H=1280,720
    im=cover(Image.open(main),W,H)
    # left dark gradient
    g=Image.new('L',(W,1)); 
    for x in range(W): g.putpixel((x,0),int(max(0,min(235,235*(1-(x-380)/520))) if x>380 else 235))
    g=g.resize((W,H)); black=Image.new('RGB',(W,H),(5,8,20)); im=Image.composite(black,im,g)
    # insets from other articles
    others=[v['images'][x][0] for x in ins]
    for i,p in enumerate(others[:2]):
        s=250; th=cover(Image.open(p),s,s)
        m=Image.new('L',(s,s),0); ImageDraw.Draw(m).rounded_rectangle((0,0,s,s),radius=28,fill=255)
        bx,by=W-s-40, 60+i*(s+40)
        ImageDraw.Draw(im).rounded_rectangle((bx-7,by-7,bx+s+7,by+s+7),radius=34,fill='white')
        im.paste(th,(bx,by),m)
    d=ImageDraw.Draw(im)
    tag(im,50,48,t,40)
    y=150; n=len(lines)
    for i,ln in enumerate(lines):
        f=fit_font(d,ln,660 if others else 820,150 if n==3 else 160)
        col=(255,214,0) if i==n-1 else (255,255,255)
        stroke_text(d,(50,y),ln,f,col,9)
        y+=f.size*1.08
    logo(im,50,H-80,26)
    return im
def short_thumb(k):
    v=V[k]; mk,lines=SP[k]
    main=Image.open(v['images'][mk][0]).convert('RGB')
    W,H=1080,1920
    bg=cover(main,W//4,H//4).filter(ImageFilter.GaussianBlur(8)).resize((W,H))
    im=Image.blend(bg,Image.new('RGB',(W,H),(5,8,20)),0.45)
    CEN={'s0105b':(0.92,0.5),'s1226b':(0.6,0.5),'s0106b':(0.5,0.5)}
    card=ImageOps.fit(main,(980,1100),Image.LANCZOS,centering=CEN.get(k,(0.5,0.5)))
    x=(W-card.width)//2; y=680
    m=Image.new('L',card.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,card.width,card.height),radius=40,fill=255)
    ImageDraw.Draw(im).rounded_rectangle((x-10,y-10,x+card.width+10,y+card.height+10),radius=48,fill='white')
    im.paste(card,(x,y),m)
    d=ImageDraw.Draw(im)
    logo(im,(W-500)//2,1818,30)
    yy=170
    for i,ln in enumerate(lines):
        f=fit_font(d,ln,1000,190)
        col=(255,214,0) if i==len(lines)-1 else (255,255,255)
        w=d.textlength(ln,font=f)
        stroke_text(d,((W-w)/2,yy),ln,f,col,11); yy+=f.size*1.15
    # red question bar
    return im
if __name__=='__main__':
    import os; os.makedirs('/tmp/thumb/out',exist_ok=True)
    for k in sys.argv[1:]:
        im=long_thumb(k) if k[0]=='l' else short_thumb(k)
        im.save(f'/tmp/thumb/out/{k}.jpg',quality=90)
    print('ok')

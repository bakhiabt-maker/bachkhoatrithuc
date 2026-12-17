import re
D=["không","một","hai","ba","bốn","năm","sáu","bảy","tám","chín"]
def _3(n,full):
    h,t,u=n//100,(n//10)%10,n%10; s=[]
    if full or h: s.append(D[h]+" trăm")
    if t==0:
        if u: s.append(("lẻ " if (full or h) else "")+D[u])
    else:
        s.append("mười" if t==1 else D[t]+" mươi")
        if u==1 and t>1: s.append("mốt")
        elif u==5: s.append("lăm")
        elif u: s.append(D[u])
    return " ".join(s)
def num(n):
    if n==0: return "không"
    units=["","nghìn","triệu","tỷ","nghìn tỷ"]; g=[]
    while n: g.append(n%1000); n//=1000
    out=[]
    for i in range(len(g)-1,-1,-1):
        if g[i]==0: continue
        out.append(_3(g[i], i!=len(g)-1)+((" "+units[i]) if units[i] else ""))
    return " ".join(out)
UNITS=[("km²","ki lô mét vuông"),("km/h","ki lô mét một giờ"),("km","ki lô mét"),("cm","xen ti mét"),("mm","mi li mét"),("kg","ki lô gam"),("MW","mê ga oát"),("°C","độ C"),("%","phần trăm"),("m","mét"),("g","gam")]
def say_number_token(s):
    s=s.replace(".","")
    if "," in s:
        a,b=s.split(",",1); return num(int(a))+" phẩy "+" ".join(D[int(c)] for c in b) if len(b)>1 and b[0]=="0" else num(int(a))+" phẩy "+num(int(b))
    return num(int(s))
NUM=r"\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+(?:,\d+)?"
def say_numbers(t):
    t=re.sub(rf"({NUM})\s*[–-]\s*({NUM})",r"\1 đến \2",t)
    ul="|".join(re.escape(u) for u,_ in UNITS)
    def rep(m):
        w=say_number_token(m.group(1)); u=m.group(2)
        if u: w+=" "+dict(UNITS)[u]
        return w
    return re.sub(rf"(?<![\w])({NUM})\s?({ul})?(?![\w²/])",rep,t)
if __name__=="__main__":
    for x in ["năm 1957","2.350 km² rộng","83,6 kg","29,5 ngày","1.200 lần","20–23%","300 km/h","30.000 °C","năm 14.000","2008","105","21","25","1994","3,8 cm","7 trên 10","3.143 mét","58 cm","1,1 mét","400 lần","năm 2011","2 gam","35 kg","8–10°C","4,5 tỷ"]:
        print(x,"→",say_numbers(x))

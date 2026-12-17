import sys, json
sys.path.insert(0, "/tmp/work")
from videos import V
TAG = {"vu-tru":"#VuTru","sinh-hoc":"#SinhHoc","kham-pha":"#KhamPha","khoa-hoc":"#KhoaHoc","lich-su":"#LichSu","trai-dat":"#TraiDat","cong-nghe":"#CongNghe","suc-khoe":"#SucKhoe"}
NAMES = {"s1225a":"sao-bac-cuc","s1225b":"soi-mi-xoan","s1226a":"vi-sao-ngap","s1226b":"chim-ruoi","s1227a":"kim-dong-ho","s1227b":"to-nhen","s1228a":"bong-bong-xa-phong","s1228b":"buou-lac-da","s1229a":"ban-phim-qwerty","s1229b":"sao-la","s1230a":"sua-de-trao","s1230b":"gau-truc","s1231a":"thoi-gian-troi-nhanh","s1231b":"cay-xau-ho",
 "l1225":"mat-trang","l1226":"kho-bau-khao-co","l1227":"ky-quan-mien-bac","l1228":"dien-sach","l1229":"hanh-trinh-di-cu","l1230":"thoi-tiet-du-doi","l1231":"chinh-phuc-vu-tru"}
URL = "https://bachkhoatrithuc.com/bai-viet/%s/"
def ts(s): s=int(s); return f"{s//60:02d}:{s%60:02d}"
meta = {}; plan = []
for v in V:
    vid = v["id"]; items = json.load(open(f"/tmp/work/v/{vid}.json"))
    credits = []
    for k,(p,c,m) in v["images"].items():
        if c not in credits: credits.append(c)
    tag = TAG.get(v["art"][0]["cat"], "#KhamPha")
    if v["kind"] == "reel":
        a = v["art"][0]
        desc = f"{a['desc']}\n\n📖 Đọc bài đầy đủ: {URL % a['slug']}\n🌐 https://bachkhoatrithuc.com\n\nẢnh: {'; '.join(credits)} (qua Wikimedia Commons / NASA).\n\n#shorts {tag} #BachKhoaTriThuc"
        label = "Xem video ngắn: " + v["ytitle"].replace(" #shorts", "")
    else:
        # chapter times, same timeline as render.py
        GAP=0.35; t=0.6; chs=[("00:00","Mở đầu")]
        for i,it in enumerate(items):
            k=it["key"]; pre=0.5 if k=="CH" else 0.0
            nxt=items[i+1]["key"] if i+1<len(items) else None
            post=GAP
            if k in("CH","INTRO") or (nxt and nxt!=k): post=0.6
            if k in("END","OUTRO"): post=2.5
            if k=="CH":
                a,b=it["text"].split("\n"); chs.append((ts(t), a+": "+b))
            t=t+pre+it["dur"]+post
        arts="\n".join(f"• {a['title']} {URL % a['slug']}" for a in v["art"])
        desc = f"{v['ydesc']}\n\n" + "\n".join(f"{x} {y}" for x,y in chs) + f"\n\n📖 Đọc bài đầy đủ trên Bách Khoa Tri Thức:\n{arts}\n\n🌐 Trang web: https://bachkhoatrithuc.com\nẢnh: {'; '.join(credits)} (qua Wikimedia Commons / NASA).\n\n{tag} #BachKhoaTriThuc"
        label = "Xem video: " + v["ytitle"].replace(" | Bách Khoa Tri Thức", "")
    meta[vid] = dict(title=v["ytitle"], desc=desc, date=v["date"], time=v["time"], slugs=v["slugs"], kind=v["kind"])
    fn = f"{v['date']}_{v['time'].replace(':','')}_{'short' if v['kind']=='reel' else 'dai'}_{NAMES[vid]}.mp4"
    plan.append(dict(key=vid, yt="", date=v["date"], time=v["time"], slugs=v["slugs"], kind=v["kind"], label=label, file=fn))
json.dump(meta, open("/tmp/work/meta_new.json","w"), ensure_ascii=False, indent=1)
json.dump(plan, open("/tmp/work/plan_new.json","w"), ensure_ascii=False, indent=1)
print(len(meta)); print(meta["l1225"]["desc"]); print(meta["s1225a"]["desc"])

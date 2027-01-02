import sys, json
sys.path.insert(0, "/tmp/work")
from videos import V
TAG = {"vu-tru":"#VuTru","sinh-hoc":"#SinhHoc","kham-pha":"#KhamPha","khoa-hoc":"#KhoaHoc","lich-su":"#LichSu","trai-dat":"#TraiDat","cong-nghe":"#CongNghe","suc-khoe":"#SucKhoe"}
NAMES = {"s0108a":"an-kem-buot-oc","s0108b":"ran-lot-da","s0109a":"giong-ghi-am","s0109b":"chuon-chuon","s0110a":"lop-xe-den","s0110b":"co-huou-cao-co","s0111a":"bung-keu","s0111b":"gau-trang","s0112a":"tieng-mua","s0112b":"chuot-chui-trui-long","s0113a":"dap-ruoi","s0113b":"ha-ma","s0114a":"tau-thep-noi","s0114b":"axolotl","l0108":"he-mat-troi","l0109":"so-cuu","l0110":"de-che-sup-do","l0111":"ky-quan-nuoc","l0112":"can-bep","l0113":"bi-an","l0114":"dai-duong"}
URL = "https://bachkhoatrithuc.com/bai-viet/%s/"
def ts(s): s=int(s); return f"{s//60:02d}:{s%60:02d}"
meta = {}; plan = []
for v in V:
    vid = v["id"]
    import os
    if not os.path.exists(f"/tmp/work/v/{vid}.json") or not os.path.exists(f"/tmp/out/{vid}.mp4"): continue
    items = json.load(open(f"/tmp/work/v/{vid}.json"))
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
print(len(meta), list(meta)); print(meta["s0108a"]["desc"])

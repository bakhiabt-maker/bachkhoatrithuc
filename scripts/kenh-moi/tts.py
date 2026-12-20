import sys, json, re, os, warnings; warnings.filterwarnings("ignore")
sys.path.insert(0, "/tmp/nk")
from scripts import BY_ID, CH
from vi_num import say_numbers
import soundfile as sf, numpy as np, difflib, sherpa_onnx
from vieneu import Vieneu
v = Vieneu()
A="/tmp/asr/sherpa-onnx-zipformer-vi-int8-2025-04-20/"
R=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=A+"encoder-epoch-12-avg-8.int8.onnx",decoder=A+"decoder-epoch-12-avg-8.onnx",joiner=A+"joiner-epoch-12-avg-8.int8.onnx",tokens=A+"tokens.txt",num_threads=4,decoding_method="greedy_search")
def asr(x, sr):
    n=int(len(x)*16000/sr); y=np.interp(np.linspace(0,len(x)-1,n),np.arange(len(x)),x).astype(np.float32)
    st=R.create_stream(); st.accept_waveform(16000,y); R.decode_stream(st); return st.result.text.lower()
def score(t,h):
    a=re.sub(r"[^\w\s]"," ",t.lower()).split(); return difflib.SequenceMatcher(None,a,h.split()).ratio()
def clean(s):
    s=say_numbers(s.replace("\n",". ")).replace("–",",").replace(":",",").replace('"',"").replace("…",".")
    s=re.sub(r"[^\w\s,.?!]"," ",s); return re.sub(r"\s+"," ",s).strip()
os.makedirs("/tmp/nk/a", exist_ok=True)
for vid in sys.argv[1:]:
    V=BY_ID[vid]; items=list(V["items"])+[("", CH[V["ch"]]["end"], None)]
    out=[]
    for i,(big,txt,tt) in enumerate(items):
        p=f"/tmp/nk/a/{vid}_{i:02d}.wav"; t=clean(tt or txt); best=None
        for tr in range(4):
            a=v.infer(t, voice="Thục Đoan"); v.save(a,p); x,sr=sf.read(p,dtype="float32")
            nz=np.where(np.abs(x)>0.003)[0]
            if len(nz): x=x[max(0,nz[0]-int(.08*sr)):nz[-1]+int(.1*sr)]
            sc=score(t,asr(x,sr))
            if best is None or sc>best[0]: best=(sc,x)
            if sc>=0.93: break
        sc,x=best
        if sc<0.85: print("  LOW",vid,i,round(sc,2),t[:70],flush=True)
        sf.write(p,x,sr); out.append(dict(big=big,text=txt,wav=p,dur=len(x)/sr,sr=sr))
    json.dump(out,open(f"/tmp/nk/a/{vid}.json","w"),ensure_ascii=False,indent=1)
    print(vid, round(sum(o["dur"] for o in out),1), flush=True)

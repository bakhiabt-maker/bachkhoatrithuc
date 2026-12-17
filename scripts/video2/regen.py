import sys, json, re
src=open('/tmp/work/gen_vieneu.py').read(); exec(src[:src.index("for vid in sys.argv")])
for arg in sys.argv[1:]:
    vid,i=arg.split(":"); i=int(i); J=f"/tmp/work/v/{vid}.json"; o=json.load(open(J)); it=o[i]
    x0,sr0=sf.read(it["wav"],dtype="float32"); best=(score(it["tts"],asr(x0,sr0)),x0,sr0)
    for tr in range(8):
        a=v.infer(it["tts"],voice=VOICE); v.save(a,"/tmp/work/tmp.wav"); x,sr=sf.read("/tmp/work/tmp.wav",dtype="float32")
        nz=np.where(np.abs(x)>0.003)[0]
        if len(nz): x=x[max(0,nz[0]-int(.1*sr)):nz[-1]+int(.1*sr)]
        sc=score(it["tts"],asr(x,sr))
        if sc>best[0]: best=(sc,x,sr)
        if sc>=0.95: break
    sc,x,sr=best; sf.write(it["wav"],x,sr); it["dur"]=len(x)/sr; json.dump(o,open(J,"w"),ensure_ascii=False,indent=1)
    print(arg, round(sc,2), asr(x,sr), flush=True)

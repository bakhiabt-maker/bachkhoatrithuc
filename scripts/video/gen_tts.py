import sys, wave, json, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, "/tmp/work")
from scripts import REEL, LONG, tts_text
from piper_tts import PiperVoice, SynthesisConfig
D="/tmp/tts/vits-piper-vi_VN-vais1000-medium/"
v=PiperVoice.load(D+"vi_VN-vais1000-medium.onnx", config_path=D+"vi_VN-vais1000-medium.onnx.json")
for name, items, ls in [("reel", REEL, 1.0), ("long", LONG, 1.08)]:
    out=[]
    for i,(k,txt) in enumerate(items):
        p=f"/tmp/work/tts_{name}_{i:02d}.wav"
        t=tts_text(txt.replace("\n", ". "))
        with wave.open(p,"wb") as w:
            v.synthesize_wav(t, w, syn_config=SynthesisConfig(length_scale=ls, sentence_silence=0.25))
        with wave.open(p) as w: d=w.getnframes()/w.getframerate()
        out.append({"key":k,"text":txt,"tts":t,"wav":p,"dur":d})
    json.dump(out, open(f"/tmp/work/{name}.json","w"), ensure_ascii=False, indent=1)
    print(name, round(sum(o["dur"] for o in out),1))

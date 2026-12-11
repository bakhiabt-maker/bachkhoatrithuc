import sys, json, warnings, re, os
warnings.filterwarnings("ignore")
sys.path.insert(0, "/tmp/work")
from videos import BY_ID, SAY
from vi_num import say_numbers
import soundfile as sf, numpy as np
from vieneu import Vieneu
VOICE = os.environ.get("VOICE", "Thục Đoan")
v = Vieneu()
import sherpa_onnx, difflib
A="/tmp/asr/sherpa-onnx-zipformer-vi-int8-2025-04-20/"
R=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=A+"encoder-epoch-12-avg-8.int8.onnx",decoder=A+"decoder-epoch-12-avg-8.onnx",joiner=A+"joiner-epoch-12-avg-8.int8.onnx",tokens=A+"tokens.txt",num_threads=4,decoding_method="greedy_search")
def asr(x, sr):
    n = int(len(x) * 16000 / sr); y = np.interp(np.linspace(0, len(x)-1, n), np.arange(len(x)), x).astype(np.float32)
    st = R.create_stream(); st.accept_waveform(16000, y); R.decode_stream(st); return st.result.text.lower()
def score(t, h):
    a = re.sub(r"[^\w\s]", " ", t.lower()).split(); b = h.split()
    return difflib.SequenceMatcher(None, a, b).ratio()
def tts(s):
    s = s.replace("\n", ". ")
    s = re.sub(r"^Phần (\d)\. ", lambda m: "Phần thứ " + ["nhất","hai","ba"][int(m.group(1))-1] + ". ", s)
    for a, b in SAY: s = s.replace(a, b)
    s = say_numbers(s)
    s = s.replace("–", ",").replace(":", ",").replace('"', "").replace("…", ".")
    s = re.sub(r"[^\w\s,.?!]", " ", s)
    return re.sub(r"\s+", " ", s).strip()
for vid in sys.argv[1:]:
    V = BY_ID[vid]; out = []
    for i, (k, txt) in enumerate(V["items"]):
        p = f"/tmp/work/v/{vid}_{i:02d}.wav"; t = tts(txt)
        best = None
        for tr in range(4):
            a = v.infer(t, voice=VOICE); v.save(a, p)
            x, sr = sf.read(p, dtype="float32")
            nz = np.where(np.abs(x) > 0.003)[0]
            if len(nz): x = x[max(0, nz[0]-int(.1*sr)): nz[-1]+int(.1*sr)]
            sc = score(t, asr(x, sr))
            if best is None or sc > best[0]: best = (sc, x)
            if sc >= 0.93: break
        sc, x = best
        if sc < 0.85: print("  LOW", vid, i, round(sc, 2), t[:60], flush=True)
        sf.write(p, x, sr)
        out.append({"key": k, "text": txt, "tts": t, "wav": p, "dur": len(x)/sr})
    json.dump(out, open(f"/tmp/work/v/{vid}.json", "w"), ensure_ascii=False, indent=1)
    print(vid, round(sum(o["dur"] for o in out), 1), flush=True)

import sys, json, sherpa_onnx, soundfile as sf, numpy as np, subprocess
A="/tmp/asr/sherpa-onnx-zipformer-vi-int8-2025-04-20/"
r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=A+"encoder-epoch-12-avg-8.int8.onnx",decoder=A+"decoder-epoch-12-avg-8.onnx",joiner=A+"joiner-epoch-12-avg-8.int8.onnx",tokens=A+"tokens.txt",num_threads=4,decoding_method="greedy_search")
for name in sys.argv[1:]:
  for o in json.load(open(f"/tmp/work/{name}.json")):
    a=subprocess.run(["ffmpeg","-v","error","-i",o["wav"],"-ar","16000","-ac","1","-f","f32le","-"],capture_output=True).stdout
    x=np.frombuffer(a,dtype=np.float32)
    s=r.create_stream(); s.accept_waveform(16000,x); r.decode_stream(s)
    print("TXT:",o["text"].replace("\n"," ")); print("ASR:",s.result.text.lower()); print()

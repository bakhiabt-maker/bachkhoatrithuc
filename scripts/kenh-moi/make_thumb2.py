"""python3 make_thumb2.py [ids] -> media/kenh-moi/<slug>/thumb/<id>.jpg (1280x720) + <id>_doc.jpg (1080x1920)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import thumb2 as T2
from scripts import THUMB2
ROOT = "/home/user/bachkhoatrithuc"
for k in sys.argv[1:] or list(THUMB2):
    ch, s = THUMB2[k]
    d = f"{ROOT}/media/kenh-moi/{ch}/thumb"
    T2.make(s, ch, 1280, 720).save(f"{d}/{k}.jpg", quality=90)
    T2.make(s, ch, 1080, 1920).save(f"{d}/{k}_doc.jpg", quality=90)
    print(k, d)

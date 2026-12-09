# Chia file WXR lớn thành nhiều phần nhỏ (mỗi phần < LIMIT byte), giữ bài + ảnh đính kèm cùng một phần.
# Cách chạy: python3 scripts/split-wxr.py file.xml [LIMIT_MB]
import re, sys, os
src = sys.argv[1]; limit = float(sys.argv[2] if len(sys.argv) > 2 else 1.8) * 1024 * 1024
x = open(src, encoding='utf-8').read()
i = x.index('  <item>'); j = x.rindex('</channel>')
head, body, tail = x[:i], x[i:j], x[j:]
items = re.findall(r'  <item>.*?</item>\n?', body, re.S)
groups = []
for it in items:
    if '<wp:post_type><![CDATA[attachment]]>' in it and groups: groups[-1] += it
    else: groups.append(it)
parts, cur = [], ''
for g in groups:
    if cur and len((head + cur + g + tail).encode()) > limit: parts.append(cur); cur = ''
    cur += g
if cur: parts.append(cur)
base = src[:-4]
for k, p in enumerate(parts, 1):
    out = f'{base}-phan{k}.xml'
    open(out, 'w', encoding='utf-8').write(head + p + tail)
    print(out, round(os.path.getsize(out) / 1048576, 2), 'MB', p.count('[post]]>'), 'bài')

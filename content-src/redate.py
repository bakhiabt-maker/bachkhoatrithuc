# Sắp lịch đăng: xen kẽ 8 chuyên mục, 3 bài/ngày, lùi dần từ hôm nay.
import os, re, datetime
ART='/home/claude/bachkhoatrithuc/src/content/articles'
order=['vu-tru','khoa-hoc','cong-nghe','sinh-hoc','suc-khoe','lich-su','trai-dat','kham-pha']
by={c:[] for c in order}
for f in sorted(os.listdir(ART)):
    s=open(os.path.join(ART,f),encoding='utf-8').read()
    c=re.search(r'^category: (\S+)',s,re.M).group(1)
    by[c].append(f)
# bài mới viết sau (batch sau) lên đầu: sắp theo thời điểm sửa file giảm dần
import hashlib
for c in order: by[c].sort(key=lambda f: hashlib.md5(f.encode()).hexdigest())
seq=[]
i=0
while any(by.values()):
    c=order[i%8]; i+=1
    if by[c]: seq.append(by[c].pop(0))
start=datetime.date(2026,12,9)
for k,f in enumerate(seq):
    d=start-datetime.timedelta(days=k//3)
    p=os.path.join(ART,f); s=open(p,encoding='utf-8').read()
    s=re.sub(r'^date: .*$',f'date: {d.isoformat()}',s,count=1,flags=re.M)
    open(p,'w',encoding='utf-8').write(s)
print(len(seq),'bài, từ',start-datetime.timedelta(days=(len(seq)-1)//3),'đến',start)

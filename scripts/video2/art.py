import sys,re,os
A="/home/user/repo/src/content/articles/"
def load(slug):
    t=open(A+slug+".md").read(); fm,body=t.split("---",2)[1:]
    imgs=[(m.group(1),m.group(2),m.group(3),m.group(4)) for m in re.finditer(r"  - src: (\S+)\n    alt: (.*)\n    author: (.*)\n    license: (.*)",fm)]
    title=re.search(r"^title: (.*)",fm,re.M).group(1).strip("'\"")
    desc=re.search(r"^description: (.*)",fm,re.M).group(1).strip("'\"")
    cat=re.search(r"^category: (.*)",fm,re.M).group(1)
    b=re.sub(r"<!-- auto-img -->.*?<!-- /auto-img -->","",body,flags=re.S); b=re.sub(r"<figure>.*?</figure>","",b,flags=re.S)
    b=re.sub(r"\*\*","",b); b=re.sub(r"\n+","\n",b).strip()
    return dict(slug=slug,title=title,desc=desc,cat=cat,imgs=imgs,body=b)
if __name__=="__main__":
    n=int(sys.argv[1]); 
    for s in sys.argv[2:]:
        s=[f[:-3] for f in os.listdir(A) if f.startswith(s)][0]; d=load(s)
        print("===",s); [print("IMG",i[0].split('/')[-1],"|",i[1][:70],"|",i[2][:40],"|",i[3]) for i in d["imgs"]]; print(d["body"][:n]); print()

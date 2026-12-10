import numpy as np, sys, soundfile as sf
SR=44100
dur=float(sys.argv[1]); style=sys.argv[2]; out=sys.argv[3]
bpm=92 if style=="reel" else 72
beat=60/bpm; bar=4*beat
def hz(n): return 440*2**((n-69)/12)
# A minor: Am F C G  (midi roots)
prog=[(57,[57,60,64]),(53,[53,57,60]),(48,[52,55,60]),(55,[55,59,62])]
N=int(dur*SR)+SR*2; L=np.zeros(N); R=np.zeros(N)
t_all=np.arange(N)/SR
def add(sig,start,pan=0.5,gain=1.0):
    i=int(start*SR)
    if i>=N: return
    j=min(N,i+len(sig)); sig=sig[:j-i]*gain
    L[i:j]+=sig*(1-pan); R[i:j]+=sig*pan
nb=int(dur/bar)+2
rng=np.random.default_rng(3)
for b in range(nb):
    root,ch=prog[b%4]; st=b*bar
    # pad
    n=int((bar+1.5)*SR); t=np.arange(n)/SR
    env=np.minimum(1,t/1.2)*np.minimum(1,np.maximum(0,(bar+1.5-t)/1.5))
    for k,m in enumerate(ch):
        f=hz(m)
        for det,pan in [(-0.12,0.3),(0.12,0.7)]:
            ff=f*2**(det/12/10)
            sig=sum(np.sin(2*np.pi*ff*h*t+rng.random()*6)/(h**1.6) for h in range(1,6))
            add(sig*env,st,pan,0.05)
    # bass
    n=int(bar*SR); t=np.arange(n)/SR
    env=np.minimum(1,t/0.05)*np.exp(-t/2.5)
    add((np.sin(2*np.pi*hz(root-12)*t)+0.3*np.sin(2*np.pi*hz(root-12)*2*t))*env,st,0.5,0.22 if style=="reel" else 0.15)
    # arp
    notes=[ch[0]+12,ch[1]+12,ch[2]+12,ch[1]+24,ch[2]+12,ch[0]+24,ch[1]+12,ch[2]+12]
    step=beat/2 if style=="reel" else beat
    cnt=8 if style=="reel" else 4
    for a in range(cnt):
        n=int(1.2*SR); t=np.arange(n)/SR
        f=hz(notes[a%8]); env=np.exp(-t/(0.25 if style=="reel" else 0.6))*np.minimum(1,t/0.005)
        sig=(np.sin(2*np.pi*f*t)+0.25*np.sin(2*np.pi*2*f*t))*env
        add(sig,st+a*step,0.35+0.3*(a%2),0.09 if style=="reel" else 0.07)
    if style=="reel":
        for q in range(4):
            n=int(0.4*SR); t=np.arange(n)/SR
            f=50+70*np.exp(-t/0.04); ph=2*np.pi*np.cumsum(f)/SR
            add(np.sin(ph)*np.exp(-t/0.12),st+q*beat,0.5,0.35)
            # soft hat on off-beats
            n2=int(0.06*SR); hat=rng.standard_normal(n2)*np.exp(-np.arange(n2)/SR/0.012)
            hat=np.diff(hat,prepend=0)
            add(hat,st+q*beat+beat/2,0.6,0.05)
x=np.stack([L,R],1)[:int(dur*SR)]
fade=int(2.5*SR); x[-fade:]*=np.linspace(1,0,fade)[:,None]; x[:int(1*SR)]*=np.linspace(0,1,int(1*SR))[:,None]
x/=np.abs(x).max()*1.1
sf.write(out,x,SR)

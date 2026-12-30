import numpy as np, wave, subprocess, re, runpy, io, contextlib
sr=48000;D=481.5;n=int(sr*D);t=np.arange(n)/sr;rng=np.random.default_rng(33)
OF=[0,75,153.2,228.7,310.3,393.9];o=dict(zip('abcdef',OF));out=np.zeros((n,2))
ch=[[65.41,130.81,196,261.63,329.63],[55,110,220,261.63,329.63],[87.31,130.81,220,261.63,349.23],[49,98,196,246.94,293.66],[82.41,123.47,196,246.94,329.63],[87.31,130.81,220,261.63,392]]
seg=8.
for k in range(int(D/seg)+2):
    s=k*seg-1.5;i0=max(0,int(s*sr));i1=min(n,int((s+seg+3)*sr))
    if i0>=i1:continue
    T=t[i0:i1];env=np.clip((T-s)/3,0,1)*np.clip((s+seg+3-T)/3,0,1)
    for i,f in enumerate(ch[k%6]):
        for c in range(2):
            for d in(-.25,.3):
                p=2*np.pi*(f+d*(1 if c else -1)*(.4+i*.15))*T+rng.random()*6.28
                out[i0:i1,c]+=env*(np.sin(p)+.3*np.sin(2*p)+.15*np.sin(3*p))*.028/(1+i*.35)
st=.6
def pulse(a,b):
    for j in range(int(a/st)+1,int(b/st)):
        x=j*st;i=int(x*sr);m=int(.55*sr);tt=np.arange(m)/sr;C=ch[int((x+1.5)//seg)%6]
        f=C[[1,3,2,4,3,2,4,3][j%8]]*2;p=(np.sin(2*np.pi*f*tt)+.25*np.sin(4*np.pi*f*tt))*np.exp(-tt*10)*(1-np.exp(-tt*300))*.038
        q=min(m,n-i);out[i:i+q,0]+=p[:q]*(.6 if j%2 else 1);out[i:i+q,1]+=p[:q]*(1 if j%2 else .6)
for a,b in[(11,72),(77,94),(110,144),(156,226),(230,288),(291,308),(313,392),(396,427),(438,447),(449,466)]:pulse(a,b)
X=np.fft.rfft(rng.standard_normal(n));f=np.fft.rfftfreq(n,1/sr);w=np.fft.irfft(X/(1+(f/280)**4),n);w/=np.abs(w).max()
sea=np.zeros(n)
for a,b in[(0,20),(48,62),(86,94),(139,147),(223,229),(272,290),(300,310),(358,362),(387,394),(457,468)]:sea=np.maximum(sea,np.clip((t-a)/1.2,0,1)*np.clip((b-t)/1.2,0,1))
out+=(w*sea*.10*(1+.4*np.sin(2*np.pi*t/7)))[:,None]
X=np.fft.rfft(rng.standard_normal(n));rn=np.fft.irfft(X*(f/2500)/(1+(f/2500)**3),n);rn/=np.abs(rn).max();ra=np.zeros(n)
for a,b in[(47.2,49),(90,93.4),(248.6,251),(430.8,432.3),(457.6,468)]:ra=np.maximum(ra,np.clip((t-a)/.7,0,1)*np.clip((b-t)/.7,0,1))
out+=(rn*ra*.10)[:,None]
H='mixkit-';F=[H+x+'.wav' for x in('air-woosh-1489','arrow-whoosh-1491','cinematic-whoosh-fast-transition-1492')]
S=H+'fast-small-sweep-transition-166.wav';TUN=H+'cinematic-tunnel-reverb-woosh-1486.wav';HB=H+'cinematic-transition-swoosh-heartbeat-trailer-488.wav'
C={}
def ld(nm):
    if nm not in C:
        x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',nm,'-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2);C[nm]=x/np.abs(x).max()
    return C[nm]
used=[]
def hit(nm,at,g,mx=None):
    x=ld(nm).copy()
    if mx:m=int(mx*sr);x=x[:m];q=int(.4*sr);x[-q:]*=np.linspace(1,0,q)[:,None]
    i=max(0,int(at*sr));e=min(n,i+len(x));out[i:e]+=x[:e-i]*g;used.append(at)
src=''.join(open(x).read() for x in('ep2.js','ep4.js','ep5.js'))
big={'$5.3 MILLION':.18,'36¢':.13,'22,000 DIED':.15,'LIFT THE SHIPS':.17,'0 PUMPS':.15,'A BULL SHARK':.2,'22':.17,'RECORD BROKEN':.18,'14 MILLION TIMES':.15,'$3.7 BILLION':.18,'RAIN':.17,'50 MILLION GALLONS OF RAIN':.18}
hit(TUN,.1,.2,3.5)
for a in(153.2,310.3):hit(HB,a-1.2,.2,4.5)
sc=[(o[m[1]]+0,m) for m in[]]
sn=re.findall(r'\[([a-f])\d,([\d.]+),',src[src.index('const SCN'):]);k=0
for L,a in sn:
    x=o[L]+float(a)
    if x>1 and min([abs(x-.24-u) for u in used]+[9])>1:hit(F[k%3],x-.3,[.12,.12,.14][k%3]);k+=1
keys=[]
marks=[(m.start(),m.group(1)) for m in re.finditer(r'(?:function )([a-f]\d)\s*(?:=|\()',src)]
for m in re.finditer(r"K\(g,('(?:[^'\\]|\\.)*'|\"[^\"]*\"),[^;]*?,t,([\d.]+)",src):
    keys.append((o[[q for p,q in marks if p<m.start()][-1][0]]+float(m.group(2)),m.group(1)[1:-1].replace('\\\'','')))
for x,s in sorted(keys):
    if s in big:hit(TUN,x-.35,big[s],3.2)
    elif min(abs(x-u) for u in used)>1.1:hit(S,x-.05,.10)
print(len(used),'effects')
out*=np.clip(t/.6,0,1)[:,None]*np.clip((D-t)/2.6,0,1)[:,None];print(np.abs(out).max());out=np.clip(out,-1,1)
with wave.open('bed.wav','wb') as f:f.setnchannels(2);f.setsampwidth(2);f.setframerate(sr);f.writeframes((out*32767).astype('<i2').tobytes())
v=np.zeros(int(24000*D))
for i,a in enumerate(OF):
    r=wave.open(f'v{i+1}.wav');x=np.frombuffer(r.readframes(r.getnframes()),'<i2')/32768;x=x*10**(-19/20)/np.sqrt((x[np.abs(x)>.02]**2).mean());j=int(a*24000);v[j:j+len(x)]+=x[:len(v)-j]
print('voice peak',np.abs(v).max());v=np.clip(v,-1,1)
with wave.open('voice.wav','wb') as f:f.setnchannels(1);f.setsampwidth(2);f.setframerate(24000);f.writeframes((v*32767).astype('<i2').tobytes())

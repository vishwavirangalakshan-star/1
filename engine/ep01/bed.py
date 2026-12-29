import numpy as np, wave, subprocess
sr=48000;D=72.1;n=int(sr*D);t=np.arange(n)/sr
rng=np.random.default_rng(3)
def lp(x,fc):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/sr);return np.fft.irfft(X/(1+(f/fc)**4),len(x))
out=np.zeros((n,2))
# pad: slow original chord progression Am9-F-C-G type voicings, 9s each
ch=[[55,110,164.81,196,246.94],[43.65,87.31,130.81,220,329.63],[65.41,130.81,196,246.94,293.66],[49,98,146.83,220,293.66]]
seg=9.0
for k in range(int(D/seg)+2):
    s=k*seg-1.5;env=np.clip((t-s)/3,0,1)*np.clip((s+seg+3-t)/3,0,1)
    if env.max()==0: continue
    for i,f in enumerate(ch[k%4]):
        for c in range(2):
            for d in(-.25,.3):
                ph=rng.random()*6.28;ff=f+d*(1 if c else -1)*(.4+i*.15)
                out[:,c]+=env*(np.sin(2*np.pi*ff*t+ph)+.35*np.sin(4*np.pi*ff*t+ph)+.12*np.sin(6*np.pi*ff*t))*.03/(1+i*.35)
# soft pulse
for b in np.arange(11,66,.75):
    i=int(b*sr);m=int(.5*sr);tt=np.arange(m)/sr;f=ch[int((b+1.5)//seg)%4][1]*2*(1.5 if int(b/.75)%4==2 else 1)
    p=np.sin(2*np.pi*f*tt)*np.exp(-tt*9)*(1-np.exp(-tt*300))*.05
    out[i:i+m,0]+=p[:n-i]*(.6 if int(b/.75)%2 else 1);out[i:i+m,1]+=p[:n-i]*(1 if int(b/.75)%2 else .6)
w=lp(rng.standard_normal(n),260);w/=np.abs(w).max();sea=.10*(1+.4*np.sin(2*np.pi*t/7))*np.clip((t-4)/1.5,0,1)*(1-.75*np.clip((t-22)/2,0,1)+.75*np.clip((t-67.6)/1,0,1))
out+=(w*sea)[:,None]
def hit(name,at,g,mx=None):
    raw=subprocess.run(['ffmpeg','-loglevel','error','-i',name,'-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout
    x=np.frombuffer(raw,np.float32).reshape(-1,2).copy();x/=np.abs(x).max()
    if mx:
        m=int(mx*sr);x=x[:m];q=int(.4*sr);x[-q:]*=np.linspace(1,0,q)[:,None]
    i=max(0,int(at*sr));e=min(n,i+len(x));out[i:e]+=x[:e-i]*g
H='mixkit-'
hit(H+'cinematic-tunnel-reverb-woosh-1486.wav',3.0,.30,4.5)
S=H+'fast-small-sweep-transition-166.wav'
for a in(16.5,17.65,19.15):hit(S,a,.10)
hit(H+'air-woosh-1489.wav',10.6,.14);hit(H+'arrow-whoosh-1491.wav',22.2,.14)
hit(H+'cinematic-whoosh-fast-transition-1492.wav',29.0,.22)
hit(H+'cinematic-whoosh-fast-transition-1492.wav',33.3,.14)
hit(H+'air-woosh-1489.wav',35.9,.16);hit(S,41.9,.12);hit(H+'air-woosh-1489.wav',43.6,.14);hit(H+'arrow-whoosh-1491.wav',49.95,.14)
hit(H+'cinematic-whoosh-fast-transition-1492.wav',52.8,.16);hit(H+'air-woosh-1489.wav',61.6,.14)
hit(H+'cinematic-tunnel-reverb-woosh-1486.wav',67.3,.24,4.2)
out*=np.clip(t/.6,0,1)[:,None]*np.clip((D-t)/1.3,0,1)[:,None]
print(np.abs(out).max());out=np.clip(out,-1,1)
with wave.open('bed.wav','wb') as f:f.setnchannels(2);f.setsampwidth(2);f.setframerate(sr);f.writeframes((out*32767).astype('<i2').tobytes())

"""render + sound for a reel7 story. usage: MIXKIT=<folder> python3 engine/reel7_build.py <key> <voice.wav>  -> videos/story_<key>.mp4"""
import os,sys,subprocess,importlib,numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
k_=sys.argv[1]; M=importlib.import_module("story_"+k_); K=M.K
import tlm_audio as A, led_story_v2
from ink import cairo,W,H
from tlm_audio import SR,lp_fast,hp_fast
O=f"out/story_{k_}"; os.makedirs(O,exist_ok=True); FPS=30; X=K.X; s=lambda i:K.L[i]
def seg_(i):
    a,b=round(K.CUTS[i]*FPS),round(K.CUTS[i+1]*FPS); f=f"{O}/{i:02d}.mp4"
    p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","bgra","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-preset","veryfast","-crf","19","-pix_fmt","yuv420p",f[:-4]+".tmp.mp4"],stdin=subprocess.PIPE)
    z=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(z); last=None
    for n in range(a,b):
        k=n if i in K.smooth else max(a,n//2*2)
        if k!=last: K.frame(c,k/FPS); z.flush(); buf=bytes(z.get_data()); last=k
        p.stdin.write(buf)
    p.stdin.close(); assert p.wait()==0; os.replace(f[:-4]+".tmp.mp4",f); return i
def music(D):
    """original light swing; key, tempo and tune differ per reel (K.key semitones, K.bpm, K.tune)"""
    N=int(D*SR); x=np.zeros(N); bt=60/getattr(K,"bpm",100); tr=getattr(K,"key",0); tn=getattr(K,"tune",0); f=lambda m:440*2**((m+tr-69)/12)
    def pl(t,m,g,d,br=1.0):
        i=int(t*SR); n=min(int(d*SR),N-i)
        if n<=0 or i<0: return
        q=np.arange(n)/SR; w=sum(np.sin(2*np.pi*f(m)*k*q)*br**(k-1)/k*np.exp(-q*(5+k*2.5)/d*.7) for k in range(1,6)); x[i:i+n]+=w*np.minimum(1,q/.004)*g
    dark=[(X(i,k),s(e)) for i,k,e in K.dark]; MAJ=[[(48,[60,64,67]),(45,[57,60,64]),(53,[60,65,69]),(55,[59,62,67])],[(48,[60,64,67]),(53,[60,65,69]),(50,[57,62,65]),(55,[59,62,65])],[(53,[60,65,69]),(55,[59,62,67]),(52,[59,64,67]),(45,[57,60,64])]][tn%3]; mn=[(45,[57,60,64]),(44,[56,59,64]),(41,[57,60,65]),(40,[56,59,64])]
    rg=np.random.default_rng(11+tn*7); SC=[60,62,64,67,69,72,74,76,79]; mel=[]
    for r,c in MAJ:
        z=[]; p=5
        for e in range(8):
            p=int(np.clip(p+rg.integers(-2,3),1,8)); m=c[int(rg.integers(3))]+12 if e in(0,4) else SC[p]; z.append(None if rg.random()<.28 and e not in(0,4) else m)
        mel.append(z)
    mm=[[69,None,68,69,None,72,None,69],[68,None,71,None,68,None,64,None],[65,None,69,72,None,69,None,65],[64,None,68,None,71,None,68,None]]; k=0; t=0
    while t<D-1.5:
        dk=any(a<=t<b for a,b in dark); br=(k//8)%4; r,c=(mn if dk else MAJ)[br]; e=k%8
        if e in(0,4): pl(t,r-12+(7 if e==4 else 0),.55,.7,.5)
        if e in(2,6): [pl(t+j*.012,m,.17,.32,.7) for j,m in enumerate(c)]
        m=(mm if dk else mel)[br][e]; (dk or (k//32)%2==0) and m and pl(t,m,.17,.38,.6)
        if e%2==0: i=int(t*SR); n=min(1800,N-i); x[i:i+n]+=hp_fast(np.random.default_rng(k).standard_normal(1800),5000)[:n]*np.exp(-np.arange(n)/300)*(.05 if e in(0,4) else .10)
        t+=bt/2*(1.12 if k%2==0 else .88); k+=1
    x*=np.clip(np.arange(N)/SR/.5,0,1)*np.clip((D-np.arange(N)/SR)/2,0,1); return lp_fast(x,5200)/np.abs(x).max()*.8
def sfx():
    n=K.NS; E=[(max(0,c-.2),["w1","w2","w4","w3"][i%4],.6,None) for i,c in enumerate(K.CUTS[:-1])]
    E+=[(X(i,k)+.05,"pop",.45,820+int((i*97+k*61)%420)) for i in range(n-1) for k in range(K.NP[i]) if i!=n-2]
    E+=[(X(i,k)+.05,"impact",.75,None) for i,k in K.hits]+[(X(n-2,k)+.05,"ding",.3,1200+k*200) for k in range(3)]
    E+=[(X(n-3,1),"note",.7,None),(s(n-1)+.1,"ding",.45,1760),(s(n-1)+1.2,"clap",.6,None)]; hasattr(M,"cues") and M.cues(E); return [(max(0.0,e[0]),*e[1:]) for e in E]
if __name__=="__main__":
    v=sys.argv[2]; todo=[int(i) for i in sys.argv[3:]] or range(K.NS)
    with ProcessPoolExecutor(2) as ex: list(ex.map(seg_,todo))
    D=K.END; open(f"{O}/l.txt","w").write("".join(f"file '{i:02d}.mp4'\n" for i in range(K.NS))); sh=lambda *a:subprocess.run(["ffmpeg","-y","-v","error",*a],check=True)
    sh("-f","concat","-safe","0","-i",f"{O}/l.txt","-c","copy",f"{O}/video.mp4"); A.write(f"{O}/m.wav",music(D)); A.write(f"{O}/s.wav",A.make_sfx(sfx(),D))
    fc=f"[0:a]aresample=44100,aformat=channel_layouts=stereo,highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,volume=1.6,apad=whole_dur={D}[v];[v]asplit=2[v1][k];[1:a]volume=0.34[m];[m][k]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[md];[2:a]volume=0.5[s];[v1][md][s]amix=inputs=3:normalize=0:duration=longest,loudnorm=I=-14:TP=-1.5:LRA=11,atrim=0:{D}[a]"
    sh("-i",v,"-i",f"{O}/m.wav","-i",f"{O}/s.wav","-filter_complex",fc,"-map","[a]","-ar","44100",f"{O}/mix.wav")
    sh("-i",f"{O}/video.mp4","-i",f"{O}/mix.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-movflags","+faststart",f"videos/story_{k_}.mp4"); print("done",k_,D)

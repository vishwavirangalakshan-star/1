"""render segments / sound / final for story_cart.  usage: python3 engine/story_cart_build.py voice.wav [segment indexes]"""
import os,sys,subprocess,numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import story_cart as M, tlm_audio as A, led_story_v2
from ink import cairo,W,H
from tlm_audio import SR,lp_fast,hp_fast
O="out/story_cart"; os.makedirs(O,exist_ok=True); FPS=30; s=M.s
def seg_(i):
    a,b=round(M.CUTS[i]*FPS),round(M.CUTS[i+1]*FPS); f=f"{O}/{i:02d}.mp4"
    p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","bgra","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-preset","veryfast","-crf","19","-pix_fmt","yuv420p",f[:-4]+".tmp.mp4"],stdin=subprocess.PIPE)
    z=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(z)
    
    sm=i in(14,16); last=None
    for n in range(a,b):
        k=n if sm else max(a,n//2*2)
        if k!=last: M.frame(c,k/FPS); z.flush(); buf=bytes(z.get_data()); last=k
        p.stdin.write(buf)
    p.stdin.close(); assert p.wait()==0; os.replace(f[:-4]+".tmp.mp4",f); return i
def music(D):
    N=int(D*SR); x=np.zeros(N); bt=60/100; f=lambda m:440*2**((m-69)/12)
    def pl(t,m,g,d,br=1.0):
        i=int(t*SR); n=min(int(d*SR),N-i)
        if n<=0 or i<0: return
        q=np.arange(n)/SR; w=sum(np.sin(2*np.pi*f(m)*k*q)*br**(k-1)/k*np.exp(-q*(5+k*2.5)/d*.7) for k in range(1,6)); x[i:i+n]+=w*np.minimum(1,q/.004)*g
    dark=[(M.X(5,3),s(8))]; maj=[(48,[60,64,67]),(45,[57,60,64]),(53,[60,65,69]),(55,[59,62,67])]; mn=[(45,[57,60,64]),(44,[56,59,64]),(41,[57,60,65]),(40,[56,59,64])]
    mel=[[72,None,76,79,None,76,74,72],[69,None,72,76,None,72,71,69],[77,None,76,74,None,72,69,72],[74,None,71,74,79,None,77,74]]; mm=[[69,None,68,69,None,72,None,69],[68,None,71,None,68,None,64,None],[65,None,69,72,None,69,None,65],[64,None,68,None,71,None,68,None]]
    k=0; t=0
    while t<D-1.5:
        dk=any(a<=t<b for a,b in dark); br=(k//8)%4; r,c=(mn if dk else maj)[br]; e=k%8
        if e in(0,4): pl(t,r-12+(7 if e==4 else 0),.55,.7,.5)
        if e in(2,6): [pl(t+j*.012,m,.17,.32,.7) for j,m in enumerate(c)]
        m=(mm if dk else mel)[br][e]; (k//32)%2==(0 if not dk else (k//32)%2) and m and pl(t,m,.17,.38,.6)
        if e%2==0: 
            i=int(t*SR); n=min(1800,N-i); x[i:i+n]+=hp_fast(np.random.default_rng(k).standard_normal(1800),5000)[:n]*np.exp(-np.arange(n)/300)*(.05 if e in(0,4) else .10)
        t+=bt/2*(1.12 if k%2==0 else .88); k+=1
    x*=np.clip(np.arange(N)/SR/.5,0,1)*np.clip((D-np.arange(N)/SR)/2,0,1); return lp_fast(x,5200)/np.abs(x).max()*.8
def sfx():
    X=M.X; C=M.CUTS; E=[(max(0,c-.2),["w1","w2","w4","w3"][i%4],.6,None) for i,c in enumerate(C[:-1])]
    E+=[(X(i,k)+.05,"pop",.5,820+int((i*97+k*61)%420)) for i in range(17) for k in range(M.NP[i]) if i!=16 and not(i==14 and k==1)]
    E+=[(t+.05,"impact",.8,None) for t in(X(0,2),X(2),X(3,2),X(5,4),X(7,2),X(10,5),X(11,1),X(12)+.2,X(13,4)+.65,X(14,4))]
    E+=[(t,"ding",.45,f) for t,f in((X(1,1),1320),(X(4,3),1568),(X(7)+.2,1568),(X(9,3),1760),(X(10,5)+.9,1568),(X(11,1)+.75,1760),(X(13,5)+.4,1568),(X(13,8),1320),(X(15,1)+.1,1568),(s(17)+.1,1760))]
    E+=[(X(16,k)+.05,"ding",.3,1200+k*200) for k in range(3)]+[(X(8,1)+.4+i*.35,"ding",.22,2300) for i in range(4)]+[(X(11)+i*.12,"tick",1.0,None) for i in range(7)]
    E+=[(t,"boing",.55,None) for t in(X(4)+.1,X(6,1),X(6,3))]+[(X(5,1)+.05+i*.10,"thump",.4,None) for i in range(5)]+[(t,"clap",.6,None) for t in(X(9,3)+.3,s(17)+1.4)]+[(X(14,3),"boom",.5,None),(X(13,2),"note",.6,None),(X(15,1),"note",.7,None)]
    return E
if __name__=="__main__":
    v=sys.argv[1]; todo=[int(i) for i in sys.argv[2:]] or range(len(M.FN))
    with ProcessPoolExecutor(2) as ex: list(ex.map(seg_,todo))
    D=M.END; open(f"{O}/l.txt","w").write("".join(f"file '{i:02d}.mp4'\n" for i in range(len(M.FN)))); sh=lambda *a:subprocess.run(["ffmpeg","-y","-v","error",*a],check=True)
    sh("-f","concat","-safe","0","-i",f"{O}/l.txt","-c","copy",f"{O}/video.mp4"); A.write(f"{O}/m.wav",music(D)); A.write(f"{O}/s.wav",A.make_sfx(sfx(),D))
    fc=f"[0:a]aresample=44100,aformat=channel_layouts=stereo,highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,volume=1.6,apad=whole_dur={D}[v];[v]asplit=2[v1][k];[1:a]volume=0.34[m];[m][k]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[md];[2:a]volume=0.5[s];[v1][md][s]amix=inputs=3:normalize=0:duration=longest,loudnorm=I=-14:TP=-1.5:LRA=11,atrim=0:{D}[a]"
    sh("-i",v,"-i",f"{O}/m.wav","-i",f"{O}/s.wav","-filter_complex",fc,"-map","[a]","-ar","44100",f"{O}/mix.wav")
    sh("-i",f"{O}/video.mp4","-i",f"{O}/mix.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-movflags","+faststart","videos/story_cart.mp4"); print("done",D)

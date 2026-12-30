"""spaces the voice lines and writes beat + phrase times. usage: raw.wav phrases.json out.wav"""
import sys,json,wave,numpy as np
P=json.load(open(sys.argv[2]))
B=[0]+[p[0] for p in P[1:]]
G={2:.45,4:.35,5:.35,6:.45,7:.35,8:.4,9:.3,10:.5,12:.45,13:.4,14:.5,16:.35,17:.5}
w=wave.open(sys.argv[1]); sr=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels())[:,0]
o=[];L=[];PP=[];n=0
for i,b in enumerate(B):
    if i: z=np.zeros(int(G.get(i,.2)*sr),np.int16); o.append(z); n+=len(z)
    a=int((b-.05)*sr) if i else 0; e=int((B[i+1]-.05)*sr) if i+1<len(B) else len(x); q=x[a:e].astype(float).copy(); f=int(.008*sr); q[:f]*=np.linspace(0,1,f); q[-f:]*=np.linspace(1,0,f)
    PP.append([round(n/sr+t-a/sr,2) for t in P[i]]); L.append(PP[-1][0]); o.append(q.astype(np.int16)); n+=len(q)
L.append(round(n/sr,2)); D=[round((B[i+1] if i+1<len(B) else len(x)/sr)-B[i],2) for i in range(len(B))]
v=wave.open(sys.argv[3],"wb"); v.setnchannels(1); v.setsampwidth(2); v.setframerate(sr); v.writeframes(np.concatenate(o).tobytes()); v.close(); json.dump(dict(L=L,D=D,P=PP),open("engine/story_cart_beats.json","w")); print(L[-1],L)

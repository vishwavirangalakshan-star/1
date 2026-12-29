import wave,sys,numpy as np
for f in sys.argv[1:]:
    w=wave.open(f);sr=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768
    k=int(sr*.02);r=np.sqrt((x[:len(x)//k*k].reshape(-1,k)**2).mean(1));S=[];st=None;q=0
    for i,v in enumerate(r):
        if v>.008:
            if st is None: st=i
            q=0
        elif st is not None:
            q+=1
            if q>=11:S.append((round(st*.02,2),round((i-q+1)*.02,2)));st=None;q=0
    if st is not None:S.append((round(st*.02,2),round(len(r)*.02,2)))
    print(f,len(x)/sr);print(' '.join(f'{a}-{b}' for a,b in S))

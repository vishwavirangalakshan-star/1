import re
s=open('bed.py').read()
i=s.index("H='mixkit-'")
head=s[:i].replace("D=72.1","D=373.3").replace("np.arange(11,66,.75)","np.concatenate([np.arange(11,66,.75),np.arange(84,132,.75),np.arange(146,161,.75),np.arange(173.25,208.5,.75),np.arange(213,241,.75),np.arange(263.25,292,.75),np.arange(297.75,333.75,.75),np.arange(335.25,346.5,.75),np.arange(362.25,369,.75)])").replace("'bed.wav'","'bed2.wav'")
# sea ambience: only on underwater/ocean scenes
a=head.index("w=lp(");b=head.index("def hit(")
head=head[:a]+'''w=lp(rng.standard_normal(n),260);w/=np.abs(w).max()
sea=np.zeros(n)
for a,b in [(4.5,22),(67.6,71.5),(101,145),(150,174),(191.5,202),(243.5,264),(357.5,373.3)]:
    sea=np.maximum(sea,np.clip((t-a)/1.2,0,1)*np.clip((b-t)/1.2,0,1))
out+=(w*sea*.10*(1+.4*np.sin(2*np.pi*t/7)))[:,None]
'''+head[b:]
old=s[i:s.index("out*=np.clip")].replace("hit(H+'cinematic-tunnel-reverb-woosh-1486.wav',67.3,.24,4.2)","hit(H+'cinematic-tunnel-reverb-woosh-1486.wav',67.3,.24,3.6)")
new='''
AIR,ARR,FAST,TUN,HB=H+'air-woosh-1489.wav',H+'arrow-whoosh-1491.wav',H+'cinematic-whoosh-fast-transition-1492.wav',H+'cinematic-tunnel-reverb-woosh-1486.wav',H+'cinematic-transition-swoosh-heartbeat-trailer-488.wav'
o=71
for a in(1.3,4.4,6.0,7.5):hit(S,o+a,.10)
hit(AIR,o+8.5,.14);hit(ARR,o+13,.14);hit(FAST,o+17.4,.16);hit(AIR,o+21.3,.12);hit(FAST,o+29.5,.16);hit(AIR,o+36,.12);hit(S,o+38.9,.12)
hit(TUN,o+41.1,.18,4);hit(S,o+45.5,.12);hit(FAST,o+46.8,.16);hit(ARR,o+52,.14);hit(AIR,o+56.6,.12);hit(TUN,o+59.2,.16,3)
hit(AIR,o+67.3,.14);hit(FAST,o+71.8,.14)
for a in(74.8,76.5,77.8):hit(S,o+a,.11)
hit(AIR,o+79.5,.12);hit(TUN,o+84.4,.20,4.2);hit(S,o+92.5,.12)
o=166.5
hit(HB,o-.6,.26,6.2);hit(FAST,o+4.8,.16);hit(AIR,o+7,.13);hit(S,o+11.8,.11);hit(S,o+14,.11);hit(FAST,o+19.2,.13);hit(ARR,o+22.4,.13)
hit(AIR,o+24.6,.13);hit(AIR,o+29.4,.12);hit(FAST,o+31,.13)
for k in range(8):hit(S,o+32.6+k*.13,.035)
hit(AIR,o+34.2,.12);hit(ARR,o+36,.12);hit(S,o+40.2,.12);hit(FAST,o+43.8,.15);hit(TUN,o+45.9,.16,3.5);hit(FAST,o+53.4,.14);hit(AIR,o+56.7,.12)
for a in(60.8,63.1,65.0):hit(S,o+a,.11)
hit(ARR,o+69.6,.13)
o=243.5
hit(AIR,o-.3,.13);hit(TUN,o+3.1,.14,3);hit(FAST,o+5.8,.12);hit(S,o+11.9,.11);hit(AIR,o+20,.12);hit(S,o+26.3,.13);hit(ARR,o+28,.12);hit(ARR,o+34,.12);hit(TUN,o+38.6,.15,3)
hit(FAST,o+40.7,.13);hit(AIR,o+44.4,.14);hit(HB,o+48.2,.18,3);hit(FAST,o+50.1,.12);hit(S,o+52.3,.12);hit(AIR,o+54,.12);hit(FAST,o+63,.16)
for a in(65.2,65.9,66.5,67.15):hit(S,o+a,.10)
hit(FAST,o+71.6,.13);hit(AIR,o+73.8,.12);hit(TUN,o+80.5,.18,3.5)
for a in(83.6,84.4,85.4,86.1):hit(S,o+a,.10)
hit(FAST,o+91.3,.14)
for a in(93.5,95.4,98.7):hit(S,o+a,.11)
hit(AIR,o+104.1,.12);hit(TUN,o+109.6,.20,3.5);hit(AIR,o+114.2,.12);hit(FAST,o+117.9,.15);hit(AIR,o+120.2,.11)
'''
tail=s[s.index("out*=np.clip"):].replace("'bed.wav'","'bed2.wav'").replace("(D-t)/1.3","(D-t)/2.6")
a=head.index("for k in range(int(D/seg)+2):");b=head.index("# soft pulse")
head=head[:a]+'''T0=t
for k in range(int(D/seg)+2):
    s=k*seg-1.5;i0=max(0,int(s*sr));i1=min(n,int((s+seg+3)*sr))
    if i0>=i1: continue
    t=T0[i0:i1];env=np.clip((t-s)/3,0,1)*np.clip((s+seg+3-t)/3,0,1)
    for i,f in enumerate(ch[k%4]):
        for c in range(2):
            for d in(-.25,.3):
                ph=rng.random()*6.28;ff=f+d*(1 if c else -1)*(.4+i*.15);p=2*np.pi*ff*t+ph
                out[i0:i1,c]+=env*(np.sin(p)+.35*np.sin(2*p)+.12*np.sin(3*p))*.03/(1+i*.35)
t=T0
'''+head[b:]
exec(head+old+new+tail)

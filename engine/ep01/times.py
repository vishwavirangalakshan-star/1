# estimated keys until the audio arrives
T3=dict(danger=.6,shark=3,spy=4.2,boat=5.8,year=8.3,week=13.2,ten=15.6,acc=18,trf=24,rep=27,find=29,lift=30.5,join=32,strand=33.7,low=35.2,cost=37.5,sev=41,who=44.5,atl=47,km=49.5,p250=52,pac=54.5,p400=57,three=61,asn=62.5,sbc=65,nec=67,nin=69,pay=73,bld=74.2,empty=77)
T4=dict(apt=2.5,short=6.5,y5=8.5,iru=12,y20=17,own=19,buy=22,dbl=26,catch=24.5,sup=33,push=37,imag=39.5,next=42,chg=44.5,why=46.5,bec=49,not_=51,y10=53.5,tel=55,thr=56.5,flip=62.5,goog=65,meta=66,amz=66.6,msft=67.2,thr2=70,rent=72,atl2=74,led=77,road=82,ads=84.5,cld=85.3,vid=86.2,ai=87,cent=90,so=92,man=94,cow=96.5,tec=100,flash=109,hair=112,hose=115,ship=118,cont=119,how=122)
S3=[('a1',0),('a2',T3['year']-.4),('a3',T3['trf']-3.6),('a4',T3['rep']-.4),('a5',T3['cost']-.4),('a6',T3['atl']-.4),('a7',T3['three']-1.6)]
S4=[('b1',0),('b2',T4['own']-.4),('b3',T4['dbl']-2.4),('b4',T4['imag']-.4),('b5',T4['bec']-.4),('b6',T4['y10']-.4),('b7',T4['rent']-.4),('b8',T4['road']-2.6),('b9',T4['so']-.4),('b10',T4['tec']+4.3),('b11',T4['hose']-.4),('b12',T4['ship']-.5)]
E3,E4,O4=81,129,247.5
exec(open('times_real.py').read()) if __import__('os').path.exists('times_real.py') else None
import json
j=lambda d:json.dumps({k.rstrip('_'):v for k,v in d.items()})
l=lambda S,E:'['+','.join(f"[{n},{round(a,2)},{round(S[i+1][1] if i+1<len(S) else E,2)}]" for i,(n,a) in enumerate(S))+']'
open('three.js','w').write(f"const T3={j(T3)},T4={j(T4)},O4={O4};\n"+open('three_body.js').read()+f"\nconst P3={l(S3,E3)},P4={l(S4,E4)};\n")

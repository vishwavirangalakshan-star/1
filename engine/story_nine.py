"""Prices that end in nine (field test with a clothing catalogue). Cut-paper world. Original drawings; TLM's own logo."""
from reel7 import *
K=Kit(__file__,[5,5,4,6,4,3,4,9,3,3,3,4,7,5,2,3,3]); X=K.X; H_=K.head
TAN=(.96,.88,.66); BUY=[WOMAN,GIRL,dict(skin=SK3,top=TEAL,bot=NAVY,skirt=1,hs="bun",hair=(.45,.28,.17),short=1),dict(skin=SK1,top=(.70,.45,.70),bot=MAROON,skirt=1,hs="long",short=1)]
def ptag(c,x,y,k,t,col=RED,fg=WHITE,rot=0.0,T=0):
    if k<=.01: return
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); cut(c,[(-300,-150),(210,-150),(320,0),(210,150),(-300,150)],col,d=15); cut(c,[(-280,-130),(200,-130),(294,0),(200,130),(-280,130)],lt(col,.10),d=0); dot(c,255,0,20,CREAM); flat(c,t,-40,0,190,fg,maxw=460); c.restore()
def dress(c,x,y,k,col=RED,sway=0):
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k,k); c.rotate(sway); line(c,[(0,-300),(0,-262)],8,INK); strip(c,(0,-262),(-80,-216),12,KRAFT,3); strip(c,(0,-262),(80,-216),12,KRAFT,3)
    cut(c,[(-86,-216),(-40,-222),(0,-180),(40,-222),(86,-216),(70,-90),(62,-30),(170,230),(-170,230),(-62,-30),(-70,-90)],col,False,12); cut(c,box(-66,-50,132,34),dk(col,.65),d=3); [dot(c,-90+i*45,120+(i%2)*40,11,lt(col,.55)) for i in range(5)]; c.restore()
def cat(c,x,y,k,pr="",col=RED,T=0,d=1):
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k,k); cut(c,box(-250,-340,500,680),WHITE,d=16); cut(c,box(-250,-340,500,90),NAVY,d=0); flat(c,"FASHION",0,-295,70,WHITE); d and dress(c,0,60,.95,col); pr and word(c,pr,0,285,120,WHITE,1,back=RED if pr!="$39" else GREEN); c.restore()
def S0(c,T):
    a,b,d,e=[X(0,k) for k in(1,2,3,4)]; rays(c,MUST if T<b else TEAL,lt(MUST,.2) if T<b else lt(TEAL,.1),T)
    z=1.25 if T<e else 1.0; ptag(c,540,760,z*P(T,X(0)),"Rs 1000",NAVY,rot=-.04); ptag(c,540,1220 if T<e else 1260,(1.25 if T<e else 1.45+.05*math.sin(T*6))*P(T,a),"Rs 999",RED,rot=.03)
    T<b and H_(c,"WHICH ONE?",T,X(0)+.2,300,180,CREAM); T<d and H_(c,"ONLY Rs 1 LESS",T,b,300,170,RED)
    if T>d: eye(c,540,430,.80*P(T,d),.1*math.sin(T*3),1.0 if T>e else -.2,T)
    T>e and word(c,"YOUR EYE GOES HERE",540,1560,130,INK,P(T,e),back=MUST)
def S1(c,T):
    a,b,d,e=[X(1,k) for k in(1,2,3,4)]
    if T<b: stage(c,(.82,.88,.90),(.58,.62,.66)); pup(c,250,1760,1.3,T,DOC1,expr="hm",rh=(140,-420)); pup(c,850,1760,1.3,T,DOC2,face=-1,expr="ok",rh=(140,-420)); ptag(c,540,860,.95,"Rs 999",RED); H_(c,"DOES IT WORK?",T,X(1),280,180,NAVY); H_(c,"THEY TESTED IT",T,a,470,160,RED)
    elif T<d: rays(c,RED,lt(RED,.1),T); word(c,"A SHOCK",540,960,340,WHITE,P(T,b),back=NAVY,rot=-.04)
    else:
        rays(c,TAN,(.98,.92,.76),T)
        for i,(t0,t,cl,x) in enumerate(((d,"PRICE",RED,300),(e,"SALES",GREEN,780))): h=560*eout(seg(T,t0,t0+.7)); h>5 and (cut(c,box(x-90,1560-h,180,h),cl,d=12),cut(c,[(x-150,1560-h),(x+150,1560-h),(x,1420-h)],cl,d=10),word(c,t,x,1680,150,WHITE,P(T,t0),back=cl,maxw=400))
        H_(c,"PRICE WENT UP",T,d,280,170,NAVY); H_(c,"MORE SOLD!",T,e,470,200,MUST)
def S2(c,T):
    a,b,d=X(2,1),X(2,2),X(2,3); rays(c,PINK,lt(PINK,.25),T)
    if T<b: cat(c,540,1130,1.5*P(T,X(2)),"",RED); H_(c,"IN AMERICA",T,X(2),260,160,NAVY); H_(c,"A FASHION CATALOG",T,a,430,140,RED)
    elif T<d: dress(c,540,1130,2.1*P(T,b),RED,.05*math.sin(T*2)); H_(c,"THE SAME DRESS",T,b,290,170,NAVY)
    else: [cat(c,190+i*350,1130,.66*P(T,d+i*.18),"?",RED) for i in range(3)]; H_(c,"3 PRICES",T,d,300,220,RED)
def S3(c,T):
    rays(c,TAN,(.98,.92,.76),T); n=[X(3,0),X(3,2),X(3,4)]; H_(c,"3 GROUPS",T,X(3),260,170,NAVY)
    for i in range(3):
        y=720+i*400; T>n[i]-.02 and ([pup(c,100+j*135,y+190,.60,T,BUY[(i+j)%4],expr="ok",ph=i+j) for j in range(3)],cat(c,560,y,.52*P(T,n[i]),"",RED)); word(c,["$34","$39","$44"][i],880,y,190,WHITE,P(T,X(3,2*i+1)),back=[NAVY,RED,TEAL][i],maxw=300)
def bars3(c,T,t0,hi=1): 
    for i,(p,h,cl) in enumerate((("$34",420,NAVY),("$39",560,RED),("$44",420,TEAL))): h*=eout(seg(T,t0+i*.12,t0+.6+i*.12)); x=220+i*320; h>4 and cut(c,box(x-115,1500-h,230,h),cl if (hi!=1 or i==1) else lt(cl,.35),d=12); word(c,p,x,1610,140,WHITE,P(T,t0),back=cl,maxw=260)
def S4(c,T):
    a,b,d=X(4,1),X(4,2),X(4,3); rays(c,TAN if T<d else MUST,(.98,.92,.76) if T<d else lt(MUST,.2),T)
    if T<d:
        [ptag(c,540,700+i*330,.98*(1 if not(T>a and i) else .9),["$34","$39","$44"][i],[NAVY,RED,TEAL][i],rot=[-.03,.02,-.02][i]) for i in range(3)]; T>b and cross(c,520,700,190,P(T,b))
        H_(c,"WHICH SOLD MOST?",T,X(4),280,160,NAVY) if T<a else H_(c,"THE CHEAPEST?" if T<b else "NO!",T,a if T<b else b,280,170 if T<b else 230,MUST if T<b else RED)
    else: bars3(c,T,d); H_(c,"THE $39 ONE!",T,d,300,210,RED); T>d+.6 and coin(c,540,840+20*math.sin(T*5),2,"$")
def S5(c,T):
    a,b=X(5,1),X(5,2); rays(c,TEAL,lt(TEAL,.1),T)
    if T<a: word(c,"$34",290,960,300,WHITE,1,back=NAVY,maxw=380); word(c,"$39",790,960,300,WHITE,1,back=RED,maxw=380); word(c,"+$5",540,1330,300,INK,P(T,X(5)+.2),back=MUST); H_(c,"$5 MORE",T,X(5),300,210,RED)
    else: bars3(c,T,X(5,1)-.2); H_(c,"BUT DEMAND",T,a,270,180,NAVY); H_(c,"UP BY A THIRD",T,b,460,180,RED)
def S6(c,T):
    a,b,d=X(6,1),X(6,2),X(6,3)
    if T<b: rays(c,TAN,(.98,.92,.76),T); word(c,"$44",540,820,460,WHITE,P(T,X(6)),back=TEAL); T>a and (word(c,"= $34",540,1250,300,WHITE,P(T,a),back=NAVY),H_(c,"NO DIFFERENCE",T,a,300,170,RED)); T<a and H_(c,"AND AT $44?",T,X(6),300,180,NAVY)
    else: rays(c,RED,lt(RED,.1),T); H_(c,"THE SECRET IS",T,b,320,180,NAVY); word(c,"9",540,1080,900+30*math.sin(T*5),MUST,P(T,d))
def S7(c,T):
    k=[X(7,j) for j in range(9)]
    if T<k[1]: rays(c,RED,lt(RED,.10),T); word(c,"WHY?",540,900,480,WHITE,P(T,k[0])); return
    rays(c,(.78,.84,.86),(.83,.88,.90),T)
    if T<k[3]: q=((T-k[1])*.8)%1; cut(c,box(120,760,840,440),WHITE,d=16); [line(c,[(180,850+i*85),(180+720*min(1,max(0,q*4-i)),850+i*85)],22,NAVY if i%2==0 else GREY) for i in range(4)]; strip(c,(260,1350),(800,1350),30,RED,7); cut(c,[(780,1290),(780,1410),(890,1350)],RED,d=7); H_(c,"WE READ",T,k[1],290,190,NAVY); H_(c,"LEFT TO RIGHT",T,k[2],480,170,RED); return
    f=T>k[7]
    for y,t0,d1,d2,t1,cl in((760,k[3],"4","0",k[4],NAVY),(1210,k[5],"3","9",k[6],RED)):
        s_=P(T,t0); hot=T>t1
        if s_>.01: cut(c,box(180,y-200,720,400),WHITE,d=14); flat(c,"$",265,y,220,GREY); flat(c,d1,520,y,(330 if hot else 270)*s_,cl if hot else INK); flat(c,d2,795,y,270*s_,(.62,.62,.62) if hot else INK); hot and ((c.new_sub_path(),c.arc(520,y,175*P(T,t1),0,math.tau),c.set_line_width(18),rgba(c,cl),c.stroke()))
    if T<k[7]: H_(c,"40 STARTS WITH 4",T,k[3],280,150,NAVY) if T<k[5] else H_(c,"39 STARTS WITH 3",T,k[5],280,150,RED)
    else: H_(c,"YOUR BRAIN GRABS",T,k[7],250,140,NAVY); H_(c,"THE FIRST NUMBER",T,k[8],410,150,RED); word(c,"3 FEELS SMALLER",540,1570,170,INK,P(T,k[8]+.5),back=MUST)
def S8(c,T):
    a,b=X(8,1),X(8,2); rays(c,MUST,lt(MUST,.2),T)
    if T<a: word(c,"ONE MORE",540,780,300,WHITE,P(T,X(8)),back=NAVY); word(c,"THING",540,1120,340,WHITE,P(T,X(8)+.15),back=RED); return
    ptag(c,540,980,1.4*P(T,a),"Rs 499",RED,rot=.03*math.sin(T*3)); pup(c,250,1840,1.0,T,WOMAN,expr="wow" if T>b else "ok",rh=(110,-440)); pup(c,830,1840,1.0,T,MAN,face=-1,expr="wow" if T>b else "ok",rh=(110,-440)); H_(c,"ENDS WITH 9?",T,a,280,180,NAVY); H_(c,"FEELS LIKE AN OFFER",T,b,470,140,RED)
def S9(c,T):
    a,b=X(9,1),X(9,2); sheet(c,(.84,.74,.58)); [cut(c,ell((i*317)%1080,(i*211)%1900,90,60,10),(.81,.70,.54),True,0) for i in range(14)]; cut(c,ell(540,1000,300,300,22),(.55,.40,.28),True,14); flat(c,"?" ,540,1000,430,CREAM)
    if T<b: H_(c,"WHO STARTED IT?",T,X(9),290,170,NAVY); H_(c,"NOBODY KNOWS",T,a,470,170,RED)
    else: H_(c,"ABOUT 100 YEARS OLD",T,b,290,190,RED); [ptag(c,250+(i%2)*560,1430+(i//2)*190,.46*P(T,b+i*.1),["99c","$1.99","$4.99","49c"][i],[MAROON,TEAL,NAVY,MAROON][i],rot=.05*(1-2*(i%2))) for i in range(4)]
def S10(c,T):
    a,b=X(10,1),X(10,2)
    if T<a: rays(c,RED,lt(RED,.1),T); cut(c,[(540,560),(900,1220),(180,1220)],MUST,d=18); flat(c,"!",540,1000,420,INK); H_(c,"BE CAREFUL",T,X(10),320,210,NAVY); return
    w=T>b; rays(c,(.72,.74,.74) if w else TAN,(.78,.80,.79) if w else (.98,.92,.76),T); [ptag(c,210+(i%3)*330,640+(i//3)*240,.48*P(T,a+i*.05),"OFFER",(.62,.60,.60) if w else [RED,TEAL,MUST,NAVY][i%4],rot=N(i*7,.09)) for i in range(12) if T>a+i*.05]; T<b and H_(c,"OFFERS ON EVERYTHING?",T,a,300,130,NAVY); H_(c,"OFFER LOSES POWER",T,b,300,150,RED); w and pup(c,540,1920,.8,T,MAN,expr="hm")
def S11(c,T):
    a,b,d=X(11,1),X(11,2),X(11,3)
    if T<a: rays(c,NAVY,lt(NAVY,.08),T); word(c,"THE BIGGEST",540,780,290,WHITE,P(T,X(11))); word(c,"MISTAKE",540,1110,400,RED,P(T,X(11)+.2),back=CREAM); return
    DAY(c); shop(c,540,GY,1.35,"MY SHOP",(.93,.80,.58),TEAL); ptag(c,480,1235,.30,"Rs 999",RED); T<b and pup(c,890,1780,1.0,T,OWNER,face=-1,expr="glad",rh=(120,-440))
    if T>=b: v=(T-b)*220; [pup(c,((i*300+v)%1500)-150,1800+(i%2)*50,.95,T,[MAN,WOMAN,OLDM,GIRL,KID][i],walk=1,expr="ok",held=phn,rh=(80,-360),ph=i) for i in range(5)]
    H_(c,"A GREAT PRICE",T,a,270,180,GREEN) if T<b else (H_(c,"BUT THE ROAD",T,b,270,180,NAVY),H_(c,"CAN'T SEE IT",T,d,450,180,RED))
def S12(c,T):
    a,b,b1,d,d1,d2=[X(12,k) for k in range(1,7)]
    if T<b: rays(c,TAN,(.98,.92,.76),T); K.three(c,1,X(12),T); K.lab(c,"PICK YOUR BEST 3",T,a); [(cut(c,box(110+i*320,760,240,360),[RED,TEAL,MUST][i],d=14),flat(c,["TEA","RICE","SOAP"][i],230+i*320,900,120,WHITE if i<2 else INK,maxw=200),tick(c,300+i*320,1090,60,P(T,a+.4+i*.2))) for i in range(3) if T>a+i*.15]; pup(c,540,1840,1.05,T,OWNER,expr="glad",rh=(130,-440))
    elif T<d: rays(c,(.36,.60,.62),(.42,.66,.66),T); K.three(c,2,b,T); K.lab(c,"END WITH 9",T,b1); q=T>b1+.7; ptag(c,560,900,1.35,"Rs 499" if q else "Rs 500",RED if q else NAVY,rot=-.03); q and tick(c,880,1200,130,P(T,b1+.8)); pup(c,240,1840,1.05,T,OWNER,expr="glad",rh=(130,-440))
    else: DAY(c); shop(c,540,GY,1.3,"",(.93,.80,.58),TEAL,brd=0); K.three(c,3,d,T); K.lab(c,"BIG, TO THE ROAD",T,d2 if d2-d1<.6 else d1+.3,RED); k=eout(seg(T,d1,d1+.6)); T>d1 and ptag(c,540,810,.35+1.15*k,"Rs 499",RED); [pup(c,((i*330+(T-d)*170)%1500)-200,1810,.95,T,[MAN,WOMAN,GIRL,KID][i],walk=1,expr="wow",tilt=-.25,ph=i) for i in range(4)]
def scr(k,w,h,T): j=int(T*1.0)%3; sun(k,w,h,T,[(.75,.06,.12),(.03,.36,.42),(.10,.14,.40)][j],[(.90,.14,.16),(.06,.47,.52),(.16,.22,.55)][j]); flat(k,["RICE","SHIRT","LUNCH"][j],w*.5,h*.26,h*.30,(1,1,1)); flat(k,["Rs 199","Rs 999","Rs 499"][j],w*.5,h*.66,h*.50,(1,.9,.2),maxw=w*.86)
def S13(c,T):
    if K.tlm(c,T,13,2,scr): return
    DAY(c); shop(c,540,GY,1.3,"",(.93,.80,.58),TEAL,brd=0); led(c,540,800,860,440,lambda k:scr(k,860,440,T),1,px=6); [pup(c,130+j*270,1800,.88,T,[MAN,WOMAN,OLDM,GIRL][j],face=1 if j<2 else -1,expr="wow",tilt=-.2,ph=j) for j in range(4)]; H_(c,"NEW PRICE, NEW DAY",T,X(13),240,140,NAVY); H_(c,"ON AN LED SCREEN",T,X(13,1),410,150,RED)
def THUMB(c):
    setT(1); rays(c,TEAL,lt(TEAL,.1),0); word(c,"HIGHER PRICE",540,320,190,WHITE,1,back=NAVY); word(c,"MORE SOLD",540,530,200,INK,1,back=MUST); ptag(c,540,840,1.05,"$34",NAVY,rot=-.04); ptag(c,540,1220,1.5,"$39",RED,rot=.03); tick(c,900,1380,110,1); word(c,"THE SECRET OF NUMBER 9",540,1590,100,WHITE,1,back=RED); tex(c)
def cues(E): E+=[(X(4,3)+.6,"clap",.5,None),(X(6,3),"ding",.6,1760),(X(4,2),"boing",.5,None),(X(12,3)+.7,"ding",.5,1760),(X(7,4),"ding",.35,900),(X(7,6),"ding",.4,1320),(X(10),"boing",.5,None),(X(12,1)+.4,"tick",1,None),(X(12,1)+.6,"tick",1,None),(X(12,1)+.8,"tick",1,None)]
K.wipe=0; K.key=5; K.bpm=116; K.tune=2; K.dark=[(10,1,11)]; K.hits=[(0,1),(1,2),(1,4),(4,3),(6,3),(7,0),(11,0)]; K.run(globals()); frame=K.frame

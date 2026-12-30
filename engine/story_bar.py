"""The first barcode (Miami beach 1948-49, Troy Ohio 1974). Cut-paper world. Original drawings; TLM's own logo."""
from reel7 import *
K=Kit(__file__,[3,4,5,4,6,7,4,2,7,3,3,5,8,4,2,3,3]); X=K.X; H_=K.head
JOE=dict(skin=SK3,top=WHITE,bot=(.30,.42,.56),hair=(.32,.22,.15),short=1); CASH=dict(skin=SK3,top=RED,bot=NAVY,skirt=1,hs="bun",hair=(.58,.36,.20),short=1,apron=CREAM)
G74=[dict(skin=SK3,top=(.80,.55,.22),bot=(.42,.30,.22),hair=(.28,.20,.15),mus=1),dict(skin=SK1,top=TEAL,bot=(.58,.24,.30),skirt=1,hs="long"),dict(skin=SK3,top=(.56,.62,.40),bot=(.36,.34,.40),hs="bald",hair=GREY),dict(skin=SK3,top=PINK,bot=(.50,.30,.44),skirt=1,hs="bun",hair=(.36,.22,.16))]
def beach(c): sheet(c,(.55,.80,.88)); cut(c,ell(860,360,120,120,18),MUST,True,10); cloud(c,260,420,1.1); cut(c,box(-60,880,1200,300),(.16,.52,.62),d=10); [line(c,[(i*170-80,940+(i%3)*60),(i*170,930+(i%3)*60)],7,WHITE,.6) for i in range(8)]; cut(c,[(-60,1120),(300,1150),(760,1110),(1140,1140),(1140,2000),(-60,2000)],(.94,.84,.62),True,12); [dot(c,(i*191)%1080,1220+(i*137)%680,4,(.80,.68,.46)) for i in range(60)]
BEACH=cached(beach)
def palm_(c,x,y,k,T): c.save(); c.translate(x,y); c.scale(k,k); [strip(c,(-30+j*12,-j*110),(-18+j*12,-(j+1)*110),46-j*3,KRAFT,6) for j in range(6)]; [cut(c,[(50,-660),(50+300*math.cos(a)*.6,-660+300*math.sin(a)*.6-70),(50+320*math.cos(a),-660+320*math.sin(a)),(50+300*math.cos(a)*.5,-660+300*math.sin(a)*.5+20)],GREEN,True,6) for a in[-.2+.04*math.sin(T),.5,-1.0,-2.2,3.4,2.6]]; c.restore()
def store(c):
    sheet(c,(.90,.84,.70)); cut(c,box(-60,360,1200,60),TEAL,d=8)
    for r in range(4):
        y=640+r*180; cut(c,box(-60,y,1200,26),(.60,.42,.28),d=7)
        for i in range(15): x=-10+i*78; cc=[RED,MUST,TEAL,GREEN,PINK,CREAM][(i*5+r*3)%6]; w=24+(i*r)%9; h=70+(i*37+r*17)%50; cut(c,box(x-w,y-h,2*w,h),cc,d=4); cut(c,box(x-w,y-h*.62,2*w,h*.26),CREAM,d=0)
    cut(c,box(-60,1290,1200,800),(.80,.72,.60),d=12)
STORE=cached(store)
def reg(c,x,y,k,T,txt=""): c.save(); c.translate(x,y); c.scale(k,k); cut(c,box(-130,-150,260,150),(.42,.44,.50),d=9); cut(c,box(-100,-270,200,110),INK,d=7); cut(c,box(-16,-170,32,30),GREY,d=2); flat(c,txt,0,-215,70,(.45,1,.6),maxw=180); [[cut(c,box(-100+i*42,-120+j*36,30,24),CREAM,d=2) for i in range(5)] for j in range(3)]; c.restore()
def counter(c,y=1500): cut(c,box(-60,y,1200,500),(.62,.40,.27),d=14); cut(c,box(-60,y-26,1200,52),(.32,.34,.40),d=8)
def gum(c,x,y,k,rot=0,bc=1): c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); cut(c,box(-190,-60,380,120),MUST,d=10); cut(c,box(-190,-60,70,120),RED,d=0); flat(c,"GUM",-10,0,92,RED); bc and bars(c,125,0,96,84); c.restore()
def queue(c,T,n=6,mv=0): [pup(c,980-i*170-mv,1840+(i%2)*30,.95,T,G74[i%4],expr="mad" if i%2 else "sad",ph=i,rh=(70,-330),tilt=.1*math.sin(T*2+i)) for i in range(n)]
def S0(c,T):
    a,b=X(0,1),X(0,2)
    if T<a: rays(c,TEAL,lt(TEAL,.1),T); t=T-X(0); bars(c,540,980,820,520,seg(t,0,.9)); ly=740+((t*380)%480); line(c,[(110,ly),(970,ly)],12,RED,.9); H_(c,"FIRST ITEM SOLD",T,X(0)+.1,300,170,NAVY); H_(c,"BY BARCODE?",T,X(0)+1.0,480,180,RED)
    elif T<b: rays(c,MUST,lt(MUST,.2),T); cut(c,rbox(230,800,620,480,50),(.45,.30,.22),d=16); cut(c,rbox(280,850,400,380,60),(.74,.84,.84),d=4); [dot(c,765,920+i*90,26,CREAM) for i in range(3)]; [strip(c,(540,800),(540+g*150,620),12,INK,4) for g in(-1,1)]; H_(c,"NOT A TV",T,a,320,200,NAVY); cross(c,540,1030,260,P(T,a+.3))
    else: rays(c,RED,lt(RED,.1),T); gum(c,540,1050,2.2*P(T,b),.06*math.sin(T*3)); H_(c,"A PACK OF GUM!",T,b,330,190,CREAM)
def sandlines(c,T,q,full=1):
    for i in range(4):
        w=[34,16,46,20][i]; x=[330,450,580,720][i]; L_=430*q; L_>8 and (strip(c,(x+4,1330),(x+4,1330+L_),w+10,(.74,.60,.38),0),strip(c,(x,1330),(x,1330+L_),w,(.62,.48,.29),0))
def S1(c,T):
    a,b,d=X(1,1),X(1,2),X(1,3); BEACH(c); palm_(c,150,1240,1.0,T); sandlines(c,T,eout(seg(T,b,b+.8)))
    if T<a: bulb_(c,540,760,1.3*P(T,X(1)),T); H_(c,"THE IDEA CAME...",T,X(1),290,170,NAVY)
    else: H_(c,"AT THE BEACH",T,a,270,190,RED); T<d and H_(c,"DRAWN IN SAND",T,b,460,160,NAVY); H_(c,"JUST 4 LINES",T,d,460,170,MUST)
def bulb_(c,x,y,k,T): k>.01 and (glow(c,x,y,420*k,(1,.85,.4),.6),cut(c,ell(x,y,130*k,130*k,18),MUST,True,9),cut(c,box(x-52*k,y+116*k,104*k,80*k),GREY,d=6),[line(c,[(x+175*k*math.cos(u),y+175*k*math.sin(u)),(x+230*k*math.cos(u),y+230*k*math.sin(u))],12,MUST) for u in[i*math.pi/5-math.pi for i in range(6)]])
def S2(c,T):
    a,b,d,e=[X(2,k) for k in(1,2,3,4)]
    if T<b: rays(c,NAVY,lt(NAVY,.08),T); word(c,"1948",540,780,480,MUST,P(T,X(2))); word(c,"AMERICA",540,1140,220,WHITE,P(T,a),back=RED); return
    STORE(c)
    if T<e: counter(c); pup(c,300,1560,1.25,T,CASH,rh=(130,-330),expr="hm",tilt=.1) if 0 else pup(c,280,1500,1.2,T,CASH,rh=(150+20*math.sin(T*4),-330),expr="hm"); counter(c); reg(c,640,1480,1.5,T,"..."); stopw(c,880,860,130,T*2,T) if 0 else None; H_(c,"BIG PROBLEM",T,b,270,190,RED); H_(c,"SLOW CHECKOUT",T,d,460,160,NAVY)
    else: queue(c,T); H_(c,"LONG LINES",T,e,280,210,RED)
def S3(c,T):
    a,b,d=X(3,1),X(3,2),X(3,3)
    if T<b: rays(c,(.96,.86,.62),(.98,.91,.73),T); pup(c,540,1740,1.7,T,JOE,expr="hm" if T>a else "glad",rh=(40,-500) if T>a else (120,-420)); H_(c,"JOE WOODLAND",T,X(3),290,180,NAVY); H_(c,"NEEDED AN ANSWER",T,a,480,150,RED)
    else:
        BEACH(c); palm_(c,930,1250,1.05,T); [strip(c,p,q,22,RED,6) for p,q in(((380,1740),(620,1500)),((380,1500),(620,1740)),((360,1500),(300,1180)))]; cut(c,box(350,1470,300,44),MUST,d=8); pup(c,460,1800,1.25,T,JOE,expr="hm",rh=(40,-500)); H_(c,"MIAMI BEACH",T,b,280,200,RED); H_(c,"SITTING, THINKING",T,d,470,150,NAVY)
def S4(c,T):
    a=X(4,1); rays(c,(.30,.42,.34),(.35,.48,.39),T); pup(c,540,1800,1.35,T,dict(skin=SK3,top=(.70,.60,.36),bot=(.40,.36,.24),hair=(.32,.22,.15),hat="cap",hc=(.42,.46,.28),short=1,tie=RED),expr="glad",rh=(130,-430)); H_(c,"AS A BOY",T,X(4),260,160,NAVY); H_(c,"HE LEARNED MORSE",T,a,430,150,MUST)
    for j in range(4):
        t0=X(4,2+j); k=P(T,t0); x=[180,420,700,940][j]
        if k>.01: (cut(c,ell(x,760,62*k,62*k,16),WHITE,True,9) if j%2==0 else cut(c,rbox(x-140*k,760-46*k,280*k,92*k,30),RED,d=9))
def S5(c,T):
    b1,b2,b3,b4,b5,b6=[X(5,k) for k in range(1,7)]
    if T<b5:
        BEACH(c); q=eio(seg(T,b1-.05,b1+.8)); sandlines(c,T,q)
        if T<b2: hy=1330+430*q; [strip(c,([330,450,580,720][i],hy),([420,480,560,620][i],hy+230),50,SK3,6) for i in range(4)]; cut(c,ell(520,hy+300,150,120,16),SK3,True,9); strip(c,(540,hy+360),(620,hy+760),130,WHITE,8)
        if T<b2: H_(c,"4 FINGERS DOWN",T,X(5),280,170,NAVY); H_(c,"AND PULL",T,b1,460,190,RED)
        else:
            H_(c,"4 LINES",T,b2,280,210,RED)
            for t0,x,w,t in((b3,580,46,"THICK"),(b4,450,16,"THIN")): T>t0 and (strip(c,(x,1330),(x,1760),w,RED if w>20 else NAVY,3),word(c,t,x+(150 if w>20 else -160),1240,130,WHITE,P(T,t0),back=RED if w>20 else NAVY))
    else:
        rays(c,TEAL,lt(TEAL,.1),T); q=eio(seg(T,b5+.1,b6+.5)); [dot(c,250+i*190,760,46,CREAM) if i%2==0 else cut(c,rbox(170+i*190,725,160,70,24),CREAM,d=6) for i in range(4)]; bars(c,540,1220,780,420,q); H_(c,"DOTS + DASHES",T,b5,290,170,NAVY); H_(c,"BECOME LINES",T,b6,470,180,RED)
def S6(c,T):
    a,b,d=X(6,1),X(6,2),X(6,3); stage(c,(.86,.84,.76),(.52,.40,.32)); pup(c,250,1760,1.3,T,JOE,expr="glad" if T<a else "sad",rh=(140,-420)); k=P(T,X(6)+.1); k>.01 and (c.save(),c.translate(690,960),c.rotate(.05),c.scale(k,k),cut(c,box(-240,-320,480,640),CREAM,d=16),flat(c,"PATENT",0,-230,120,MAROON),bars(c,0,-20,360,220),[line(c,[(-170,140+i*44),(170,140+i*44)],8,GREY) for i in range(3)],cut(c,ell(150,240,56,56,14),RED,True,5),c.restore())
    if T<a: H_(c,"HE GOT A PATENT",T,X(6),280,170,NAVY)
    else: H_(c,"BUT NO USE",T,a,270,190,RED); T>b and H_(c,"NO MACHINE",T,b,460,170,NAVY); H_(c,"COULD READ IT",T,d,630,150,MUST)
def S7(c,T):
    sheet(c,(.30,.32,.44)); q=seg(T,X(7),K.L[8]-.6); y=int(1949+q*25); rays(c,(.24,.27,.42),(.28,.31,.47),T); cut(c,box(230,640,620,640),CREAM,d=20); cut(c,box(230,640,620,150),RED,d=4); [dot(c,340+i*200,640,20,INK) for i in range(3)]; flat(c,str(y),540,1050,330,INK); j=int(q*25); c.save(); c.translate(540,1330+((q*25)%1)*320); c.rotate(((q*25)%1)*.5); cut(c,box(-200,-90,400,200),lt(CREAM,.3),d=8); flat(c,str(y-1),0,10,120,GREY); c.restore(); H_(c,"25 YEARS PASSED",T,X(7),300,170,RED); H_(c,"THE WORLD WAITED",T,X(7,1),480,150,MUST)
def S8(c,T):
    b1,b2,b3,b4,b5,b6=[X(8,k) for k in range(1,7)]
    if T<b2: rays(c,RED,lt(RED,.1),T); word(c,"1974",540,780,480,WHITE,P(T,X(8))); word(c,"JUNE 26",540,1140,230,INK,P(T,b1),back=MUST); return
    STORE(c)
    if T<b3: [pup(c,200+i*230,1800+(i%2)*40,1.0,T,G74[i],expr="ok",ph=i,look=.5) for i in range(4)]; H_(c,"A SHOP IN OHIO",T,b2,290,180,NAVY); return
    pup(c,260,1500,1.25,T,CASH,rh=(190,-300) if T<b5-.2 else (260,-270),expr="glad" if T>b5 else "ok"); counter(c); cut(c,box(470,1452,230,40),INK,d=6); T>b5-.3 and cut(c,[(490,1455),(680,1455),(760,1060),(420,1060)],(1,.25,.2),d=0,a=.35,edge=False); reg(c,890,1480,1.15,T,"67c" if T>b6 else ""); x=440+140*eio(seg(T,b4,b5)); T>b4-.1 and gum(c,x+20,1330,.72,.05*math.sin(T*3))
    if T<b5: H_(c,"THE CASHIER",T,b3,270,180,NAVY); H_(c,"TOOK THE GUM",T,b4,450,170,MUST)
    elif T<b6: word(c,"BEEP!",540,520,360,WHITE,P(T,b5),back=RED,rot=-.05)
    else: word(c,"67 CENTS",540,520,270,INK,P(T,b6),back=MUST)
def S9(c,T):
    a,b=X(9,1),X(9,2)
    if T<a: rays(c,MUST,lt(MUST,.2),T); gum(c,540,1150,1.8,.05*math.sin(T*3)); H_(c,"WHY GUM?",T,X(9),340,260,RED); return
    rays(c,(.36,.60,.62),(.42,.66,.66),T); cut(c,rbox(700,860,300,620,30),RED,d=14); cut(c,box(730,1000,240,240),CREAM,d=0); flat(c,"SOAP",850,1120,110,RED); cut(c,box(420,1060,220,420),TEAL,d=12); flat(c,"RICE",530,1200,90,WHITE); gum(c,230,1420,.72,0); H_(c,"EVEN A TINY PACK",T,a,290,160,NAVY); H_(c,"CAN CARRY IT",T,b,470,180,RED); T>b and [strip(c,(230,1040+10*math.sin(T*8)),(230,1290+10*math.sin(T*8)),30,RED,6),cut(c,[(170,1270+10*math.sin(T*8)),(290,1270+10*math.sin(T*8)),(230,1350+10*math.sin(T*8))],RED,d=5)]
def S10(c,T):
    a,b=X(10,1),X(10,2)
    if T<a: rays(c,NAVY,lt(NAVY,.08),T); [bars(c,200+(i%3)*340,740+(i//3)*260,290*P(T,X(10)+i*.10),190*P(T,X(10)+i*.10),1,INK,3+i) for i in range(12) if T>X(10)+i*.10]; H_(c,"NOW EVERYWHERE",T,X(10),290,170,RED); return
    rays(c,(.96,.86,.62),(.98,.91,.73),T)
    if T<b: bars(c,540,1080,760,460); H_(c,"NOT FOR ITS LOOKS",T,a,320,160,NAVY); cross(c,540,1080,280,P(T,a+.4))
    else: clock(c,540,1130,330,T); H_(c,"IT SAVED TIME",T,b,320,200,RED)
def clock(c,x,y,r,T,sp=2.2): cut(c,ell(x,y,r,r,24),NAVY,True,16); cut(c,ell(x,y,r*.88,r*.88,24),WHITE,True,0); [strip(c,(x+r*.70*math.cos(i*math.pi/6),y+r*.70*math.sin(i*math.pi/6)),(x+r*.80*math.cos(i*math.pi/6),y+r*.80*math.sin(i*math.pi/6)),r*.05,INK,0) for i in range(12)]; [strip(c,(x,y),(x+r*l*math.cos(u),y+r*l*math.sin(u)),r*.07,cl,4) for l,u,cl in((.62,T*sp-1.5,RED),(.42,T*sp/9-.6,INK))]; dot(c,x,y,r*.07)
def S11(c,T):
    a,b,d,e=[X(11,k) for k in(1,2,3,4)]
    if T<b: DAY(c); shop(c,560,GY,1.35,"YOUR SHOP",(.93,.80,.58),TEAL); clock(c,540,760 if 0 else 1650,170,T,4) if T>a else None; H_(c,"IN YOUR SHOP",T,X(11),270,180,NAVY); H_(c,"WHERE DOES TIME GO?",T,a,450,150,RED); return
    rays(c,(.72,.80,.80),(.78,.85,.84),T); pup(c,250,1800,1.2,T,WOMAN,expr="hm",rh=(60,-460)); pup(c,830,1800,1.2,T,OWNER,face=-1,expr="ok",talk=1)
    for i,(t0,t,cl) in enumerate(((b,"ASKING THE PRICE",NAVY),(d,"PAYING",TEAL),(e,"FINDING OFFERS",RED))): T>t0 and word(c,t,540,400+i*230,170,WHITE,P(T,t0),back=cl)
def S12(c,T):
    a,a2,b,b1,d,d1,d2=[X(12,k) for k in range(1,8)]
    if T<b: rays(c,(.96,.88,.66),(.98,.92,.76),T); K.three(c,1,X(12),T); K.lab(c,"BIG PRICE TAGS",T,a); pup(c,210,1820,1.05,T,OWNER,expr="glad",rh=(130,-440)); k=P(T,a+.1); k>.01 and (c.save(),c.translate(620,960),c.rotate(-.06+.03*math.sin(T*2)),c.scale(k,k),cut(c,[(-330,-190),(230,-190),(340,0),(230,190),(-330,190)],RED,d=16),dot(c,270,0,24,CREAM),flat(c,"Rs 250",-60,0,230,WHITE,maxw=500),c.restore()); T>a2 and word(c,"NO NEED TO ASK",620,1330,140,INK,P(T,a2),back=MUST,maxw=640)
    elif T<d: rays(c,(.36,.60,.62),(.42,.66,.66),T); K.three(c,2,b,T); K.lab(c,"PAY BY QR",T,b1); cut(c,rbox(300,520,560,960,70),INK,d=20); cut(c,box(336,600,488,800),WHITE,d=0); qrfake(c,580,900,380); flat(c,"SCAN & PAY",580,1250,110,TEAL); tick(c,860,1380,120,P(T,b1+.8)); pup(c,170,1840,.95,T,OWNER,expr="glad",rh=(130,-430))
    else:
        DAY(c); shop(c,540,GY,1.3,"",(.93,.80,.58),TEAL,brd=0); K.three(c,3,d,T); K.lab(c,"TODAY'S OFFER",T,d1,RED); T>d1 and led(c,540,800,860,400,lambda k:scr(k,860,400,T),1,px=6); T>d2 and [pup(c,((i*330+(T-d2)*190)%1500)-200,1810,.95,T,[MAN,WOMAN,GIRL,KID][i],walk=1,expr="wow",tilt=-.25,ph=i) for i in range(4)]; T>d2 and word(c,"BEFORE THEY WALK IN",540,1080,110,WHITE,P(T,d2),back=NAVY)
def qrfake(c,x,y,w):
    n=21; u=w/n
    def fin(i,j): cut(c,box(x-w/2+i*u,y-w/2+j*u,7*u,7*u),INK,d=0,edge=False,rough=0); cut(c,box(x-w/2+(i+1)*u,y-w/2+(j+1)*u,5*u,5*u),WHITE,d=0,edge=False,rough=0); cut(c,box(x-w/2+(i+2)*u,y-w/2+(j+2)*u,3*u,3*u),INK,d=0,edge=False,rough=0)
    rgba(c,INK); [c.rectangle(x-w/2+i*u,y-w/2+j*u,u+.4,u+.4) for i in range(n) for j in range(n) if (i*7+j*13+i*j*3)%5<2 and not((i<8 and j<8) or (i>12 and j<8) or (i<8 and j>12))]; c.fill(); fin(0,0); fin(14,0); fin(0,14)
def scr(k,w,h,T): j=int(T*.9)%2; sun(k,w,h,T,[(.75,.06,.12),(.03,.36,.42)][j],[(.90,.14,.16),(.06,.47,.52)][j]); flat(k,["RICE Rs 199","TODAY ONLY"][j],w*.5,h*.5,h*.46,[(1,.9,.2),(1,1,1)][j],maxw=w*.88)
def S13(c,T):
    if K.tlm(c,T,13,1,scr): return
    rays(c,RED,lt(RED,.10),T); K.three(c,3,X(13),T,NAVY); word(c,"THAT'S WHERE",540,800,190,WHITE,P(T,X(13)+.1)); word(c,"WE COME IN",540,1030,210,MUST,P(T,X(13)+.35))
def THUMB(c):
    setT(1); rays(c,RED,lt(RED,.10),0); word(c,"THE FIRST THING",540,330,170,WHITE,1,back=NAVY); word(c,"EVER SCANNED",540,530,190,INK,1,back=MUST); gum(c,540,980,2.3,-.07); pup(c,210,1560,.62,1,CASH,expr="wow"); pup(c,870,1560,.62,1,G74[0],face=-1,expr="wow"); word(c,"WHY IT WAS CHEWING GUM",540,1625,90,WHITE,1,back=NAVY); tex(c)
def cues(E): E+=[(X(4,j),"ding",.35,900) for j in range(2,6)]+[(X(8,5)+.02,"ding",1.0,2000),(X(8,6),"clap",.5,None),(X(0),"ding",.5,1900),(X(6,1),"boing",.5,None)]+[(X(7)+i*.3,"tick",1.0,None) for i in range(9)]
K.wipe=1; K.key=2; K.bpm=104; K.tune=1; K.dark=[(6,1,8)]; K.hits=[(0,2),(2,0),(2,4),(5,2),(8,0),(8,5),(10,2)]; K.run(globals()); frame=K.frame

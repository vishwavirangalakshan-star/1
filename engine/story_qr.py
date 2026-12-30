"""The QR code (Denso, Japan 1994). Cut-paper world. Original drawings; TLM's own logo; the big code opens a WhatsApp chat with 070 3333 050."""
from reel7 import *
from story_bar import qrfake,bulb_
K=Kit(__file__,[3,5,4,5,2,6,2,6,5,3,5,3,8,5,2,3,3]); X=K.X; H_=K.head
SKJ=(.94,.79,.62); HARA=dict(skin=SKJ,top=(.42,.60,.76),bot=(.30,.32,.38),hair=(.13,.12,.14),gl=1,btn=CREAM); WK=dict(skin=SKJ,top=(.88,.60,.24),bot=(.36,.38,.44),hair=(.13,.12,.14),hat="cap",hc=(.30,.44,.60)); FR=dict(skin=SKJ,top=(.52,.66,.46),bot=(.32,.32,.36),hair=(.13,.12,.14))
def fac(c):
    sheet(c,(.80,.85,.86)); [cut(c,box(80+i*340,420,240,260),(.92,.97,.98),d=5) for i in range(3)]; cut(c,box(-60,1380,1200,800),(.58,.62,.64),d=12); cut(c,box(-60,330,1200,40),(.50,.56,.60),d=6)
FAC=cached(fac)
def crate(c,x,y,k,n=1,T=0,t="PARTS"):
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k,k); cut(c,box(-170,-240,340,240),KRAFT,d=11); cut(c,box(-170,-240,340,44),dk(KRAFT,.86),d=2); n==1 and flat(c,t,0,-90,80,(.36,.24,.16)); n>1 and [bars(c,-120+(i%5)*60,-160+(i//5)*90,54,66) for i in range(n)]; c.restore()
def gear(c,x,y,r,u,col=GREY): cut(c,[(x+(r if j%4<2 else r*.78)*math.cos(u+j*math.tau/40),y+(r if j%4<2 else r*.78)*math.sin(u+j*math.tau/40)) for j in range(40)],col,False,9); dot(c,x,y,r*.32,dk(col,.6))
def phone_(c,x,y,k,T,ok=0): c.save(); c.translate(x,y); c.scale(k,k); cut(c,rbox(-200,-380,400,760,50),INK,d=18); cut(c,box(-172,-320,344,640),WHITE,d=0); qrfake(c,0,-60,270); ly=-190+((T*260)%270); line(c,[(-140,ly),(140,ly)],8,RED,.9); flat(c,"PAY",0,200,110,TEAL); c.restore()
def S0(c,T):
    a,b=X(0,1),X(0,2)
    if T<a: rays(c,TEAL,lt(TEAL,.1),T); phone_(c,540,1130,1.4*P(T,X(0)),T); H_(c,"YOU SCAN THIS",T,X(0)+.2,290,180,NAVY); H_(c,"TO PAY",T,X(0)+1.1,480,170,MUST)
    elif T<b: rays(c,RED,lt(RED,.1),T); qrfake_(c,540,1120,620); H_(c,"NOT MADE",T,a,300,200,NAVY); H_(c,"FOR PAYING",T,a+.5,500,190,MUST); cross(c,540,1120,300,P(T,a+.9))
    else: rays(c,(.50,.58,.62),(.55,.63,.67),T); car(c,540,1020,1.7,RED,T*3); [gear(c,200+i*230,1330,100,T*(1 if i%2 else -1),[MUST,GREY,TEAL,GREY][i]) for i in range(4)]; H_(c,"MADE TO TRACK",T,b,300,170,NAVY); H_(c,"CAR PARTS!",T,b+.3,490,200,RED)
def qrfake_(c,x,y,w): cut(c,box(x-w/2-50,y-w/2-50,w+100,w+100),WHITE,d=16); qrfake(c,x,y,w)
def S1(c,T):
    a,b,d,e=[X(1,k) for k in(1,2,3,4)]
    if T<b: FAC(c); cut(c,box(250,700,580,700),(.92,.90,.84),d=14); cut(c,box(250,700,580,130),NAVY,d=4); flat(c,"COMPANY",540,765,100,WHITE); [cut(c,box(300+i*170,890+j*150,110,100),SKY,d=3) for i in range(3) for j in range(2)]; T>a and (cut(c,box(330,1200,420,300),CREAM,d=14),flat(c,"PATENT",540,1300,120,MAROON),cut(c,ell(660,1420,50,50,14),RED,True,4)); H_(c,"THE COMPANY",T,X(1),270,180,NAVY); H_(c,"KEPT THE RIGHTS",T,a,460,150,MUST)
    elif T<e: rays(c,GREEN,lt(GREEN,.12),T); cut(c,ell(540,1140,360,360,26),(.30,.60,.74),True,16); [cut(c,ell(540+x,1140+y,rx,ry,12),(.62,.74,.44),True,3) for x,y,rx,ry in((-150,-120,120,90),(110,-60,130,150),(-90,130,90,120),(200,190,70,50))]; [qrs(c,540+470*math.cos(u+T*.3)*.95,1140+430*math.sin(u+T*.3),130) for u in[i*math.tau/6 for i in range(6)]]; H_(c,"BUT TOLD THE WORLD",T,b,290,150,NAVY); H_(c,"USE IT FREE!",T,d,470,200,RED)
    else: rays(c,MUST,lt(MUST,.2),T); word(c,"WHY?",540,960,480,WHITE,P(T,e),back=RED)
def qrs(c,x,y,w): cut(c,box(x-w/2,y-w/2,w,w),WHITE,d=7); qrfake(c,x,y,w*.84)
def S2(c,T):
    a,b,d=X(2,1),X(2,2),X(2,3)
    if T<b: rays(c,CREAM,(.93,.87,.76),T); cut(c,ell(540,820,330,330,30),RED,True,14); word(c,"1990s",540,820,270,WHITE,P(T,X(2))); word(c,"JAPAN",540,1290,300,WHITE,P(T,a),back=NAVY)
    else: FAC(c); cut(c,box(-60,1360,1200,60),INK,d=8); [gear(c,((i*270+T*120)%1350)-130,1290,90,T,[GREY,MUST,TEAL,GREY,RED][i]) for i in range(5)]; [pup(c,220+i*320,1790,1.1,T,WK,expr="ok",rh=(90,-420+20*math.sin(T*5+i)),ph=i) for i in range(3)]; H_(c,"DENSO",T,b,270,230,RED); H_(c,"MADE CAR PARTS",T,d,480,150,NAVY)
def S3(c,T):
    a,b,d,e=[X(3,k) for k in(1,2,3,4)]; FAC(c)
    if T<d: k=int(min(10,1+max(0,T-X(3))*3.2)); crate(c,540,1560,2.4,max(2,k)); H_(c,"BOXES FULL OF",T,X(3),280,160,NAVY); H_(c,"BARCODES",T,X(3)+.5,460,200,RED) if T<b else word(c,"UP TO 10",540,560,260,INK,P(T,b),back=MUST)
    else: [crate(c,640+(i%2)*250,1700-(i//2)*210,.86,6) for i in range(6)]; pup(c,270,1780,1.45,T,WK,expr="sad" if T>e else "hm",rh=(170,-330+50*math.sin(T*9)),held=lambda c:(cut(c,rbox(-20,-50,80,100,16),INK,d=5),line(c,[(60,0),(240,0)],7,RED,.8 if int(T*8)%2 else .1))); H_(c,"SCAN ONE BY ONE",T,d,280,160,NAVY); H_(c,"SO SLOW...",T,e,460,190,RED)
def S4(c,T): a=X(4,1); rays(c,(.96,.86,.62),(.98,.91,.73),T); pup(c,540,1760,1.7,T,HARA,expr="glad",rh=(130,-430),talk=1); H_(c,"MASAHIRO HARA",T,X(4),290,170,NAVY); H_(c,"ENGINEER",T,X(4)+.7,470,140,MUST) if T<a else H_(c,"LET'S MAKE A NEW ONE",T,a,470,130,RED)
def goban(c,x,y,w,T,n=99,seed=0):
    cut(c,box(x-w/2,y-w/2,w,w),(.88,.68,.38),d=18); m=9; u=w/(m+1)
    for i in range(m): line(c,[(x-w/2+u*(i+1),y-w/2+u),(x-w/2+u*(i+1),y+w/2-u)],3,(.35,.24,.14)); line(c,[(x-w/2+u,y-w/2+u*(i+1)),(x+w/2-u,y-w/2+u*(i+1))],3,(.35,.24,.14))
    P_=[((i*5+j*3)%m,(i*7+2*j)%m) for i in range(6) for j in range(4)]
    for q,(i,j) in enumerate(P_[:n]): cut(c,ell(x-w/2+u*(i+1),y-w/2+u*(j+1),u*.44,u*.44,14),INK if q%2==0 else WHITE,True,5)
def S5(c,T):
    a,b,d,e,g=[X(5,k) for k in range(1,6)]
    if T<b: stage(c,(.92,.88,.78),(.62,.48,.36)); pup(c,240,1700,1.25,T,HARA,rh=(140,-330),expr="hm"); pup(c,840,1700,1.25,T,FR,face=-1,rh=(140,-330),expr="ok"); deskt(c,540,1430,560,300); goban(c,540,1330,300,T,int(4+(T-X(5))*3)); H_(c,"LUNCH BREAK",T,X(5),280,190,NAVY); H_(c,"A GAME OF GO",T,a,470,170,RED)
    elif T<g: rays(c,(.30,.42,.34),(.35,.48,.39),T); goban(c,540,1140,860,T,int(2+(T-b)*7)); H_(c,"BLACK",T,b,290,220,INK,WHITE) if T<d else (H_(c,"WHITE",T,d,290,220,WHITE) if T<e else H_(c,"ON A GRID",T,e,290,190,RED))
    else: rays(c,NAVY,lt(NAVY,.1),T); bulb_(c,540,800,1.4*P(T,g),T); pup(c,540,1800,1.2,T,HARA,expr="wow",rh=(130,-450)); H_(c,"THE IDEA!",T,g,300,210,RED)
def S6(c,T):
    a=X(6,1); rays(c,TEAL,lt(TEAL,.1),T); q=eio(seg(T,a-.6,a+.5)); 
    if q<.5: goban(c,540,1150,760*(1-.25*math.sin(q*math.pi)),T)
    else: qrfake_(c,540,1150,(600)*(1-.25*math.sin(q*math.pi)))
    H_(c,"BLACK + WHITE",T,X(6),290,180,NAVY); H_(c,"CAN HOLD DATA",T,a,480,180,RED)
def S7(c,T):
    a,b,d,e,g=[X(7,k) for k in range(1,6)]
    if T<d: rays(c,(.50,.58,.62),(.55,.63,.67),T); n=9; x0=540-330; [(rgba(c,INK),c.rectangle(210+i*660/21,800+j*660/21,660/21+.4,660/21+.4),c.fill()) if (i*7+j*13+i*j*3)%5<2 else 0 for i in range(21) for j in range(21)] if 0 else (cut(c,box(180,790,720,720),WHITE,d=16),[(rgba(c,INK),c.rectangle(210+i*31.4,820+j*31.4,31.8,31.8),c.fill()) for i in range(21) for j in range(21) if (i*7+j*13+i*j*3)%5<2]); u=T*2; T>a and eye(c,540+240*math.cos(u),1150+240*math.sin(u),.5,math.cos(u),math.sin(u),T); H_(c,"A PROBLEM",T,X(7),280,190,RED) if T<a else (H_(c,"HOW DOES IT",T,a,270,170,NAVY),H_(c,"FIND THE CODE?",T,b,450,170,MUST))
    elif T<g: rays(c,MUST,lt(MUST,.2),T); qrfake_(c,540,1140,620); [ (lambda k,x,y:k>.01 and (c.save(),c.translate(x,y),c.scale(k,k),[strip(c,p,q,18,RED,6) for p,q in(((-125,-125),(125,-125)),((125,-125),(125,125)),((125,125),(-125,125)),((-125,125),(-125,-125)))],c.restore()))(P(T,e+i*.28),540+gx*207,1140+gy*207) for i,(gx,gy) in enumerate(((-1,-1),(1,-1),(-1,1)))]; H_(c,"3 CORNERS",T,d,280,200,NAVY); H_(c,"3 BIG SQUARES",T,e,470,180,RED)
    else: rays(c,GREEN,lt(GREEN,.12),T); c.save(); c.translate(540,1140); c.rotate(eio(((T-g)*.7)%1)*math.pi/2+int((T-g)*.7)*math.pi/2+.0); qrfake_(c,0,0,520); c.restore(); H_(c,"NOW SCAN IT",T,g,280,180,NAVY); H_(c,"FROM ANY SIDE",T,g+.4,460,180,RED); tick(c,880,1560,130,P(T,g+.6),MUST)
def S8(c,T):
    a,b,d,e=[X(8,k) for k in(1,2,3,4)]; rays(c,RED,lt(RED,.1),T)
    if T<b: word(c,"1994",540,560,420,WHITE,P(T,X(8))); k=P(T,a); k>.01 and qrfake_(c,540,1220,560*k)
    else: word(c,"QR =",540,410,290,MUST,P(T,b)); word(c,"QUICK",540,780,300,WHITE,P(T,d),back=NAVY); word(c,"RESPONSE",540,1090,300,INK,P(T,d+.3),back=MUST); word(c,"A FAST ANSWER",540,1420,170,WHITE,P(T,e))
def S9(c,T):
    a,b=X(9,1),X(9,2); FAC(c); qrfake_(c,540,1140,620); 
    for i in range(3): k=P(T,X(9)+.2+i*.2); k>.01 and cut(c,[(860-i*150+(110+30*((j*7+i)%3))*k*math.cos(j*math.tau/11),(1380-i*40)+(100+26*((j*5)%3))*k*math.sin(j*math.tau/11)) for j in range(11)],(.38,.27,.18),True,6)
    if T<a: H_(c,"EVEN DIRTY",T,X(9),280,200,NAVY)
    else: word(c,"30%",300,430,330,RED,P(T,a),back=CREAM,maxw=460); word(c,"DAMAGED",770,430,190,WHITE,P(T,a+.3),back=NAVY,maxw=440)
    T>b and (word(c,"STILL WORKS!",540,1640,190,WHITE,P(T,b),back=GREEN),tick(c,540,1140,260,P(T,b+.2)))
def S10(c,T):
    a,b,d,e=[X(10,k) for k in(1,2,3,4)]
    if T<b: rays(c,GREEN,lt(GREEN,.12),T); [pup(c,130+i*205,1770+(i%2)*50,1.0,T,[MAN,WOMAN,HARA,GIRL,OLDM][i],expr="glad",rh=(100,-470),held=lambda c:qrs(c,0,-70,130),ph=i,hop=20*abs(math.sin(T*4+i))) for i in range(5)]; H_(c,"FREE TO USE",T,X(10),290,200,RED); H_(c,"SO EVERYONE DID",T,a,480,160,NAVY); return
    rays(c,(.96,.86,.62),(.98,.91,.73),T); xs=[("FACTORY",NAVY,b),("PHONE",TEAL,b+.6),("YOUR SHOP",RED,e if e<K.CUTS[11]-.3 else d+.3)]
    for i,(t,cl,t0) in enumerate(xs):
        y=560+i*380; k=P(T,t0); T>t0 and (word(c,t,640,y,170,WHITE,k,back=cl,maxw=560),(crate(c,200,y+100,.9*k,1) if i==0 else (cut(c,rbox(200-70*k,y-120*k,140*k,240*k,20*k+1),INK,d=8),cut(c,box(200-56*k,y-98*k,112*k,190*k),WHITE,d=0),qrfake(c,200,y,96*k)) if i==1 else shop(c,200,y+130,.46*k,"SHOP")),i and [strip(c,(540,y-290),(540,y-190),16,INK,5),cut(c,[(500,y-200),(580,y-200),(540,y-140)],INK,d=4)])
def S11(c,T):
    a,b=X(11,1),X(11,2); rays(c,NAVY,lt(NAVY,.08),T); T<a and (word(c,"THE",540,700,300,WHITE,P(T,X(11))),word(c,"LESSON",540,1040,400,MUST,P(T,X(11)+.15)))
    if T>=a: [pup(c,130+i*205,1780,1.0,T,[MAN,WOMAN,OLDM,GIRL,KID][i],expr="glad" if T>b else "ok",rh=(90,-400),held=phn,ph=i) for i in range(5)]; word(c,"MAKE IT EASY",540,560,230,INK,P(T,a),back=MUST); word(c,"PEOPLE USE IT",540,850,210,WHITE,P(T,b),back=RED)
def S12(c,T):
    a,b,b1,b2,d,d1,d2=[X(12,k) for k in range(1,8)]
    if T<b: rays(c,(.28,.62,.44),(.32,.67,.48),T); K.three(c,1,X(12),T); K.lab(c,"QR TO WHATSAPP",T,a); qr(c,600,900,560*max(.02,P(T,a+.1)),d=18); pup(c,200,1800,1.1,T,OWNER,expr="glad",rh=(140,-440)); T>a+.6 and word(c,"CHAT WITH US",640,1330,130,WHITE,P(T,a+.6),back=(.07,.45,.36),maxw=600)
    elif T<d: DAY(c); shop(c,600,GY,1.35,"SHOP",(.93,.80,.58),TEAL); K.three(c,2,b,T); K.lab(c,"BIG",T,b1,RED,200) if T<b2 else K.lab(c,"AT EYE LEVEL",T,b2); qr(c,500,1230,330*max(.02,P(T,b1)),d=12); pup(c,170,1760,1.12,T,MAN,expr="glad",look=.6,rh=(130,-440)); T>b2 and [strip(c,(250+i*36,1232),(270+i*36,1232),12,RED,3) for i in range(3)]
    else: rays(c,(.96,.88,.66),(.98,.92,.76),T); K.three(c,3,d,T); K.lab(c,"SAY WHAT HAPPENS",T,d1,NAVY,140); qr(c,540,860,560,d=18); pup(c,170,1900,.85,T,OWNER,expr="glad",rh=(130,-430)); pup(c,910,1900,.85,T,GIRL,face=-1,expr="glad",rh=(130,-430),held=phn); T>d2 and [word(c,["SCAN TO ORDER","SCAN FOR THE MENU","SCAN TO CHAT"][int((T-d2)/.7)%3],540,1260,150,WHITE,P(T,d2),back=RED)]
def scr(k,w,h,T): sun(k,w,h,T,(.03,.30,.24),(.05,.38,.30),.26); k.save(); qr(k,w*.24,h*.5,h*.86,fg=(0,0,0),bg=(1,1,1),d=0); k.restore(); flat(k,"SCAN",w*.72,h*.30,h*.34,(1,1,1),maxw=w*.46); flat(k,"TO ORDER",w*.72,h*.68,h*.30,(1,.9,.2),maxw=w*.46)
def S13(c,T):
    if K.tlm(c,T,13,2,scr): return
    DAY(c); shop(c,540,GY,1.3,"",(.93,.80,.58),TEAL,brd=0); led(c,540,800,860,440,lambda k:scr(k,860,440,T),1,px=4); v=(T-X(13))*170; [pup(c,((i*300+v)%1500)-150,1800+(i%2)*50,.9,T,[MAN,WOMAN,OLDM,GIRL,KID][i],walk=1,expr="wow",tilt=-.22,held=phn,rh=(100,-430),ph=i) for i in range(5)]; H_(c,"SHOW THAT QR",T,X(13),250,160,NAVY); H_(c,"TO THE WHOLE ROAD",T,X(13,1),420,140,RED)
def S16(c,T):
    rays(c,CREAM,(.93,.87,.76),T,y=800); cut(c,rbox(90,330,900,640,50),WHITE,d=22); k=P(T,K.L[16]+.05,.4); k>.02 and logo(c,540,600 if 0 else 640,640*k); t=K.L[17]+.1
    if T>t: word(c,"070 3333 050",540,1110,140,WHITE,P(T,t),back=MAROON); word(c,"070 3333 548",540,1270,110,WHITE,P(T,t+.2),back=TEAL); T>t+.35 and qr(c,540,1550,340*max(.02,P(T,t+.35)),d=14)
def THUMB(c):
    setT(1); rays(c,TEAL,lt(TEAL,.1),0); word(c,"IT WAS NEVER",540,330,190,WHITE,1,back=NAVY); word(c,"MADE FOR PAYING",540,530,190,WHITE,1,back=RED); qrfake_(c,540,1010,600); [gear(c,x,y,110,.3,cl) for x,y,cl in((150,1420,MUST),(930,1420,GREY),(320,1500,GREY),(760,1500,MUST))]; word(c,"THE SECRET OF THE QR CODE",540,1625,90,WHITE,1,back=NAVY); tex(c)
def cues(E): E+=[(X(5,5),"ding",.5,1568),(X(3,3)+.3,"ding",.3,1900),(X(3,3)+.9,"ding",.3,1900),(X(9,2),"ding",.5,1760),(X(7,5)+.6,"ding",.5,1760),(X(5,2),"thump",.6,None),(X(5,3),"thump",.6,None),(X(12,1)+.2,"note",.5,None),(X(6,1),"w3",.6,None)]
K.wipe=2; K.key=-2; K.bpm=108; K.tune=2; K.dark=[(3,3,4)]; K.hits=[(0,2),(1,4),(2,1),(7,4),(8,0),(8,3),(11,1)]; K.run(globals()); frame=K.frame

"""Nobody wanted the shopping trolley (1937). Cut-paper world. Facts and sources in the script doc. Original drawings; TLM's own logo."""
import json,os
from story_pole import *
_f=os.path.join(os.path.dirname(os.path.abspath(__file__)),"story_cart_beats.json"); NP=[3,4,3,3,6,5,4,3,5,4,7,4,2,9,6,2,3,3]; NS=len(NP)
if os.path.exists(_f): _d=json.load(open(_f)); L,PH=_d["L"],_d["P"]
else:
    L=[0.0]; PH=[]
    for n in NP: PH.append([L[-1]+j*1.4 for j in range(n)]); L.append(L[-1]+n*1.4+.3)
def s(i): return L[i]
def X(i,k=0,o=0.0): return PH[i][k]-.05+o
GD=dict(skin=SK3,top=NAVY,bot=(.20,.23,.32),tie=MUST,hair=(.33,.22,.15))
M30=dict(skin=SK3,top=(.52,.38,.28),bot=(.34,.28,.24),btn=CREAM,hair=(.30,.20,.14),hat="cap",hc=(.42,.36,.30))
W30=dict(skin=SK3,top=(.80,.42,.40),bot=(.62,.26,.30),skirt=1,hs="bun",hair=(.55,.32,.18),short=1)
O30=dict(skin=SK3,top=(.62,.68,.62),bot=(.36,.36,.40),hs="bald",hair=GREY,mus=1,w=1.12)
G30=dict(skin=SK3,top=(.36,.58,.62),bot=(.24,.42,.48),skirt=1,hs="long",hair=(.25,.16,.12),short=1)
FOLK=[M30,W30,O30,G30]; NOWF=[MAN,WOMAN,OLDM,GIRL]; IT=[RED,MUST,TEAL,GREEN,PINK,CREAM]
def goods(c,x,y,w,n,k=1):
    for i in range(n):
        q=x-w/2+w*((i%5)+.5)/5; r=i//5; h=(46+N(i*3)*18)*k
        cut(c,[(q-15*k,y-r*34*k),(q+15*k,y-r*34*k),(q+15*k,y-r*34*k-h),(q-15*k,y-r*34*k-h)] if i%3 else ell(q,y-r*34*k-20*k,19*k,19*k,10),IT[(i*7+1)%6],bool(i%3==0),3)
def bask(c,x,y,w,h,n=0,col=(.45,.46,.50),bk=1):
    n and goods(c,x,y-6,w*.86,n,w/150); cut(c,[(x-w/2,y-h),(x+w/2,y-h),(x+w*.42,y),(x-w*.42,y)],lt(col,.55),False,5,.38) if bk else None
    for i in range(7): line(c,[(x-w/2+w*i/6,y-h),(x-w*.42+w*.84*i/6,y)],4,col)
    for i in range(4): q=i/3; line(c,[(x-w/2+w*.08*q,y-h+h*q),(x+w/2-w*.08*q,y-h+h*q)],5 if i else 9,col)
def cart(c,x,y,k,n=0,T=0,roll=0,old=1,n2=0,f=1):
    """x = middle, y = floor. handle on the left when f=1"""
    if k<=.01: return
    st=(.40,.42,.47); c.save(); c.translate(x,y); c.scale(k*f,k); c.save(); c.scale(1,.12); dot(c,0,30,170,(.1,.05,.1),.22); c.restore()
    if old: strip(c,(-120,-30),(-150,-330),15,st,4); strip(c,(120,-30),(96,-300),15,st,4); strip(c,(-126,-40),(126,-40),15,st,4); bask(c,0,-60,220,96,n2); bask(c,-14,-205,226,100,n); strip(c,(-196,-338),(-140,-326),20,RED,4)
    else: strip(c,(-120,-34),(-150,-330),14,st,4); strip(c,(-126,-44),(130,-44),14,st,4); strip(c,(120,-44),(70,-120),14,st,4); cut(c,[(-150,-320),(190,-270),(160,-130),(-128,-120)],lt(st,.6),False,6,.40); n and goods(c,10,-140,240,n,1.3); [line(c,[(-150+i*42.5,-320+i*6.2),(-128+i*36,-120-i*1.2)],4,st) for i in range(9)]; [line(c,[(-150+i*7,-320+i*66),(190-i*10,-270+i*46)],5,st) for i in range(4)]; strip(c,(-200,-334),(-144,-322),20,RED,4)
    for q in(-116,116): dot(c,q,-14,19,INK); dot(c,q,-14,9,GREY); u=roll*.05; line(c,[(q-9*math.cos(u),-14-9*math.sin(u)),(q+9*math.cos(u),-14+9*math.sin(u))],3,INK)
    c.restore()
def push(c,x,y,k,T,o,n=8,f=1,old=1,walk=1,ph=0,expr="glad",n2=5):
    pup(c,x,y,k,T,o,face=f,lh=(120,-318),rh=(140,-322),walk=walk,expr=expr,ph=ph); cart(c,x+f*330*k,y+8,k,n,T,x,old,n2,f)
def hbask(n): return lambda c:(line(c,[(-60,70),(-40,0),(40,0),(60,70)],7,KRAFT),bask(c,0,150,150,84,n,KRAFT))
def store(c):
    sheet(c,(.90,.84,.70)); cut(c,box(-60,330,1200,60),(.55,.30,.24),d=8)
    for r in range(4):
        y=600+r*185; cut(c,box(-60,y,1200,26),(.60,.42,.28),d=7)
        for i in range(15): x=-10+i*78; cc=IT[(i*5+r*3)%6]; w=26+N(i+r*31)*8; h=84+N(i*3+r*17)*34; (cut(c,box(x-w,y-h,2*w,h),cc,d=4),cut(c,box(x-w,y-h*.66,2*w,h*.30),CREAM,d=0)) if (i+r)%3 else cut(c,ell(x,y-34,32,34,12),cc,True,4)
    cut(c,box(-60,1290,1200,800),(.80,.72,.60),d=12)
    for r in range(5):
        for i in range(8): (i+r)%2 and cut(c,box(-40+i*150,1300+r*140,150,140),(.72,.62,.50),d=0,rough=.4)
def road(c): DAY(c)
STORE=cached(store)
def head(c,s_,T,t,y=290,z=150,back=NAVY,col=WHITE,rot=0): T>=t-.001 and word(c,s_,540,y,z,col,P(T,t),back=back,rot=rot)
def coin(c,x,y,k=1): cut(c,ell(x,y,30*k,30*k,14),MUST,True,5); flat(c,"$",x,y,34*k,MAROON)
def S0(c,T):
    a,b=X(0,1),X(0,2)
    if T<a: rays(c,TEAL,lt(TEAL,.10),T); q=eback(seg(T,0,.5)); cart(c,540-700*(1-q),1430,2.3,12,T,T*200,0); head(c,"YOU PUSH THIS",T,.15,330,190,RED); return
    STORE(c); cart(c,540,1560,1.45,0,T,0); head(c,"DAY ONE",T,a,260,170,NAVY); v=T-b
    if v>0: [push(c,0,0,.01,T,M30)]; [pup(c,(260 if i<2 else 820)+(-1 if i<2 else 1)*(v*170+(i%2)*-90),1700+(i%2)*120,.86,T,FOLK[i],face=-1 if i<2 else 1,walk=1,expr="mad",ph=i) for i in range(4)]; head(c,"NOBODY WANTED IT",T,b,450,150,RED,rot=-.02)
    else: [pup(c,[130,300,800,960][i],1700+(i%2)*120,.86,T,FOLK[i],face=1 if i<2 else -1,expr="hm",ph=i,look=.6) for i in range(4)]
def S1(c,T):
    a,b,d=X(1,1),X(1,2),X(1,3)
    if T<a: rays(c,(.96,.86,.62),(.98,.91,.73),T); pup(c,540,1700,1.7,T,GD,rh=(130,-430),expr="glad",talk=1); head(c,"ONE SMALL TRICK",T,X(1),330,170,RED); return
    if T<b: STORE(c); v=(T-a)*150; [push(c,(i*420+v)%1800-420,1560+(i%2)*190,.80,T,FOLK[i],9,ph=i) for i in range(4)]; head(c,"NOW EVERYONE",T,a,225,140,NAVY); head(c,"WANTED ONE",T,a+.25,425,150,RED); return
    DAY(c); shop(c,540,GY,1.25,"YOUR SHOP",(.93,.80,.58),TEAL); pup(c,190,1770,.95,T,OWNER,expr="wow" if T>d else "ok",rh=(110,-430)); head(c,"THE TRICK",T,b,250,170,RED); head(c,"WORKS HERE TOO",T,d,440,150,MUST,INK)
OK_=[(-420,-150),(420,-150),(424,60),(380,150),(300,120),(200,150),(90,110),(-30,110),(-130,70),(-130,-70),(-420,-70)]
def S2(c,T):
    a,b=X(2,1),X(2,2)
    if T<b: sheet(c,(.62,.78,.80)); [line(c,[(-20,q*130),(1100,q*130+60)],3,WHITE,.4) for q in range(16)]; head(c,"1937",T,X(2),420,330,RED); k=P(T,a); k>.01 and (c.save(),c.translate(540,1080),c.scale(k,k),cut(c,OK_,MUST,False,18),dot(c,110,0,20,RED),flat(c,"OKLAHOMA",130,-70,96,INK),c.restore(),lab_(c,"UNITED STATES",540,1390,70)); return
    DAY(c); shop(c,600,GY,1.35,"GROCERY",(.86,.72,.52),MAROON); pup(c,250,1760,1.25,T,GD,rh=(130,-420),expr="glad",talk=1); head(c,"SYLVAN GOLDMAN",T,b,270,150,NAVY); head(c,"SHOP OWNER",T,b+.3,440,110,MUST,INK)
def lab_(c,t,x,y,z,col=INK): flat(c,t,x,y,z,col)
def S3(c,T):
    a,b=X(3,1),X(3,2); STORE(c); n=int(min(10,1+max(0,T-X(3)-.5)*3.2)) if T<a+1 else 10; hv=eout(seg(T,a-.2,a+.4)); pup(c,440,1700+6*hv*math.sin(T*24),1.55,T,W30,rh=(120,-300+110*hv),lh=(-90,-300),expr="glad" if T<a else "sad",tilt=.16*hv,held=hbask(n)); pup(c,930,1640,.9,T,GD,face=-1,expr="hm" if T<b else "wow",rh=(60,-440))
    if T<a: head(c,"HE NOTICED",T,X(3),280,170,NAVY)
    elif T<b: head(c,"BASKET GETS HEAVY",T,a,280,150,RED)
    else: head(c,"SHOPPING STOPS",T,b,280,170,RED); cut(c,[(860+110*math.cos(math.pi/8+i*math.pi/4),720+110*math.sin(math.pi/8+i*math.pi/4)) for i in range(8)],RED,False,12); flat(c,"STOP",860,720,84,WHITE)
def chair(c,x,y,k):
    if k<=.01: return
    w=(.62,.42,.27); c.save(); c.translate(x,y); c.scale(k,k); strip(c,(-110,0),(110,-330),20,w,6); strip(c,(110,0),(-110,-330),20,dk(w,.85),6); strip(c,(110,-330),(130,-560),20,w,6); cut(c,box(-150,-250,290,34),lt(w,.2),d=6); cut(c,box(98,-560,40,130),lt(w,.2),d=5); pin(c,0,-165,9); c.restore()
def wheel(c,x,y,r,q): dot(c,x+4,y+7,r,(.1,.05,.1),.2); dot(c,x,y,r,INK); dot(c,x,y,r*.55,GREY); [line(c,[(x-r*.5*math.cos(q+i),y-r*.5*math.sin(q+i)),(x+r*.5*math.cos(q+i),y+r*.5*math.sin(q+i))],4,INK) for i in(0,1.57)]
def S4(c,T):
    a,b,d,e=X(4,1),X(4,2),X(4,3),X(4,4)
    if T<d:
        sheet(c,(.12,.30,.44)); [(c.rectangle(i*60,-20,1.6,2000),c.rectangle(-20,i*60,1120,1.6)) for i in range(33)]; rgba(c,(1,1,1),.13); c.fill()
        if T<b: chair(c,540,1500,1.55*P(T,X(4)+.05)); t=a+.35; [wheel(c,x,1520,58*P(T,t+j*.18),T*3) for j,x in enumerate((370,710)) if T>t+j*.18]; head(c,"A FOLDING CHAIR",T,X(4)+.1,300,150,CREAM,INK); head(c,"+ WHEELS",T,t,480,170,RED)
        else: y=1430; cart(c,540,y,2.0,0,T,0); head(c,"+ TWO BASKETS",T,b,300,160,CREAM,INK); [ (c.save(),c.translate(540,y-(700+i*230)*(1-eout(seg(T,b+i*.22,b+i*.22+.35)))),c.scale(2,2),bask(c,-14 if i else 0,-205 if i else -60,226 if i else 220,100 if i else 96,0,RED),c.restore()) for i in range(2) if T<b+.8]
        return
    STORE(c); push(c,300,1680,1.15,T,W30,10,walk=0) if T>=d else None; pup(c,890,1560,.95,T,GD,face=-1,expr="glad",rh=(90,-470),lh=(-100,-470)); head(c,"HANDS FREE",T,d,280,190,TEAL); head(c,"GREAT IDEA... RIGHT?",T,e,480,120,MUST,INK)
def row(c,T,n=5): [cart(c,180+i*180,1500,.95,0,T,0) for i in range(n)]
def S5(c,T):
    a,b,d,e=[X(5,k) for k in(1,2,3,4)]; STORE(c); [cart(c,150+i*195,1480,.92*(P(T,a+i*.10) if T>a-.01 else 0),0,T,0) for i in range(5)]
    w=eio(seg(T,b-.1,b+.8)); v=max(0,T-e); [pup(c,-420+i*250+w*500+(v*330 if v else 0),1770+(i%2)*70,.95,T,FOLK[i],walk=1 if 0<w<1 or v>0 else 0,expr="mad" if v>0 else ("hm" if T>d else "ok"),look=1 if T>d and v<=0 else 0,ph=i) for i in range(4)]
    tt=[("DAY ONE",X(5),NAVY),("TROLLEYS READY",a,TEAL),("THEY CAME",b,NAVY),("THEY LOOKED",d,MUST),("THEY LEFT",e,RED)]; q=max(j for j in range(5) if T>=tt[j][1]-.001 or j==0); head(c,tt[q][0],T,tt[q][1],290,200,tt[q][2],INK if q==3 else WHITE)
def S6(c,T):
    a,b,d=X(6,1),X(6,2),X(6,3); STORE(c); cart(c,540,1500,1.0,0,T,0); pup(c,240,1760,1.25,T,M30,expr="mad",lh=(-120,-460),rh=(120,-470),talk=1 if a<T<b else 0); pup(c,850,1760,1.25,T,W30,face=-1,expr="ok" if T<b else "mad",rh=(60,-250),lh=(-60,-250),talk=1 if T>d else 0)
    if T<b: bub(c,470,560,860,330,P(T,a-.1)) and T>a+.04 and (flat(c,"I CAN CARRY",470,500,140,INK,maxw=780),flat(c,"MY OWN BASKET!",470,630,140,RED,maxw=780)); head(c,"MEN SAID",T,X(6),240,130,NAVY)
    else: bub(c,610,560,860,330,P(T,d-.1),WHITE,1) and T>d+.04 and (flat(c,"I PUSHED ENOUGH",610,500,140,INK,maxw=780),flat(c,"BABY CARTS!",610,630,140,RED,maxw=780)); head(c,"WOMEN SAID",T,b,240,130,MAROON)
def S7(c,T):
    a,b=X(7,1),X(7,2)
    if T<a: rays(c,TEAL,lt(TEAL,.08),T); cart(c,500,1450,1.9,10,T,0); tick(c,820,820,150,P(T,X(7)+.2)); head(c,"GOOD PRODUCT",T,X(7),330,180,CREAM,INK); return
    rays(c,MUST,lt(MUST,.22),T); cart(c,540,1330,1.25,0,T,0); [pup(c,130+i*273,1780,.98,T,FOLK[i],face=1 if i<2 else -1,expr="hm" if T<b else "sad",look=(1 if int(T*1.4+i)%2 else -.6),ph=i,rh=(60,-430) if T>b and i%2 else (96,-250)) for i in range(4)]; head(c,"WHO GOES FIRST?",T,a,330,170,NAVY); head(c,"EVERYONE IS SHY",T,b,520,150,RED)
def S8(c,T):
    a,b,d,e=[X(8,k) for k in(1,2,3,4)]; STORE(c)
    if T<a: pup(c,540,1750,1.6,T,GD,expr="ok",rh=(130,-430),talk=1); head(c,"HE DIDN'T GIVE UP",T,X(8),300,160,NAVY); return
    if T<d: 
        pup(c,220,1700,1.15,T,GD,expr="glad",rh=(150,-330),talk=1); [pup(c,520+i*210,1760-(i%2)*70,.98,T,[G30,M30,O30][i],face=-1,expr="glad",ph=i) for i in range(3)]; [coin(c,380+((T*1.3+i*.33)%1)*320,1200-190*math.sin(((T*1.3+i*.33)%1)*math.pi)) for i in range(3)]; head(c,"HE HIRED PEOPLE",T,a,290,170,RED); head(c,"THEIR ONLY JOB:",T,b,470,120,CREAM,INK); return
    v=(T-d)*170; [push(c,(60+i*560+v)%1900-420,1580+(i%2)*200,.95,T,[G30,M30,O30][i],10,ph=i) for i in range(3)]; head(c,"PUSH A TROLLEY",T,d,290,170,NAVY); head(c,"AND JUST WALK",T,e,470,150,MUST,INK)
def S9(c,T):
    a,b,d=X(9,1),X(9,2),X(9,3); STORE(c)
    if T<b: v=T*120; [push(c,(i*520+v)%1700-400,1500+(i%2)*110,.72,T,FOLK[(i+1)%4],9,ph=i) for i in range(3)]; pup(c,540,1900,1.05,T,M30,expr="hm" if T<a else "wow",look=math.sin(T*2)); eye(c,540,560,.80*P(T,X(9)+.1),math.sin(T*1.6),.6,T); T<a and head(c,"WHAT DO YOU SEE?",T,X(9),260,150,NAVY); head(c,"OTHERS USING IT",T,a,260,160,RED); return
    v=(T-b)*190; n=6; [push(c,(i*330+v)%2000-420,1430+(i%3)*165,.74,T,FOLK[i%4],10,ph=i) for i in sorted(range(n),key=lambda i:i%3)]; head(c,"A FEW WEEKS LATER",T,b,260,140,NAVY); head(c,"EVERYONE WANTS ONE",T,d,430,150,RED)
def ny(c):
    sheet(c,(.93,.80,.60)); [bld(c,x,GY,w,h,cl,(.98,.90,.66),None,nx) for x,w,h,cl,nx in((-60,260,1000,(.55,.34,.30),2),(180,230,1240,(.44,.48,.56),2),(690,240,1180,(.60,.42,.34),2),(910,260,960,(.42,.46,.50),2),(390,320,820,(.70,.56,.44),3))]; cut(c,box(-60,GY,1200,600),STONE,d=12); [line(c,[(i*180-60,GY),(i*220-160,2000)],4,(.55,.52,.50)) for i in range(8)]
NY=cached(ny)
LOOKUP=dict(tilt=-.42)
def S10(c,T):
    a,b,d,e,g=X(10,1),X(10,3),X(10,4),X(10,5),X(10,6)
    if T<a: rays(c,RED,lt(RED,.10),T); word(c,"WHY",540,740,460,WHITE,P(T,X(10))); word(c,"DOES IT WORK?",540,1080,190,MUST,P(T,X(10)+.2)); return
    NY(c); up=T>g; pup(c,540,1640,1.0,T,GD if 0 else dict(DOC1,top=(.40,.46,.40)),expr="wow" if T>b else "ok",tilt=-.42*eout(seg(T,b-.1,b+.2)))
    v=T*95; [pup(c,(i*300+v)%1500-150,1800+(i%2)*60,.92,T,NOWF[i%4] if 0 else FOLK[i%4],walk=.4 if up and i%5 in(0,2) else 1,expr="wow" if up and i%5 in(0,2) else "ok",tilt=-.40*eout(seg(T,g,g+.3)) if i%5 in(0,2) else 0,ph=i) for i in range(5)]
    if T<b: head(c,"1960s",T,a,260,200,NAVY); head(c,"NEW YORK TEST",T,X(10,2),470,150,RED)
    elif T<e: line(c,[(560,1090),(700,560)],8,RED,.0); head(c,"ONE MAN LOOKS UP",T,b,260,150,NAVY); T>d and head(c,"NOTHING IS THERE",T,d,440,130,MUST,INK)
    else: word(c,f"{int(42*eout(seg(T,e+.1,e+1.0))+.9)}%",540,430,370,RED,P(T,e),back=CREAM); head(c,"ALSO LOOKED UP",T,g,740,140,NAVY)
def S11(c,T):
    a,b,d=X(11,1),X(11,2),X(11,3)
    if T<b:
        NY(c); [pup(c,130+(i%5)*205+(i//5)*40,1560+(i//5)*130,.62,T,dict([DOC1,M30,W30,O30,G30][i%5]),expr="wow",tilt=-.42,ph=i) for i in range(15) if T>X(11)+i*.04]; head(c,"15 PEOPLE LOOK UP",T,X(11),260,150,NAVY); T>a and word(c,f"{int(86*eout(seg(T,a,a+.8))+.9)}%",540,640,390,RED,P(T,a),back=CREAM); return
    rays(c,NAVY,lt(NAVY,.09),T); [eye(c,540,700+i*420,.85*P(T,b+i*.12),.9 if T>d else math.sin(T*2),0,T) for i in range(2)]; head(c,"PEOPLE LOOK",T,b,300,170,RED); head(c,"WHERE PEOPLE LOOK",T,d,1500,150,MUST,INK)
def S12(c,T):
    a=X(12,1)
    if T<a: rays(c,(.72,.74,.74),(.78,.80,.79),T); [pup(c,270+i*270,1640,1.25,T,dict(MAN,skin=(.72,.72,.72),top=(.62,.62,.64),bot=(.5,.5,.52),hair=(.42,.42,.44)),expr="glad",ph=i) for i in range(3)]; cross(c,540,1250,330,P(T,X(12)+.25)); head(c,"NO FAKE CUSTOMERS",T,X(12),330,160,RED); return
    DAY(c); shop(c,540,1420,1.1,"YOUR SHOP",(.93,.80,.58),TEAL); [pup(c,140+i*265,1790,1.0,T,NOWF[i],face=1 if i<2 else -1,expr="glad",rh=(110,-440),hop=abs(math.sin(T*4+i))*18,ph=i) for i in range(4)]; head(c,"YOU HAVE REAL ONES",T,a,290,160,TEAL)
def num2(c,n,T,t): k=P(T,t); k>.01 and (cut(c,ell(150,270,110*k,110*k,20),RED,True,12),flat(c,str(n),150,270,160*k,WHITE))
def frm(c,x,y,k,o,T,rot=0):
    if k<=.01: return
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); cut(c,box(-250,-300,500,640),WHITE,d=16); cut(c,box(-215,-265,430,470),SKY,d=0); c.save(); c.rectangle(-215,-265,430,470); c.clip(); pup(c,-20,440,.95,T,o,expr="glad",rh=(110,-430),held=lambda c:bask(c,0,-6,100,60,4,KRAFT)); c.restore(); flat(c,"HAPPY CUSTOMER",0,270,62,INK,maxw=430); c.restore()
def phn(c): cut(c,rbox(-34,-96,68,124,10),INK,d=5); dot(c,-14,-78,7,GREY)
def S13(c,T):
    b1,b2,b3,b4,b5,b6,b7,b8=[X(13,k) for k in range(1,9)]
    if T<b3:
        rays(c,(.96,.88,.66),(.98,.92,.76),T); num2(c,1,T,X(13)); 
        if T<b2: pup(c,300,1740,1.35,T,OWNER,expr="glad",rh=(120,-380),talk=1); pup(c,800,1740,1.35,T,WOMAN,face=-1,expr="glad",held=hbask(6),rh=(100,-300)); T>b1 and word(c,"ASK FIRST",640,270,170,WHITE,P(T,b1),back=NAVY,maxw=700)
        else: pup(c,220,1780,1.15,T,OWNER,rh=(140,-420),held=phn,expr="glad"); frm(c,660,1080,1.15*P(T,b2+.1),WOMAN,T,.04); word(c,"TAKE A PHOTO",640,270,160,WHITE,P(T,b2),back=RED,maxw=700); f=seg(T,b2,b2+.25); f<1 and (rgba(c,(1,1,1),(1-f)*.85),c.paint())
        return
    if T<b6:
        rays(c,(.36,.60,.62),(.42,.66,.66),T); num2(c,2,T,b3); k1=P(T,b4); k1>.01 and (c.save(),c.translate(290,900),c.scale(k1,k1),cut(c,box(-215,-290,430,580),CREAM,d=14),cut(c,rbox(-80,-110,160,230,30),RED,d=8),cut(c,box(-80,-30,160,70),CREAM,d=0),flat(c,"PRODUCT",0,215,80,INK),c.restore()); cross(c,290,880,170,P(T,b4+.7)); T<b5 and word(c,"NOT JUST THIS",640,270,150,WHITE,P(T,b4),back=NAVY,maxw=700); frm(c,770,980,1.0*P(T,b5),GIRL,T,.03); tick(c,930,1350,90,P(T,b5+.4)); word(c,"SHOW A USER",640,270,160,WHITE,P(T,b5),back=RED,maxw=700); pup(c,300,1840,.80,T,OWNER,expr="ok" if T<b5 else "glad"); return
    DAY(c); shop(c,560,GY,1.35,"",(.93,.80,.58),TEAL,brd=0); k=eio(seg(T,b8-.05,b8+.4)); x,y,z=560-190*(1-k),1290-430*k,.30+.42*k; frm(c,x,y,z,WOMAN,T); num2(c,3,T,b6); T<b8 and word(c,"DON'T HIDE IT",640,270,160,WHITE,P(T,b7),back=NAVY,maxw=700); word(c,"FACE THE ROAD",640,270,160,WHITE,P(T,b8),back=RED,maxw=700); T>b8 and [pup(c,((i*420+(T-b8)*170)%1500)-150,1800,.9,T,NOWF[i],walk=1,look=.2,tilt=-.25,expr="wow",ph=i) for i in range(3)]
def happy(k,w,h,T,o,t="REAL CUSTOMER"):
    rgba(k,(.03,.36,.42)); k.paint(); [ (k.move_to(w*.30,h*.5),k.line_to(w*.30+2*w*math.cos(u),h*.5+2*w*math.sin(u)),k.line_to(w*.30+2*w*math.cos(u+.2),h*.5+2*w*math.sin(u+.2)),k.close_path(),rgba(k,(.06,.47,.52)),k.fill()) for u in[i*math.tau/16+T*.25 for i in range(16)]]; pup(k,w*.24,h*1.55,h/480,T,o,expr="glad",rh=(110,-430)); flat(k,"WE LOVE",w*.68,h*.30,h*.30,(1,1,1),maxw=w*.52); flat(k,"THIS SHOP!",w*.68,h*.68,h*.30,(1,.86,.15),maxw=w*.56)
def S14(c,T):
    a,b,d,e,g=[X(14,k) for k in(1,2,3,4,5)]
    if T<a: rays(c,RED,lt(RED,.10),T); num2(c,3,T,X(14)); word(c,"THAT'S WHERE",540,800,190,WHITE,P(T,X(14)+.1)); word(c,"WE COME IN",540,1030,210,MUST,P(T,X(14)+.35)); return
    if T<b: rays(c,CREAM,(.93,.87,.76),T); logo(c,540,900,820*P(T,a)); return
    ng=T>d; (NIGHT if ng else DAY)(c); shop(c,540,GY,1.3,"",(.93,.80,.58) if not ng else (.42,.38,.46),TEAL,brd=0); ng and glow(c,540,800,880,(1,.75,.4),.42); led(c,540,800,860,440,lambda k:happy(k,860,440,T,[WOMAN,OLDM,GIRL][int((T-b)/1.7)%3]),1,px=6); [pup(c,130+i*270,1800,.88,T,NOWF[i],face=1 if i<2 else -1,expr="wow" if i%2 else "glad",tilt=-.2,rh=(110,-430) if i%2 else (96,-250),ph=i) for i in range(4)]
    if T<d: head(c,"YOUR REAL CUSTOMERS",T,b,290,140,NAVY)
    elif T<e: head(c,"SEEN BY THE STREET",T,d,290,140,RED)
    else: head(c,"WE BUILD IT",T,e,230,140,NAVY); head(c,"WE INSTALL IT",T,g,390,140,MUST,INK)
def S15(c,T):
    a=X(15,1)
    if T<a: DAY(c); shop(c,560,1400,1.0,"MY SHOP",(.93,.80,.58),TEAL); [strip(c,p,q,16,WHITE,5) for p,q in(((180,560),(300,560)),((180,560),(180,680)),((920,560),(800,560)),((920,560),(920,680)),((180,1440),(300,1440)),((180,1440),(180,1320)),((920,1440),(800,1440)),((920,1440),(920,1320)))]; pup(c,230,1850,1.0,T,OWNER,rh=(140,-420),held=phn); head(c,"TAKE A PHOTO",T,X(15),300,180,RED); f=seg(T,a-.3,a); f>0 and (rgba(c,(1,1,1),(1-f)*.9),c.paint()); return
    rays(c,(.28,.62,.44),(.32,.67,.48),T); cut(c,rbox(190,420,700,1160,70),INK,d=22); cut(c,box(224,510,632,980),(.90,.93,.86),d=0); cut(c,box(224,510,632,120),(.07,.45,.36),d=5); flat(c,"TownLight Media",540,570,62,WHITE); k=max(.02,P(T,a+.1)); c.save(); c.translate(600,960); c.scale(k,k); cut(c,rbox(-220,-240,440,470,24),(.80,.95,.72),d=8); cut(c,box(-190,-210,380,380),SKY,d=0); shop(c,0,165,.50,"MY SHOP",(.93,.80,.58),TEAL); c.restore(); head(c,"WHATSAPP US",T,a,270,180,NAVY)
def S16(c,T):
    NIGHT(c); glow(c,540,850,1050,(1,.6,.4),.45)
    def f(k): rgba(k,(.03,.03,.10)); k.paint(); [(rgba(k,(.95,.10,.12) if j%2 else (1,.8,.2)),k.rectangle(((j*80+T*160)%1120)-80,y_,80,26),k.fill()) for j in range(14) for y_ in(0,694)]; flat(k,"CALL / WHATSAPP",480,130,110,(.40,1,.65),maxw=800); [flat(k,q,480,280+i*160,165,(1,1,1) if i==1 else (1,.90,.20)) for i,q in enumerate(("070","3333","050")) if T>=X(16,i)]
    led(c,540,850,960,720,f,1,frame=(.16,.18,.28)); [cut(c,box(x,1220,40,300),(.30,.32,.42),d=6) for x in(300,740)]; v=(T-s(16))*110; [push(c,(i*560+v)%1700-350,1790,.78,T,NOWF[i],8,old=0,ph=i) for i in range(3)]
def S17(c,T):
    rays(c,CREAM,(.93,.87,.76),T,y=800); cut(c,rbox(90,360,900,820,50),WHITE,d=22); k=P(T,s(17)+.05,.4); k>.02 and logo(c,540,770,760*k); t=L[NS]+.1; T>t and word(c,"070 3333 050",540,1340,150,WHITE,P(T,t),back=MAROON); T>t+.25 and word(c,"070 3333 548",540,1530,120,WHITE,P(T,t+.25),back=TEAL)
def THUMB(c):
    setT(1); rays(c,TEAL,lt(TEAL,.10),0); word(c,"NOBODY",540,390,250,WHITE,1,back=RED); word(c,"WANTED THIS",540,620,210,INK,1,back=MUST); cart(c,540,1470,2.15,0,1,0); pup(c,130,1500,.92,1,M30,face=-1,expr="mad"); pup(c,955,1500,.92,1,W30,expr="mad"); word(c,"THE TRICK THAT CHANGED EVERY SHOP",540,1600,90,WHITE,1,back=NAVY); tex(c)
FN=[globals()[f"S{i}"] for i in range(NS)]
CUTS=[0.0]+[round((s(i)-.10)*30)/30 for i in range(1,NS)]+[round((L[NS]+3.4)*30)/30]; END=CUTS[-1]; SL=.34
def frame(c,T0):
    i=max(k for k in range(NS) if CUTS[k]<=T0+1e-6); T=T0 if i in(14,16) else max(CUTS[i],math.floor(T0*15+1e-6)/15); setT(T); t=T-CUTS[i]
    def d(k): c.save(); FN[k](c,T); c.restore()
    if i and t<SL:
        d(i-1); q=eout((t+.03)/SL); ox,oy=[(1100*(1-q),0),(0,1960*(1-q)),(-1100*(1-q),0),(0,-1960*(1-q))][i%4]; c.save(); c.translate(ox,oy)
        for w,a in((60,.05),(34,.08),(14,.12)): rgba(c,(.08,.04,.08),a); c.rectangle(-w,-w,W+2*w,H+2*w); c.fill()
        c.rectangle(0,0,W,H); c.clip(); d(i); c.restore()
    else: d(i)
    tex(c)

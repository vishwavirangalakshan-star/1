"""The spinning pole (true facts, sources in the script doc). Cut-paper world that turns into LED light. Original drawings; TLM's own logo."""
import json,os
from paper import *
_f=os.path.join(os.path.dirname(os.path.abspath(__file__)),"story_pole_beats.json")
if os.path.exists(_f): _d=json.load(open(_f)); L,D_=_d["L"],_d["D"]
else: L=[i*7.0 for i in range(29)]; D_=[7.0]*28
def s(i): return L[i]
PH=_d.get("P") if os.path.exists(_f) else None
Q={(0,.62):3,(1,.42):2,(1,.62):3,(1,.2):1,(2,.14):1,(2,.40):2,(2,.42):2,(2,.54):3,(2,.68):4,(2,.8):6,(2,.82):6,(3,.45):2,(4,.42):2,(4,.66):3,(4,.8):(3,1.3),(4,.2):1,(5,.24):1,(5,.40):3,(5,.60):5,(5,.78):6,(6,.28):1,(6,.52):2,(6,.78):3,(7,.28):1,(7,.5):2,(8,.12):1,(8,.45):3,(9,.2):1,(9,.72):2,(10,.30):1,(10,.52):2,(10,.74):3,(11,.35):1,(12,.45):1,(13,.31):2,(13,.52):3,(13,.72):4,(14,.26):1,(14,.38):(1,.8),(14,.55):2,(14,.6):(2,.4),(14,.66):3,(14,.7):(3,.2),(15,.45):1,(16,.45):1,(17,.05):1,(17,.30):2,(17,.58):3,(18,.12):1,(18,.38):3,(18,.55):4,(18,.72):5,(19,.18):1,(19,.74):6,(20,.25):1,(20,.72):4,(21,.02):0,(21,.17):1,(21,.30):2,(21,.50):3,(21,.62):4,(22,.13):1,(22,.46):2,(22,.72):3,(23,.13):1,(23,.42):3,(23,.56):4,(23,.70):5,(24,.24):(1,-1.0),(24,.40):1,(24,.50):2,(24,.63):4,(25,.24):(1,-.45),(25,.38):1,(25,.56):2,(26,.02):0,(26,.34):1,(26,.70):2}
def X(i,q):
    k=Q.get((i,q))
    if PH and k is not None: return PH[i][k]-.05 if isinstance(k,int) else PH[i][k[0]]+k[1]
    return L[i]+q*D_[i]
GY=1500
def rays(c,a,b,T,x=540,y=1050,n=18,sp=.03):
    sheet(c,a); q=T*sp
    for i in range(n): u=q+i*math.tau/n; v=u+math.pi/n; c.move_to(x,y); c.line_to(x+2000*math.cos(u),y+2000*math.sin(u)); c.line_to(x+2000*math.cos(v),y+2000*math.sin(v)); c.close_path()
    rgba(c,b); c.fill()
def cloud(c,x,y,k): cut(c,[(x-120*k,y+30*k),(x-100*k,y-20*k),(x-40*k,y-60*k),(x+30*k,y-50*k),(x+90*k,y-24*k),(x+124*k,y+30*k)],WHITE,True,10)
def bld(c,x,y,w,h,col,win=(.98,.88,.62),roof=None,nx=2):
    cut(c,box(x,y-h,w,h),col,d=10); roof and cut(c,[(x-20,y-h),(x+w+20,y-h),(x+w-30,y-h-90),(x+30,y-h-90)],roof,d=8)
    for i in range(nx):
        for j in range(int((h-260)//170)): cut(c,box(x+w*(i+.5)/nx-34,y-h+50+j*170,68,96),win,d=3)
def day(c):
    sheet(c,SKY); cut(c,ell(840,330,120,120,18),MUST,True,10); cloud(c,250,300,1.2); cloud(c,640,520,.8)
    for x,h,cl in((-40,620,(.72,.82,.80)),(200,760,(.80,.86,.80)),(460,560,(.70,.80,.78)),(690,820,(.78,.84,.78)),(930,640,(.70,.80,.80))): bld(c,x,GY,250,h,cl,(.88,.93,.88))
    cut(c,box(-60,GY,1200,600),(.62,.60,.58),d=14); cut(c,box(-60,GY,1200,60),STONE,d=6); [cut(c,box(60+i*290,1760,150,22),CREAM,d=2) for i in range(4)]
def night(c):
    sheet(c,(.07,.10,.21)); [dot(c,(i*337)%1080,60+(i*211)%800,2.5+i%3,CREAM,.8) for i in range(46)]; cut(c,ell(850,300,90,90,18),CREAM,True,10)
    for x,h,cl in((-40,620,(.13,.17,.32)),(200,760,(.16,.20,.36)),(460,560,(.12,.16,.30)),(690,820,(.16,.21,.37)),(930,640,(.12,.16,.30))): bld(c,x,GY,250,h,cl,(.55,.46,.28))
    cut(c,box(-60,GY,1200,600),(.17,.18,.28),d=14); cut(c,box(-60,GY,1200,60),(.24,.25,.36),d=6); [cut(c,box(60+i*290,1760,150,22),(.55,.55,.50),d=2) for i in range(4)]
def medi(c):
    sheet(c,(.93,.80,.58)); cut(c,ell(200,380,110,110,18),(.90,.55,.30),True,10); cut(c,[(-60,1100),(200,820),(460,960),(760,760),(1140,1020),(1140,1600),(-60,1600)],(.70,.68,.48),True,10)
    for x,w,h in((-50,330,640),(290,270,520),(800,330,700)):
        cut(c,box(x,GY-h,w,h),(.93,.87,.74),d=11); cut(c,[(x-40,GY-h),(x+w+40,GY-h),(x+w/2,GY-h-240)],(.55,.28,.20),d=11); b=(.38,.25,.18)
        [cut(c,box(x+k*(w-24),GY-h,24,h),b,d=3) for k in(0,.5,1)]; [cut(c,box(x,GY-h+j,w,22),b,d=3) for j in(170,360)]; cut(c,box(x+w*.12,GY-h+50,70,90),(.40,.52,.55),d=3); cut(c,box(x+w*.64,GY-h+220,70,90),(.40,.52,.55),d=3)
    cut(c,box(-60,GY,1200,600),(.66,.56,.44),d=14); [cut(c,ell((i*173)%1100,GY+90+(i%5)*76,60,20,10),(.60,.50,.39),True,2) for i in range(18)]
def labbg(c):
    sheet(c,(.80,.88,.86)); [cut(c,box(60+i*340,300,280,360),(.90,.95,.93),d=6) for i in range(3)]; cut(c,box(-60,GY,1200,600),(.55,.66,.66),d=12)
DAY,NIGHT,MEDI,LABB=map(cached,(day,night,medi,labbg))
def board(c,x,y,w,h,txt,col=RED,fg=WHITE,rot=0,old=0,k=1):
    if k<=.01: return
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); cut(c,box(-w/2,-h/2,w,h),col,d=9); cut(c,box(-w/2+12,-h/2+12,w-24,h-24),lt(col,.10),d=0); 
    ls=txt.split("|"); [flat(c,q,0,(i-(len(ls)-1)/2)*h*.40,h*(.52 if len(ls)==1 else .32),fg,maxw=w-50) for i,q in enumerate(ls)]
    if old: [line(c,[(-w/2,-h/2+q),(-w/2+q,-h/2)],2.5,WHITE,.8) for q in(30,60,95)]; [line(c,[(-w/2,-h/2),(-w/2+90*math.cos(q),-h/2+90*math.sin(q))],2.5,WHITE,.8) for q in(.2,.8,1.35)]; cut(c,[(w/2-60,h/2),(w/2,h/2-50),(w/2,h/2)],dk(col,.6),d=3)
    c.restore()
def shop(c,x,y,k,txt="SHOP",col=(.93,.80,.58),bc=TEAL,old=0,brd=1,open_=1):
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k,k); cut(c,box(-280,-640,560,640),col,d=14); cut(c,box(-230,-270,300,190),(.75,.90,.90),d=5); [cut(c,box(-205+i*70,-140-(i%2)*30,50,60+(i%2)*30),[RED,MUST,TEAL,PINK][i],d=3) for i in range(4)]; cut(c,box(110,-300,130,300),(.40,.26,.20),d=5); dot(c,220,-150,8,BRASS)
    for i in range(8): cut(c,[(-300+i*75,-400),(-225+i*75,-400),(-225+i*75,-316),(-262+i*75,-290),(-300+i*75,-316)],RED if i%2 else WHITE,d=5)
    cut(c,box(-300,-420,600,26),dk(bc),d=4); c.restore(); brd and board(c,x,y-520*k,500*k,160*k,txt,bc,old=old)
def tag(c,t,x,y,size,k,back=NAVY,col=WHITE,rot=0.0): word(c,t,x,y,size,col,k,back=back,rot=rot)
def cross(c,x,y,r,k,col=RED):
    if k>.01: [strip(c,(x-g*r*k,y-r*k),(x+g*r*k,y+r*k),r*.34,col,8) for g in(1,-1)]
def tick(c,x,y,r,k,col=GREEN):
    if k>.01: strip(c,(x-r*.8*k,y),(x-r*.2*k,y+r*.6*k),r*.36,col,7); strip(c,(x-r*.2*k,y+r*.6*k),(x+r*.9*k,y-r*.7*k),r*.36,col,7)
def drop(c,x,y,k): k>.01 and cut(c,[(x,y-70*k),(x+36*k,y),(x+30*k,y+34*k),(x,y+50*k),(x-30*k,y+34*k),(x-36*k,y)],RED,True,8)
def eye(c,x,y,k,lx,ly,T,lid=0):
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k,k); cut(c,[(-300,0),(-170,-120),(0,-165),(170,-120),(300,0),(170,115),(0,150),(-170,115)],WHITE,True,14); c.save(); c.translate(lx*110,ly*44); cut(c,ell(0,-4,112,112,20),(.36,.22,.14),True,5); cut(c,ell(0,-4,56,56,16),INK,True,0); dot(c,30,-40,20,WHITE); c.restore()
    if (T*.4)%1<.035 or lid: cut(c,[(-306,6),(-170,-126),(0,-172),(170,-126),(306,6),(170,20),(0,28),(-170,20)],SK2,True,6)
    [strip(c,(q*96,-150+abs(q)*18),(q*122,-214+abs(q)*30),16,INK,4) for q in(-2,-1,0,1,2)]; c.restore()
def person(c,x,y,k,T,i,**kw): pup(c,x,y,k,T,[MAN,WOMAN,OLDM,GIRL,KID,TECH][i%6],ph=i*1.4,**kw)
def scissors(c): c.save(); c.rotate(-.5); strip(c,(-6,0),(14,-96),13,GREY,3); strip(c,(6,0),(-14,-96),13,lt(GREY,.4),3); [ (c.new_sub_path(),c.arc(q,16,14,0,math.tau),c.set_line_width(7),rgba(c,RED),c.stroke()) for q in(-14,14)]; c.restore()
def tooth(c,x,y,k,r=0): k>.01 and (c.save(),c.translate(x,y),c.rotate(r),c.scale(k,k),cut(c,[(-70,-60),(-30,-84),(0,-70),(30,-84),(70,-60),(62,10),(44,86),(22,80),(6,24),(-6,24),(-22,80),(-44,86),(-62,10)],WHITE,True,9),c.restore())
def bone(c,x,y,k,r=.5): k>.01 and (c.save(),c.translate(x,y),c.rotate(r),c.scale(k,k),[cut(c,ell(g*92,h*22,34,30,10),CREAM,True,6) for g in(-1,1) for h in(-1,1)],cut(c,box(-90,-20,180,40),CREAM,d=0),c.restore())
def roll(c,x,y,k): k>.01 and (c.save(),c.translate(x,y),c.scale(k,k),cut(c,[(0,-60),(170,-50),(166,-4),(20,60)],WHITE,d=6),cut(c,ell(0,0,64,64,16),WHITE,True,9),[ (c.new_sub_path(),c.arc(0,0,r,0,math.tau),c.set_line_width(3),rgba(c,GREY),c.stroke()) for r in(44,26,10)],c.restore())
def bowl(c,x,y,k): cut(c,[(x-80*k,y-50*k),(x+80*k,y-50*k),(x+50*k,y+30*k),(x-50*k,y+30*k)],(.62,.40,.26),d=7); cut(c,ell(x,y-50*k,80*k,17*k,14),RED,True,2)
def bub(c,x,y,w,h,k,col=WHITE,tail=-1):
    if k<=.01: return 0
    c.save(); c.translate(x,y); c.scale(k,k); cut(c,[(tail*w*.12,h/2-10),(tail*w*.30,h/2-10),(tail*w*.34,h/2+80)],col,d=8); cut(c,rbox(-w/2,-h/2,w,h,46),col,d=12); c.restore(); return 1
def stopw(c,x,y,k,q,n):
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k,k); cut(c,box(-24,-206,48,50),GREY,d=5); cut(c,ell(0,0,160,160,24),NAVY,True,12); cut(c,ell(0,0,130,130,24),WHITE,True,0); c.move_to(0,0); c.arc(0,0,126,-math.pi/2,-math.pi/2+math.tau*q); c.close_path(); rgba(c,RED,.85); c.fill(); flat(c,str(n),0,0,150,INK); c.restore()
def patent(c,x,y,k):
    if k<=.01: return
    c.save(); c.translate(x,y); c.rotate(-.06); c.scale(k,k); cut(c,box(-230,-300,460,600),CREAM,d=13); flat(c,"PATENT",0,-230,90,INK); [line(c,[(-180,130+i*36),(180-(i%2)*70,130+i*36)],6,GREY) for i in range(4)]; c.save(); c.translate(0,90); c.scale(.36,.36); pole(c,0,0,1,.2,wind=1); c.restore(); cut(c,ell(150,230,54,54,14),RED,True,6); flat(c,"1905",150,230,40,WHITE); c.restore()

def S0(c,T):
    a=X(0,.62); DAY(c); cam(c,1+.008*(T-s(0))); shop(c,800,GY,.86,"SALON",(.80,.66,.52),NAVY); pole(c,340,GY+60,1.32,T*.8,.5); pup(c,900,1760,.86,T,OWNER,face=-1,rh=(120,-400),expr="ok",talk=1)
    if T<a: tag(c,"SEEN THIS?",540,300,190,P(T,.12),RED)
    else: [drop(c,340+(-1)**i*22*i,700+((T*520+i*260)%900),.9) for i in range(3)]; word(c,"RED = BLOOD",540,300,210,RED,P(T,a),back=CREAM)
def S1(c,T):
    a,b=X(1,.42),X(1,.62)
    if T<a: rays(c,NAVY,lt(NAVY,.08),T); pole(c,540,1560,1.45,T*.9,.9); word(c,"THE SECRET",540,300,190,MUST,P(T,s(1)+.1)); [person(c,150+i*260-(0 if i<2 else -100),1780,.62,T,i,walk=1,face=1 if i<2 else -1,expr="glad") for i in range(4)]; tag(c,"BRINGS CUSTOMERS",540,480,110,P(T,X(1,.2)),RED); return
    DAY(c); pole(c,540,GY+40,.95,T*.8,.3); x=(T-a)*200; [person(c,(-100+i*260+x)%1300-100,1760-(i%2)*90,.85,T,i,walk=1,look=.6,expr="ok") for i in range(4)]; word(c,"EVERYONE SEES IT",540,300,150,WHITE,P(T,a+.1),back=TEAL); T>b and word(c,"FEW USE IT",540,500,170,WHITE,P(T,b),back=RED)
def S2(c,T):
    a=X(2,.14); MEDI(c); cam(c,1+.012*(T-s(2))); word(c,"MIDDLE AGES, EUROPE",540,250,130,CREAM,P(T,s(2)+.1),back=(.38,.25,.18)); pup(c,300,1740,1.15,T,BARB,rh=(130,-420+18*math.sin(T*9)) if T<X(2,.8) else (110,-300),held=scissors,expr="ok",talk=1); pup(c,820,1740,1.0,T,dict(MAN,top=(.56,.50,.30),skin=SK3,hair=(.45,.28,.15)),face=-1,expr="wow" if T>X(2,.42) else "ok")
    it=[(X(2,.40),lambda q:tooth(c,250,550,1.05*q),"TEETH"),(X(2,.54),lambda q:bone(c,540,550,.85*q),"BONES"),(X(2,.68),lambda q:drop(c,830,565,1.4*q),"BLOOD")]
    for t,f,n in it: q=P(T,t); x={"TEETH":250,"BONES":540,"BLOOD":830}[n]; q>.01 and (cut(c,rbox(x-130*q,440-10,260*q,300,30),(.55,.74,.76),d=11),f(q),word(c,n,x,692,60,INK,q))
    T>X(2,.82) and word(c,"MEDICINE?!",540,845,115,WHITE,P(T,X(2,.82)),back=RED,rot=-.04)
def S3(c,T):
    a=X(3,.45); MEDI(c); v=T-s(3); pup(c,200,1560,.95,T,BARB,expr="sad",rh=(110,-430)); [pup(c,(260+i*330+v*150)%1500-150,1790-(i%2)*60,.86,T,dict([MAN,GIRL,OLDM][i%3],skin=SK3),walk=1,look=1,ph=i) for i in range(4)]
    word(c,"SAME PROBLEM AS YOU",540,300,140,WHITE,P(T,s(3)+.2),back=NAVY); T>a and word(c,"HOW TO GET THEM IN?",540,500,150,MUST,P(T,a),back=RED)
def S4(c,T):
    a,b=X(4,.42),X(4,.66)
    sheet(c,(.80,.70,.54)); [cut(c,box(-40+(i%2)*60+j*230,120+i*120,214,104),(.74,.63,.48),d=3) for i in range(15) for j in range(-1,6)]; cam(c,1+.015*(T-s(4))); cut(c,box(150,620,780,720),(.38,.25,.18),d=16); cut(c,box(190,660,700,640),(.98,.86,.58),d=0); cut(c,box(526,660,28,640),(.38,.25,.18),d=5); cut(c,box(110,1330,860,60),(.48,.32,.22),d=10); [bowl(c,x,1300,1.3*P(T,X(4,.2)+.2+i*.25)) for i,x in enumerate((300,540,780)) if T>X(4,.2)+.2+i*.25]
    word(c,"LONDON",540,270,200,CREAM,P(T,s(4)+.1),back=(.38,.25,.18)); T>a and T<b and tag(c,"THE FIRST ADVERT?",540,480,110,P(T,a),RED); pup(c,250,1850,.9,T,BARB,rh=(130,-440),expr="glad" if T<b else "sad"); pup(c,860,1850,.86,T,dict(GIRL,skin=SK3),face=-1,expr="wow",lh=(-60,-420),rh=(70,-430))
    if T>b: word(c,"1307",540,480,170,WHITE,P(T,b),back=NAVY); k=1.7-.7*eout(seg(T,X(4,.80),X(4,.80)+.2)); T>X(4,.80) and word(c,"BANNED",540,1010,250,RED,k,rot=-.14,back=CREAM)
def S5(c,T):
    a,b,d=X(5,.24),X(5,.40),X(5,.60)
    if T<d: rays(c,(.88,.80,.62),(.93,.86,.70),T); pole(c,540,1640,1.55*P(T,s(5)+.1),0); word(c,"THEN CAME THE POLE",540,260,140,WHITE,P(T,s(5)+.1),back=NAVY); T>a and (drop(c,200,900,1.5*P(T,a)),tag(c,"BLOOD",200,1080,90,P(T,a+.1),RED)); T>b and (roll(c,870,900,1.1*P(T,b)),tag(c,"BANDAGE",860,1080,80,P(T,b+.1),WHITE,INK)); return
    MEDI(c); pole(c,540,1500,1.0,0); [pup(c,x,1770,.92,T,dict(o,skin=SK3),face=f,rh=(130,-440),expr="glad",ph=x) for x,o,f in((190,MAN,1),(890,GIRL,-1))]; word(c,"ZERO WORDS",540,280,190,WHITE,P(T,d),back=RED); T>X(5,.78) and word(c,"EVERYONE UNDERSTOOD",540,490,120,INK,P(T,X(5,.78)),back=MUST)
def S6(c,T):
    a,b=X(6,.52),X(6,.78)
    if T<a: sheet(c,SKY); cloud(c,240,560,1.3); cloud(c,880,720,1.0); cut(c,[(-60,1500),(300,1400),(700,1470),(1140,1390),(1140,2000),(-60,2000)],GREEN,True,12); pole(c,330,1600,1.05,T*.9,wind=1); [line(c,[((T*700+i*330)%1500-250,760+i*110),((T*700+i*330)%1500-60,760+i*110)],9,WHITE,.9) for i in range(4)]; patent(c,790,1130,1.0*P(T,X(6,.28))); word(c,"1905",540,300,260,RED,P(T,s(6)+.1),back=CREAM); return
    lit=eout(seg(T,b,b+.3)); c.save(); rays(c,(.10,.13,.25),(.13,.17,.30),T); c.restore(); pole(c,540,1700,1.42,T*1.3,lit); word(c,"+ MOTOR",540,290,190,MUST,P(T,a+.05)); T>b and word(c,"+ LIGHT",540,490,190,WHITE,P(T,b))
def S7(c,T):
    a=X(7,.5); cut(c,box(-60,-60,600,2100),(.80,.80,.76),d=0); cut(c,box(540,-60,620,2100),MUST,d=16); pole(c,270,1500,1.15,0); g=T>a; pole(c,810,1500,1.15+(.06*math.sin(T*8) if g else 0),(T-a)*1.4 if g else 0,.6*seg(T,a,a+.3)); word(c,"SAME POLE",270,420,100,INK,P(T,s(7)+.1),maxw=440); word(c,"SAME COLOURS",270,560,86,INK,P(T,X(7,.28)),maxw=440); g and word(c,"BUT IT MOVES!",810,460,120,WHITE,P(T,a),back=RED,maxw=430)
def signs(c,T,mv=-1,t0=0):
    N_=[("BAKERY",(.86,.50,.36)),("PHONES",(.36,.52,.66)),("SALON",PINK),("TYRES",(.45,.45,.50)),("PHARMACY",(.45,.62,.45)),("BOOKS",(.80,.65,.35)),("TAILOR",(.60,.42,.55)),("HOTEL",(.75,.38,.32)),("SHOES",(.40,.58,.60))]
    for i,(n,cl) in enumerate(N_):
        x,y=200+(i%3)*340,850+(i//3)*215; r=N(i*5+3,.04); k=1
        if i==mv and T>t0: r+=.16*math.sin((T-t0)*13); k=1.16
        board(c,x,y,300,170,n,cl if i!=mv or T<t0 else RED,rot=r,k=k)
def S8(c,T):
    a=X(8,.45); sheet(c,(.84,.86,.82)); signs(c,T); q=(T-s(8))*1.7
    if T<X(8,.12): word(c,"THINK...",540,360,200,WHITE,P(T,s(8)+.05),back=NAVY)
    else: eye(c,540,360,.95*P(T,X(8,.12)),math.sin(q*1.9),.8+.4*math.sin(q),T)
    pup(c,540,1900,.76,T,MAN,walk=.5 if T<a else 0,look=math.sin(q*1.9),expr="hm"); T>a and word(c,"WHERE DO YOU LOOK?",540,635,130,WHITE,P(T,a),back=RED)
def S9(c,T):
    a=X(9,.72); LABB(c); cam(c,1+.012*(T-s(9))); word(c,"2003",540,240,220,WHITE,P(T,s(9)+.1),back=NAVY); word(c,"WASHINGTON UNIVERSITY",540,450,96,INK,P(T,X(9,.2)),back=CREAM); pup(c,240,1760,1.2,T,DOC1,rh=(130,-430),talk=T<a,expr="ok" if T<a else "wow"); pup(c,850,1760,1.2,T,DOC2,face=-1,rh=(120,-300),expr="hm" if T<a else "wow",held=lambda c:cut(c,box(-50,-60,100,130),CREAM,d=5)); cut(c,box(390,800,310,420),NAVY,d=12)
    for i in range(9): x,y=450+(i%3)*95,880+(i//3)*125; q=i==int(T*2.2)%9 and T<a; cut(c,box(x-32,y-40,64,80),MUST if q else CREAM,d=4); flat(c,"HSEUPAHSE"[i],x,y,52,INK)
    T>a and word(c,"SURPRISE!",540,690,170,WHITE,P(T,a),back=RED,rot=-.05)
def S10(c,T):
    a=X(10,.52); m=X(10,.74); sheet(c,(.90,.88,.80) if T<a else (.13,.19,.34)); k=0
    for i in range(20):
        x,y=150+(i%4)*260,860+(i//4)*200; o=0; cl=TEAL if T<a else (.30,.38,.54)
        if T<a: o=26*math.sin(T*6+i)
        elif i==9 and T>m: o=60*math.sin((T-m)*12)*math.exp(-(T-m)*.5); cl=RED; k=1
        cut(c,ell(x+o,y,66 if not(i==9 and k) else 84,66 if not(i==9 and k) else 84,16),cl,True,9)
    if T<a: word(c,"JUST MOVING?",540,250,170,WHITE,P(T,s(10)+.1),back=NAVY); eye(c,540,540,.72,0,0,T,lid=(T*1.1)%1<.5); T>X(10,.30) and word(c,"BORING",850,560,100,WHITE,P(T,X(10,.30)),back=GREY,rot=.1)
    else: word(c,"STARTS TO MOVE",540,250,170,MUST,P(T,a)); q=seg(T,m+.05,m+.2); eye(c,540,540,.72+.12*q,(-.52)*q,.95*q,T); q>0 and T-m<.8 and [line(c,[(410+130*math.cos(u),1260+130*math.sin(u)),(410+(150+90*seg(T,m,m+.4))*math.cos(u),1260+(150+90*seg(T,m,m+.4))*math.sin(u))],9,MUST) for u in[i*math.tau/10 for i in range(10)]]
def S11(c,T):
    a=X(11,.35); rays(c,RED,lt(RED,.10),T); v=T-a; q=eio(seg(T,a,a+.35)); sx=abs(math.cos(q*math.pi)); c.save(); c.translate(540,960); c.scale(max(.03,sx),1); g=q>.5; cut(c,rbox(-420,-330,840,660,40),CREAM if not g else NAVY,d=18); flat(c,"SAME" if not g else "CHANGE",0,0,330,INK if not g else MUST,maxw=720); c.restore(); word(c,"IT'S ABOUT",540,380,170,WHITE,P(T,s(11)+.05))
def S12(c,T):
    a=X(12,.45); DAY(c); cam(c,1+.012*(T-s(12)),540,900); shop(c,540,GY,1.25,"YOUR SHOP",(.86,.76,.60),(.45,.52,.50),old=1); pup(c,190,1770,.95,T,OWNER,expr="hm",rh=(70,-440),look=.8); word(c,"YOUR BOARD",540,240,170,WHITE,P(T,s(12)+.1),back=NAVY)
    if T>a: n=int((T-a)*7); y=2026-min(n//2,6); [cut(c,box(740+i*6,1180-i*6,270,300),CREAM,d=6) for i in range(3)]; cut(c,box(752,1168,270,70),RED,d=0); flat(c,str(y),887,1330,120,INK); [cut(c,[(700-j*130-(T*90)%60,1500+((T*260+j*140)%420)),(790-j*130-(T*90)%60,1480+((T*260+j*140)%420)),(800-j*130-(T*90)%60,1580+((T*260+j*140)%420)),(712-j*130-(T*90)%60,1590+((T*260+j*140)%420))],CREAM,d=5) for j in range(2)]; word(c,"LAST CHANGED WHEN?",540,440,130,WHITE,P(T,a),back=RED)
def S13(c,T):
    a,b=X(13,.31),X(13,.52)
    if T<a: rays(c,TEAL,lt(TEAL,.08),T); n=int(914*eout(seg(T,s(13)+.3,a-.6))+.95); [person(c,60+(i%8)*138,1240+(i//8)*230,.42*P(T,s(13)+.05+i*.03),T,i,expr="ok") for i in range(24)]; word(c,"USA SURVEY 2012",540,280,130,WHITE,P(T,s(13)+.1),back=NAVY); word(c,str(n),540,600,360,MUST,1); word(c,"PEOPLE",540,840,120,WHITE,1); return
    if T<b: rays(c,MUST,lt(MUST,.22),T); n=int(76*eout(seg(T,a,a+.7))+.9); word(c,f"{n}%",540,620,520,RED,P(T,a)); [person(c,110+(i%10)*96,1160+(i//10)*0+(i//10)*170,.30,T,i,expr="glad" if i<38 else "sad") if 0 else cut(c,ell(108+(i%10)*96,1080+(i//10)*96,34,34,12),RED if i<n/2 else CREAM,True,5) for i in range(50)]; return
    DAY(c); q=eio(seg(T,b+.2,X(13,.95))); shop(c,680,GY,1.15,"NEW HERE!",(.93,.80,.58),RED); pup(c,60+q*700,1680-q*150,.95-.14*q,T,WOMAN,walk=1 if q<1 else 0,expr="glad"); word(c,"WENT IN",540,250,170,WHITE,P(T,b),back=NAVY); word(c,"BECAUSE OF THE BOARD",540,440,120,INK,P(T,X(13,.72)),back=MUST)
def S14(c,T):
    a=X(14,.26); rays(c,(.72,.74,.74),(.78,.80,.79),T); n=int(52*eout(seg(T,s(14)+.1,s(14)+.8))+.9); word(c,f"{n}%",540,420,420,RED,P(T,s(14)+.05)); board(c,540,930,840,250,"RESTURANT",(.60,.66,.40),(.95,.90,.30),rot=-.05*eout(seg(T,X(14,.55),X(14,.6))),k=P(T,a)); T>X(14,.38) and cross(c,740,930,110,P(T,X(14,.38))); v=max(0,T-X(14,.66)); [person(c,300+i*470+v*170*(1 if i else -1),1870,.85,T,i+1,walk=1 if v>0 else 0,face=(1 if i else -1) if v>0 else (1-2*i),expr="mad",tilt=.05) for i in range(2)]; T>X(14,.7) and word(c,"LESS WILLING TO ENTER",540,1190,110,WHITE,P(T,X(14,.7)),back=NAVY)
def S15(c,T):
    a=X(15,.45); DAY(c); shop(c,540,GY,1.2,"",(.93,.80,.58),RED,brd=0); k=1+.02*math.sin(T*9); board(c,540,870,640*k,240,"",RED); op=.5+.5*math.sin(T*15); [dot(c,540+g*110,840,26,WHITE) or dot(c,540+g*110+8,842,12) for g in(-1,1)]; cut(c,[(470,900),(610,900),(585,905+50*op),(495,905+50*op)],CREAM,True,0); bub(c,560,440,900,260,P(T,s(15)+.15)) and word(c,"I TALK FIRST!" ,560,440,170,RED,P(T,s(15)+.25),d=4); pup(c,200,1870,.80,T,OWNER,expr="wow"); pup(c,880,1870,.80,T,WOMAN,face=-1,look=0,expr="ok",tilt=-.12); T>a and word(c,"BEFORE YOU SAY A WORD",540,1235,120,WHITE,P(T,a),back=NAVY)
def S16(c,T):
    rays(c,TEAL,lt(TEAL,.08),T); word(c,"DO THIS TODAY",540,330,180,WHITE,P(T,s(16)+.1),back=RED); [ (c.save(),c.translate(200+i*340,1000),c.rotate(N(i+9,.06)),c.scale(max(.02,P(T,X(16,.45)+i*.18)),max(.02,P(T,X(16,.45)+i*.18))),cut(c,rbox(-150,-230,300,460,30),[CREAM,MUST,WHITE][i],d=15),flat(c,str(i+1),0,0,320,[RED,NAVY,TEAL][i]),c.restore()) for i in range(3)]; pup(c,540,1860,1.0,T,OWNER,expr="glad",lh=(-120,-440),rh=(120,-440))
def num(c,i,T,t): c.save(); c.translate(150,250); k=max(.02,P(T,t)); c.scale(k,k); cut(c,ell(0,0,105,105,20),RED,True,12); flat(c,str(i),0,0,150,WHITE); c.restore()
def S17(c,T):
    a,b,d=X(17,.05),X(17,.30),X(17,.58); DAY(c); shop(c,760,1300,.78,"???" if T>d else "MY SHOP",(.93,.80,.58),TEAL); q=eio(seg(T,a,b)); pup(c,700-q*500,1490+q*300,.70+q*.35,T,OWNER,face=-1 if q<1 else 1,walk=0<q<1,expr="ok" if T<d else "hm",rh=(110,-440) if q>=1 else (96,-250)); num(c,1,T,s(17)+.02); word(c,"CROSS THE ROAD",620,250,130,WHITE,P(T,a+.1),back=NAVY,maxw=740)
    if T>b: u=clamp((T-b)/max(.6,(d-b)),0,1); stopw(c,300,790,1.0*P(T,b),u,max(0,3-int(u*3))); T<d and word(c,"3 SECONDS",660,470,140,INK,P(T,b+.1),back=MUST,maxw=640)
    if T>d: word(c,"WHAT DO YOU SELL?",540,465,140,WHITE,P(T,d),back=RED); pup(c,880,1790,.95,T,WOMAN,face=-1,expr="hm",rh=(70,-440))
def S18(c,T):
    a,b,d=X(18,.12),X(18,.38),X(18,.72); rays(c,(.96,.88,.66),(.98,.92,.76),T); num(c,2,T,s(18)+.02); word(c,"WRITE THE PRICE",620,250,130,WHITE,P(T,s(18)+.2),back=NAVY,maxw=740); board(c,285,760,440,260,"RICE & CURRY",(.55,.60,.62),k=P(T,b)); T>X(18,.55) and board(c,795,760,460,300,"RICE & CURRY|RS. 350",RED,k=P(T,X(18,.55)))
    if T>d: q=eout(seg(T,d,d+.7)); cut(c,box(170,1640-300,230,300),(.55,.60,.62),d=12); h=300+165*q; cut(c,box(680,1640-h,230,h),RED,d=12); word(c,f"+{int(55*q+.9)}%",795,1640-h-130,230,RED,1,back=WHITE,maxw=440); word(c,"SOLD",285,1500,80,WHITE,1,maxw=200); word(c,"SOLD",795,1500,80,WHITE,1,maxw=200); word(c,"ONE RETAILER'S TEST",540,1750,64,INK,1)
    else: [person(c,285+i*510,1730,.85,T,i,expr="hm" if i==0 else "glad",rh=(110,-430),face=1-2*i) for i in range(2)]
def S19(c,T):
    a=X(19,.30); rays(c,(.36,.60,.62),(.42,.66,.66),T); num(c,3,T,s(19)+.02); word(c,"CHANGE IT",620,250,170,WHITE,P(T,s(19)+.2),back=RED,maxw=740); O=[("NEW OFFER",RED),("NEW ITEM",TEAL),("BUY 2 GET 1",MAROON),("FRESH TODAY",(.85,.45,.20))]; v=max(0,T-X(19,.18)); n=int(v/1.0); f=(v%1.0); q=eio(seg(f,0,.25)); 
    c.save(); c.translate(540,860); t,cl=O[n%4]; o,ocl=O[(n-1)%4]; y=max(.03,abs(math.cos(q*math.pi/2+math.pi/2))) if n or f else 1; board(c,0,0,820,360,o if n and q<1 else t,ocl if n and q<1 else cl); c.save(); c.translate(0,-180); c.scale(1,max(.03,q)); board(c,0,180,820,360,t,cl); c.restore(); c.restore(); [cut(c,ell(240+i*200,660,16,30,10),GREY,True,4) for i in range(4)]; word(c,f"WEEK {n%4+1}",540,520,110,INK,1,back=CREAM); eye(c,540,1420,1.05,0,-.9 if f<.45 else -.2,T); T>X(19,.74) and word(c,"EYES GO TO CHANGE",540,1720,120,WHITE,P(T,X(19,.74)),back=NAVY)
def S20(c,T):
    a=X(20,.25); DAY(c); shop(c,640,GY,1.1,"",(.93,.80,.58),TEAL,brd=0); board(c,640,930,560,180,"WEEK 9 SALE",MAROON,rot=.05*math.sin(T*2)); [strip(c,(300+g*50,1700),(360+g*36,860),18,KRAFT,7) for g in(-1,1)]; [strip(c,(255+i*7,1620-i*110),(360+i*3,1620-i*110),14,KRAFT,4) for i in range(7)]; pup(c,345,1420,.95,T,OWNER,expr="sad",rh=(150,-430+20*math.sin(T*10)),lh=(-90,-420)); [cut(c,[(700+i*20,1800-i*34),(1000+i*12,1790-i*34),(1006+i*12,1822-i*34),(704+i*20,1834-i*34)],[RED,MUST,TEAL,CREAM,MAROON][i%5],d=6) for i in range(int(min(7,(T-s(20))*2)))]; word(c,"HONESTLY...",540,250,180,WHITE,P(T,s(20)+.1),back=NAVY); T>a and word(c,"PRINT. HANG. REMOVE.",540,440,120,INK,P(T,a),back=MUST); T>X(20,.72) and word(c,"WHO HAS TIME?",540,640,150,WHITE,P(T,X(20,.72)),back=RED,rot=-.03)
def S21(c,T):
    c.save(); sheet(c,(.12,.16,.29)); c.restore(); cut(c,rbox(110,360,860,1080,40),CREAM,d=20); word(c,"THE BOARD YOU NEED",540,230,130,MUST,P(T,s(21)+.05)); it=[("SEEN FROM FAR",.02),("SHOWS PRICE",.17),("KEEPS CHANGING",.30),("WORKS AT NIGHT",.50)]
    for i,(t,q) in enumerate(it): k=P(T,X(21,q)+.05); y=520+i*180; cut(c,box(170,y-56,112,112),WHITE,d=6); tick(c,226,y,52,k); word(c,t,630,y,100,INK,max(.01,k),maxw=620,d=5)
    T>X(21,.62) and word(c,"ALL IN ONE PLACE?",540,1290,140,WHITE,P(T,X(21,.62)),back=RED); pup(c,540,1960,.72,T,OWNER,expr="hm",rh=(70,-440))
def adv(k,w,h,T,i,sub=0):
    f=(T%1)
    if i==0: rgba(k,(.05,.05,.10)); k.paint(); [ (k.move_to(-60,j*150-((T*190)%150)),k.line_to(w+60,j*150-150-((T*190)%150)),k.line_to(w+60,j*150-80-((T*190)%150)),k.line_to(-60,j*150+70-((T*190)%150)),k.close_path(),rgba(k,(.95,.10,.12) if j%2 else (1,1,1)),k.fill()) for j in range(-1,int(h/150)+4)]
    if i==1: rgba(k,(.98,.55,.05)); k.paint(); flat(k,"GOOD",w/2,h*.28,h*.34,(1,1,1),maxw=w*.86); flat(k,"MORNING",w/2,h*.66,h*.34,(.35,.05,.05),maxw=w*.86)
    if i==2: rgba(k,(.80,.05,.10)); k.paint(); flat(k,"RICE & CURRY",w/2,h*.27,h*.30,(1,1,1),maxw=w*.86); flat(k,"RS. 350",w/2,h*(.68+.02*math.sin(T*8)),h*.42,(1,.90,.15),maxw=w*.86)
    if i==3: rgba(k,(.06,.03,.22)); k.paint(); [ (rgba(k,(1,.9,.3)),k.arc((j*97)%w,(j*61+T*60)%h,5,0,math.tau),k.fill()) for j in range(16)]; flat(k,"KOTTU",w/2,h*.30,h*.38,(1,.80,.10),maxw=w*.8); flat(k,"TONIGHT!",w/2,h*.70,h*.32,(1,1,1),maxw=w*.86)
    if i==4: rgba(k,(.02,.45,.30)); k.paint(); q=.5+.5*math.sin(T*9); flat(k,"BUY 2 GET 1",w/2,h*.34,h*.36,(1,1,1),maxw=w*.88); flat(k,"TODAY",w/2,h*.72,h*.32,(1,.9*q+.1,.2),maxw=w*.7)
def ledad(T,t0,seq,per=1.3):
    n=int(max(0,T-t0)/per); return seq[n%len(seq)]
def S22(c,T):
    a,b=X(22,.13),X(22,.46); NIGHT(c); cut(c,box(330,1240,40,280),(.30,.32,.42),d=6); cut(c,box(710,1240,40,280),(.30,.32,.42),d=6); on=eout(seg(T,a,a+.25))*(1 if (T-a)>.35 or int((T-a)*30)%3 else .35)
    if on>0: glow(c,540,950,1050,(1,.55,.40),.40*on)
    def f(k):
        if T<b: adv(k,920,560,T,0); rgba(k,(.02,.02,.06),.80); k.rectangle(60,170,800,230); k.fill(); flat(k,"LED SCREEN",460,285,190,(1,.92,.30),maxw=740)
        else: adv(k,920,560,T,ledad(T,b,[2,4,0,3],1.1))
    led(c,540,950,920,560,f,on,frame=(.16,.18,.28)); T<b and word(c,"THE ANSWER:",540,340,170,WHITE,P(T,s(22)+.02),back=NAVY); T>b and (word(c,"OLD SECRET",540,290,150,WHITE,P(T,b),back=MAROON),word(c,"NEW LIGHT",540,480,160,INK,P(T,X(22,.72)),back=MUST)); [person(c,130+i*270,1790,.80,T,i,face=1 if i<2 else -1,expr="wow" if T>a and T<b else "glad" if T>=b else "ok",look=0,rh=(110,-440) if T>a else (96,-250)) for i in range(4)]
def S23(c,T):
    a,b,d=X(23,.13),X(23,.42),X(23,.70); ng=T>X(23,.56); (NIGHT if ng else DAY)(c)
    if T<a: rays(c,CREAM,(.93,.87,.76),T); logo(c,540,900,820*P(T,s(23)+.02)) if T>s(23)+.03 else None; return
    shop(c,540,GY,1.25,"",(.93,.80,.58) if not ng else (.42,.38,.46),TEAL,brd=0); inst=T<b; y=820-(0 if not inst else 500*(1-eio(seg(T,a+.1,a+1.2)))); 
    if inst: line(c,[(360,-50),(360,y-150)],8); line(c,[(720,-50),(720,y-150)],8)
    glow(c,540,y,820,(1,.75,.4),.40) if ng else None; led(c,540,y,720,300,lambda k:adv(k,720,300,T,0 if inst and T<a+1.6 else (1 if not ng else 3) if T<d else ledad(T,d,[2,4,3],.9)),0 if inst and T<a+1.35 else 1,px=8 if 0 else 6)
    if inst: pup(c,170,1500,.9,T,TECH,rh=(120,-440+16*math.sin(T*9)),expr="ok"); pup(c,910,1500,.9,T,dict(TECH,skin=SK2),face=-1,rh=(120,-440+16*math.cos(T*9)),expr="glad"); word(c,"WE BUILD. WE INSTALL.",540,280,130,WHITE,P(T,a+.1),back=NAVY)
    else:
        if T<d: word(c,"MORNING" if not ng else "NIGHT",540,280,190,WHITE,P(T,b if not ng else X(23,.56)),back=(.90,.50,.12) if not ng else MAROON)
        else: word(c,"CHANGE IT FROM ANYWHERE",540,280,130,WHITE,P(T,d),back=NAVY)
        pup(c,220,1800,.95,T,OWNER,rh=(110,-360),expr="glad",held=lambda c:(cut(c,rbox(-32,-90,64,116,10),INK,d=5),cut(c,box(-25,-80,50,92),(.3,.9,.6) if int(T/.9)%2 else MUST,d=0))); [person(c,640+i*250,1810,.86,T,i,face=-1,expr="glad") for i in range(2)]
def S24(c,T):
    a,b,d=X(24,.30),X(24,.40),X(24,.63)
    if T<b: rays(c,(.80,.80,.76),(.85,.85,.81),T); word(c,"SALES x2 ?",540,820,280,INK,P(T,X(24,.06)),back=MUST); cross(c,540,820,230,P(T,X(24,.24))); word(c,"WE DON'T PROMISE THAT",540,360,130,WHITE,P(T,X(24,.24)),back=NAVY); pup(c,540,1800,1.05,T,dict(MAN,top=WHITE,tie=TEAL,bot=NAVY,skin=SK2),expr="ok",talk=1,rh=(130,-400)); return
    cut(c,box(-60,-60,1200,1000),(.95,.80,.45),d=0); pup(c,220,860,.88,T,OWNER,expr="glad",rh=(120,-420)); word(c,"YOU",730,330,170,INK,P(T,b)); word(c,"GOOD PRODUCT",730,540,100,WHITE,P(T,b+.15),back=RED,maxw=560); word(c,"GOOD SERVICE",730,700,100,WHITE,P(T,X(24,.50)),back=RED,maxw=560); y=920
    c.save(); c.translate(0,y); cut(c,box(-60,0,1200,1200),TEAL,d=18); word(c,"US",300 if T>d else 540,170 if T>d else 480,170 if T>d else 300,WHITE,P(T,b+.3) if T<d else 1);
    if T>d: word(c,"WE GET YOU SEEN",360,370,120,INK,P(T,d+.1),back=MUST,maxw=620); led(c,360,640,600,300,lambda k:adv(k,600,300,T,ledad(T,d,[2,3,4],1.0)),1,px=6); pup(c,880,900,.95,T,TECH,face=-1,expr="glad",rh=(120,-420))
    c.restore()
def S25(c,T):
    a,b=X(25,.38),X(25,.56)
    if T<a: DAY(c); shop(c,560,1380,.95,"MY SHOP",(.93,.80,.58),TEAL); fl=max(0,1-(T-X(25,.24))*5) if T>X(25,.24) else 0; c.save(); c.translate(540,1060); cut(c,rbox(-330,-560,660,1040,50),INK,d=20) if 0 else None; c.restore(); [strip(c,p,q,16,WHITE,5) for p,q in(((180,560),(300,560)),((180,560),(180,680)),((900,560),(780,560)),((900,560),(900,680)),((180,1440),(300,1440)),((180,1440),(180,1320)),((900,1440),(780,1440)),((900,1440),(900,1320)))]; pup(c,240,1840,1.0,T,OWNER,rh=(130,-420),held=lambda c:cut(c,rbox(-60,-44,120,72,10),INK,d=5)); word(c,"TAKE A PHOTO",540,300,180,WHITE,P(T,s(25)+.1),back=RED); fl and (rgba(c,(1,1,1),fl*.9),c.paint()); return
    rays(c,(.28,.62,.44),(.32,.67,.48),T); cut(c,rbox(190,380,700,1240,70),INK,d=22); cut(c,box(224,470,632,1060),(.90,.93,.86),d=0); cut(c,box(224,470,632,120),(.07,.45,.36),d=5); flat(c,"TownLight Media",540,530,62,WHITE); k=P(T,a+.15); c.save(); c.translate(640,840); c.scale(max(.02,k),max(.02,k)); cut(c,rbox(-190,-200,380,400,24),(.80,.95,.72),d=8); cut(c,box(-164,-174,328,320),SKY,d=0); shop(c,0,140,.42,"MY SHOP",(.93,.80,.58),TEAL); c.restore(); word(c,"WHATSAPP US",540,240,170,WHITE,P(T,a),back=NAVY)
    if T>b: k=P(T,b); c.save(); c.translate(440,1290); c.scale(max(.02,k),max(.02,k)); cut(c,rbox(-190,-200,380,400,24),WHITE,d=8); led(c,0,-40,320,200,lambda q:adv(q,320,200,T,ledad(T,b,[2,3,4],1.0)),1,px=4,d=5); flat(c,"THIS ONE FITS!",0,130,50,INK); c.restore()
def S26(c,T):
    NIGHT(c); glow(c,540,850,1050,(1,.6,.4),.45); 
    def f(k): rgba(k,(.03,.03,.10)); k.paint(); [ (rgba(k,(.95,.10,.12) if j%2 else (1,1,1)),k.rectangle(((j*80+T*160)%1120)-80,0,80,26),k.fill(),k.rectangle(((j*80-T*160)%1120)-80,694,80,26),rgba(k,(.95,.10,.12) if j%2 else (1,1,1)),k.fill()) for j in range(14)]; n=[X(26,.02),X(26,.34),X(26,.70)]; flat(k,"CALL / WHATSAPP",480,130,110,(.40,1,.65),maxw=800); T>n[0] and flat(k,"070",480,280,165,(1,.90,.20)); T>n[1] and flat(k,"3333",480,440,165,(1,1,1)); T>n[2] and flat(k,"050",480,600,165,(1,.90,.20))
    led(c,540,850,960,720,f,1,frame=(.16,.18,.28)); [cut(c,box(x,1220,40,300),(.30,.32,.42),d=6) for x in(300,740)]; [person(c,130+i*270,1810,.80,T,i+1,face=1 if i<2 else -1,expr="glad",rh=(120,-440)) for i in range(4)]
def S27(c,T):
    a=s(27); rays(c,CREAM,(.93,.87,.76),T,y=800); cut(c,rbox(90,360,900,820,50),WHITE,d=22); k=P(T,a+.05,.4); k>.02 and logo(c,540,770,760*k); T>X(27,1.0)+.1 and word(c,"070 3333 050",540,1340,150,WHITE,P(T,X(27,1.0)+.1),back=MAROON); T>X(27,1.0)+.35 and word(c,"070 3333 548",540,1530,120,WHITE,P(T,X(27,1.0)+.35),back=TEAL); [pole(c,x,1880,.55,T*.9,.6) for x in(90,990)]
def THUMB(c):
    setT(1); rays(c,NAVY,lt(NAVY,.10),0); pole(c,540,1500,1.28,.35,0); word(c,"WHY IS IT RED?",540,410,230,WHITE,1,back=RED); word(c,"THE SECRET OUTSIDE EVERY SALON",540,1590,90,INK,1,back=MUST); pup(c,180,1500,.86,1,OWNER,rh=(125,-430),expr="wow"); pup(c,905,1500,.86,1,WOMAN,face=-1,rh=(125,-430),expr="wow"); tex(c)
FN=[globals()[f"S{i}"] for i in range(28)]
CUTS=[0.0]+[round((s(i)-.10)*30)/30 for i in range(1,28)]+[round((L[28]+3.6)*30)/30]; END=CUTS[-1]; SL=.36
def frame(c,T0):
    T=T0 if T0>=CUTS[22] and T0<CUTS[24] or T0>=CUTS[26] and T0<CUTS[27] else math.floor(T0*15+1e-6)/15
    i=max(k for k in range(28) if CUTS[k]<=T0+1e-6); T=max(T,CUTS[i]); setT(T); t=T-CUTS[i]
    def d(k): c.save(); FN[k](c,T); c.restore()
    if i and t<SL:
        d(i-1); q=eout((t+.03)/SL); m=i%4; ox,oy=[(1100*(1-q),0),(0,1960*(1-q)),(-1100*(1-q),0),(0,-1960*(1-q))][m]; c.save(); c.translate(ox,oy)
        for w,a in((60,.05),(34,.08),(14,.12)): rgba(c,(.08,.04,.08),a); c.rectangle(-w,-w,W+2*w,H+2*w); c.fill()
        c.rectangle(0,0,W,H); c.clip(); d(i); c.restore()
    else: d(i)
    tex(c)

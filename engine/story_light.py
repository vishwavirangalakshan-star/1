"""The first traffic light (London 1868). Cut-paper world. Original drawings; TLM's own logo."""
from reel7 import *
K=Kit(__file__,[2,5,5,5,7,4,5,1,6,4,3,7,5,2,3,3]); X=K.X; H_=K.head
KN=dict(skin=SK3,top=(.24,.22,.28),bot=(.38,.36,.40),hair=(.35,.24,.17),mus=1,tie=RED); PC=dict(skin=SK3,top=(.13,.18,.34),bot=(.11,.15,.28),hair=(.30,.20,.14),mus=1,btn=BRASS); GT=dict(skin=SK3,top=(.42,.30,.26),bot=(.30,.28,.32),hair=(.40,.28,.18)); LD=dict(skin=SK3,top=(.52,.30,.44),bot=(.42,.24,.38),skirt=1,hs="bun",hair=(.45,.28,.17))
GRN=(.25,.72,.38)
def helm(c,x,y,k): c.save(); c.translate(x,y); c.scale(k,k); cut(c,[(-80,0),(-70,-70),(-30,-120),(30,-120),(70,-70),(82,0)],(.11,.15,.30),True,6); cut(c,box(-92,-10,184,18),(.08,.11,.24),d=3); dot(c,0,-50,16,BRASS); c.restore()
def cop(c,x,y,k,T,f=1,**kw): pup(c,x,y,k,T,PC,face=f,**kw); helm(c,x+2*f*k,y-588*k-(-478+478)*k,k*.98)
def lond(c,ng=0):
    sheet(c,(.10,.12,.24) if ng else (.80,.80,.74)); cl=(.17,.18,.30) if ng else (.66,.62,.52); w=(.80,.66,.34) if ng else (.44,.42,.40)
    cut(c,box(120,560,150,900),cl,d=9); cut(c,[(110,560),(280,560),(195,380)],dk(cl,.8),d=8); cut(c,ell(195,680,56,56,18),CREAM,True,5); line(c,[(195,680),(195,640)],7); line(c,[(195,680),(222,694)],7)
    cut(c,box(270,860,900,640),cl,d=9); [cut(c,[(300+i*130,860),(330+i*130,860),(315+i*130,760)],dk(cl,.85),d=4) for i in range(7)]; [cut(c,box(310+i*110,940+j*170,54,110),w,d=2) for i in range(7) for j in range(3)]
    cut(c,box(-60,GY,1200,600),(.22,.22,.30) if ng else (.56,.53,.48),d=14); [cut(c,ell((i*151)%1080,GY+60+(i%6)*70,46,16,10),(.27,.27,.35) if ng else (.51,.48,.43),True,1) for i in range(26)]
DAYL,NIGL=cached(lambda c:lond(c)),cached(lambda c:lond(c,1))
def horse(c,x,y,k,T,f=1,col=(.45,.28,.18),go=1):
    c.save(); c.translate(x,y); c.scale(k*f,k); w=T*9*go
    [strip(c,(px,-130),(px+34*math.sin(w+q)*go,-8),24,dk(col,.85),4) for px,q in((-90,0),(-60,2.5),(80,1.2),(110,3.8))]; cut(c,[(-130,-210),(-60,-232),(90,-226),(134,-190),(120,-110),(-110,-110)],col,True,8); cut(c,[(80,-200),(130,-320),(170,-330),(230,-268),(214,-240),(168,-262),(140,-150)],col,True,7); cut(c,[(86,-214),(122,-330),(146,-340),(120,-200)],(.18,.12,.10),True,3); strip(c,(-128,-196),(-170+10*math.sin(T*6),-100),18,(.18,.12,.10),3); dot(c,184,-290,6); c.restore()
def cart_(c,x,y,k,T,f=1,col=MAROON,go=1):
    horse(c,x+f*330*k,y,k,T,f,go=go); c.save(); c.translate(x,y); c.scale(k*f,k); strip(c,(120,-150),(280,-170),12,KRAFT,4); cut(c,[(-150,-290),(120,-290),(140,-110),(-150,-110)],col,False,10); cut(c,[(-170,-290),(130,-290),(110,-340),(-150,-340)],dk(col,.75),False,6); cut(c,box(-110,-262,90,80),(.90,.88,.76),d=3); u=T*4*go
    for q in(-90,80): cut(c,ell(q,-68,68,68,18),(.32,.22,.16),True,5); dot(c,q,-68,50,col); [line(c,[(q,-68),(q+58*math.cos(u+i*math.tau/6),-68+58*math.sin(u+i*math.tau/6))],7,(.32,.22,.16)) for i in range(6)]
    c.restore()
def sig(c,x,y,k,T,arm=1.0,lamp=0,hurt=0):
    """1868 pillar: two arms (arm 1 = out, 0 = down) and a gas lamp 'r'/'g'"""
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k,k); iron=(.20,.30,.26); cut(c,box(-70,-60,140,60),iron,d=8); cut(c,[(-34,-60),(34,-60),(24,-640),(-24,-640)],lt(iron,.10),d=9); [cut(c,box(-44,-200-i*170,88,22),BRASS,d=4) for i in range(3)]
    for g in(-1,1): u=(1-arm)*1.25; strip(c,(g*16,-560),(g*(16+230*math.cos(u)),-560+230*math.sin(u)),44,RED,7)
    cut(c,box(-58,-790,116,150),iron,d=8); cut(c,[(-76,-790),(76,-790),(0,-880)],iron,d=7); L_={'r':RED,'g':GRN}.get(lamp,(.55,.55,.50)); lamp and glow(c,0,-715,330,L_,.75); dot(c,0,-715,44,L_ if not lamp else lt(L_,.25)); c.restore()
def tl(c,x,y,k,on=0,T=0):
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k,k); cut(c,box(-22,-60,44,560),(.34,.35,.40),d=8); cut(c,rbox(-120,-560,240,520,50),(.15,.16,.20),d=14)
    for i,cl in enumerate((RED,MUST,GRN)): on==i and glow(c,0,-470+i*165,300,cl,.7); dot(c,0,-470+i*165,64,lt(cl,.12) if on==i else dk(cl,.38))
    c.restore()
def boom(c,x,y,k): k>.01 and [cut(c,[(x+(r_*k if j%2 else r_*.55*k)*math.cos(j*math.pi/11+q),y+(r_*k if j%2 else r_*.55*k)*math.sin(j*math.pi/11+q)) for j in range(22)],cl,False,8) for r_,cl,q in((430,RED,0),(310,MUST,.1),(180,WHITE,.2))]
def S0(c,T):
    a=X(0,1); b=a+1.0; DAYL(c)
    if T<b: sig(c,540,1640,1.35,T,1,'r'); H_(c,"THE FIRST",T,X(0)+.1,280,170,NAVY); H_(c,"TRAFFIC LIGHT",T,X(0)+.6,450,170,RED); T>a and word(c,"LESS THAN A MONTH...",540,1720,150,INK,P(T,a),back=MUST)
    else: boom(c,540+8*math.sin(T*40),1010,1.35*P(T,b)); word(c,"BOOM!",540,1010,300,WHITE,P(T,b),back=INK,rot=-.05); H_(c,"IT EXPLODED",T,b+.2,300,190,NAVY)
def S1(c,T):
    a,b,d,e=[X(1,k) for k in(1,2,3,4)]
    if T<a: rays(c,MUST,lt(MUST,.2),T); tl(c,540,1240,1.4,int(T*2)%3); H_(c,"THE IDEA LIVED ON",T,X(1),290,150,NAVY)
    elif T<d: st=T>b; DAY(c); tl(c,900,1180,.9,0); q=min(1,(T-a)/(b-a+.2)); car(c,-250+680*eout(q),1740,1.25,TEAL,T*6*(1-q)); H_(c,"RED LIGHT?",T,a,280,190,RED); H_(c,"YOU STOP",T,b,470,190,NAVY)
    else: NIGHT(c); glow(c,540,900,900,(1,.8,.4),.5); shop(c,540,GY,1.35,"YOUR SHOP",(.93,.80,.58),RED); H_(c,"THAT POWER",T,d,270,180,MUST); H_(c,"FOR YOUR SHOP",T,e,450,160,RED); [pup(c,170+i*740,1800,1.0,T,[MAN,WOMAN][i],face=1-2*i,expr="wow",tilt=-.15) for i in range(2)]
def S2(c,T):
    a,b,d,e=[X(2,k) for k in(1,2,3,4)]
    if T<b: rays(c,(.36,.30,.34),(.41,.35,.39),T); word(c,"1868",540,780,480,MUST,P(T,X(2))); word(c,"LONDON",540,1150,240,WHITE,P(T,a),back=RED); return
    if T<d: rays(c,(.72,.80,.80),(.78,.85,.84),T); car(c,540,1200,1.9,TEAL); cross(c,540,1010,300,P(T,b+.2)); H_(c,"NO CARS YET",T,b,300,190,NAVY); return
    DAYL(c); v=(T-d)*70; [cart_(c,((i*520+v*(1+.2*i))%1900)-400,1560+i*150,.80+.1*i,T,1 if 1 else -1,[MAROON,TEAL,NAVY][i],1) for i in range(3)]; H_(c,"FULL STREETS",T,d,280,190,RED); H_(c,"HORSE CARTS",T,e,470,170,MUST)
def train(c,x,y,k,T): c.save(); c.translate(x,y); c.scale(k,k); cut(c,box(-300,-190,330,130),TEAL,d=9); cut(c,ell(40,-125,70,70,16),dk(TEAL,.8),True,5); cut(c,box(-300,-330,150,160),RED,d=8); cut(c,box(-270,-300,90,70),(.90,.88,.76),d=2); cut(c,box(-20,-270,50,90),INK,d=5); [cut(c,ell(10-i*70-20*math.sin(T*3+i),-320-i*56,34+i*12,28+i*9,12),WHITE,True,5) for i in range(3)]; [ (dot(c,q,-40,44,INK),dot(c,q,-40,20,BRASS)) for q in(-240,-130,-20)]; c.restore()
def S3(c,T):
    a,b,d,e=[X(3,k) for k in(1,2,3,4)]
    if T<b: rays(c,(.96,.86,.62),(.98,.91,.73),T); pup(c,540,1760,1.65,T,KN,expr="glad",rh=(120,-420),talk=1); H_(c,"J. P. KNIGHT",T,X(3),290,190,NAVY); H_(c,"RAILWAY MANAGER",T,a,480,150,RED)
    elif T<e: sheet(c,SKY); cloud(c,260,500,1.1); cut(c,[(-60,1180),(400,1080),(1140,1200),(1140,2000),(-60,2000)],GREEN,True,12); cut(c,box(-60,1500,1200,70),(.45,.38,.32),d=7); [cut(c,box(i*120-20,1490,60,90),(.36,.26,.20),d=2) for i in range(10)]; line(c,[(-20,1500),(1100,1500)],12,GREY); train(c,300+120*(T-b),1500,1.35,T); sig(c,900,1500,.95,T,.5+.5*math.sin(T*2)); H_(c,"TRAINS HAVE",T,b,280,170,NAVY); H_(c,"SIGNALS",T,d+.3,460,200,RED)
    else: DAYL(c); sig(c,540,1660,1.25*P(T,e),T,1); [cart_(c,250+i*10,1700+i*140,.0,T) for i in range(0)]; pup(c,190,1800,1.05,T,KN,expr="glad",rh=(130,-430)); H_(c,"WHY NOT ROADS?",T,e,290,170,RED)
def S4(c,T):
    a,b,d,e,g,h=[X(4,k) for k in range(1,7)]
    if T<b: DAYL(c); q=eout(seg(T,a,a+.6)); T>a and sig(c,540,1650+900*(1-q),1.35,T,1); T>a+.8 and strip(c,(880,1650),(880,470),12,INK,4); H_(c,"AT PARLIAMENT",T,X(4),270,160,NAVY); H_(c,"A TALL PILLAR",T,a,450,170,RED)
    elif T<e: DAYL(c); sig(c,540,1650,1.35,T,.5+.5*math.sin((T-b)*4)); H_(c,"BY DAY",T,b,270,190,MUST); H_(c,"MOVING ARMS",T,d-.2,450,170,RED)
    else: NIGL(c); sig(c,540,1650,1.35,T,1 if int((T-e)*1.2)%2==0 else 0,'r' if int((T-e)*1.2)%2==0 else 'g'); H_(c,"BY NIGHT",T,e,250,180,NAVY); T<h and H_(c,"GAS LAMPS",T,g,430,170,MUST); T>h and (word(c,"RED",250,1000,210,WHITE,P(T,h),back=RED,maxw=330),word(c,"GREEN",820,1000,190,WHITE,P(T,h+.35),back=GRN,maxw=340))
def S5(c,T):
    a,b,d=X(5,1),X(5,2),X(5,3); DAYL(c); up=1 if T>d-.2 else (.5+.5*math.sin((T-a)*5) if T>a else 1)
    go=T<d; [cart_(c,(180 if i else 120)+(0 if not go else -300+((T-X(5))*140)%500),1690+i*150,.74,T,1,[TEAL,MAROON][i],1 if go else 0) for i in range(2)]; sig(c,660,1620,1.2,T,up); cop(c,900,1660,1.1,T,-1,rh=(130,-300-60*up),expr="glad" if T>b else "ok")
    if T<b: H_(c,"A POLICEMAN",T,X(5),270,180,NAVY); H_(c,"MOVED IT BY HAND",T,a,450,150,MUST)
    else: H_(c,"IT WORKED!",T,b,270,200,GREEN); H_(c,"CARTS STOPPED",T,d,470,170,RED)
def S6(c,T):
    a,b,d,e=[X(6,k) for k in(1,2,3,4)]; NIGL(c)
    if T<b: sig(c,540,1650,1.35,T,1,'r'); T>a and [cut(c,ell(540+60*math.sin(T*2+i*2)+(i-2)*26,1600-((T*90+i*60)%300),30+i*4,24+i*3,12),(.60,.70,.40),True,3) for i in range(5)]; H_(c,"JANUARY 2",T,X(6),270,190,NAVY); H_(c,"A GAS LEAK",T,a,460,180,MUST)
    elif T<d: boom(c,540+10*math.sin(T*40),1010,1.5*P(T,b)); word(c,"BOOM!",540,1010,320,WHITE,P(T,b),back=INK,rot=-.05)
    elif T<e: sig(c,300,1650,.9,T,0); [cut(c,ell(300+40*math.sin(T*2+i),900-i*90,50+i*16,40+i*12,12),(.45,.45,.50),True,4) for i in range(4)]; cop(c,760,1700,1.3,T,-1,expr="sad"); [strip(c,(690,1180),(770,1160),26,WHITE,3)]; H_(c,"POLICEMAN HURT",T,d,280,160,RED)
    else: sig(c,540,1650,1.1,T,0); cross(c,540,1150,330,P(T,e+.2)); H_(c,"PROJECT STOPPED",T,e,280,160,NAVY)
def S7(c,T): q=seg(T,X(7),K.L[8]-.35); rays(c,(.24,.27,.42),(.28,.31,.47),T); y=int(1869+q*45); cut(c,box(230,640,620,640),CREAM,d=20); cut(c,box(230,640,620,150),TEAL,d=4); flat(c,str(y),540,1050,330,INK); H_(c,"45 YEARS LATER",T,X(7),300,180,RED)
def S8(c,T):
    a,b,d,e,g=[X(8,k) for k in range(1,6)]
    if T<b: rays(c,NAVY,lt(NAVY,.08),T); word(c,"1914",540,780,480,MUST,P(T,X(8))); word(c,"CLEVELAND, USA",540,1130,200,WHITE,P(T,a),back=RED)
    elif T<g: rays(c,(.96,.86,.62),(.98,.91,.73),T); tl2(c,540,1300,1.6*P(T,b),int(T*1.6)%2); H_(c,"ELECTRIC LIGHT",T,b,270,170,NAVY) if T<d else (H_(c,"NO GAS",T,d,270,190,RED),H_(c,"ONLY LIGHT",T,e,460,180,MUST))
    else: rays(c,TEAL,lt(TEAL,.1),T); cut(c,ell(540,1180,360,360,26),(.30,.60,.74),True,16); [cut(c,ell(540+x,1180+y,rx,ry,12),(.62,.74,.44),True,3) for x,y,rx,ry in((-150,-120,120,90),(110,-60,130,150),(-90,130,90,120),(200,190,70,50))]; [tl(c,540+450*math.cos(u),1180+430*math.sin(u),.34,(int(T*2)+i)%3) for i,u in enumerate([i*math.tau/6+.3 for i in range(6)])]; H_(c,"THEN THE WORLD",T,g,290,170,RED)
def tl2(c,x,y,k,on):
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k,k); cut(c,box(-18,-60,36,400),(.34,.35,.40),d=8); cut(c,rbox(-110,-420,220,370,40),(.16,.28,.24),d=14); [ (on==i and glow(c,0,-325+i*170,280,cl,.7),dot(c,0,-325+i*170,66,lt(cl,.12) if on==i else dk(cl,.38))) for i,cl in enumerate((RED,GRN))]; c.restore()
def S9(c,T):
    a,b,d=X(9,1),X(9,2),X(9,3)
    if T<a: rays(c,RED,lt(RED,.1),T); word(c,"THINK",540,900,440,WHITE,P(T,X(9))); return
    NIGHT(c); tl(c,540,1160,1.5,0); H_(c,"NO WORDS",T,a,230,170,NAVY) if T<b else H_(c,"LIGHT + COLOUR",T,b,230,160,MUST); T>d and [car(c,250+i*580,1800,1.0,[TEAL,MUST][i],0,1-2*i) for i in range(2)]; T>d and word(c,"STOPS PEOPLE",540,1560,210,WHITE,P(T,d),back=RED)
def S10(c,T):
    a,b=X(10,1),X(10,2); NIGHT(c); shop(c,540,GY,1.35,"",(.17,.17,.26),(.20,.22,.32),brd=0); board(c,540,800,640,200,"YOUR SHOP",(.15,.17,.27),(.30,.32,.42)); rgba(c,(.03,.04,.12),.42); c.rectangle(0,620,1080,900); c.fill()
    v=(T-X(10))*(210 if T>b else 120); [pup(c,((i*330+v)%1500)-150,1800+(i%2)*50,.95,T,[MAN,WOMAN,OLDM,GIRL][i],walk=1,expr="ok",ph=i,look=.7) for i in range(4)]
    H_(c,"YOUR SHOP TONIGHT",T,X(10),270,150,NAVY); T<b and H_(c,"NO LIGHT?",T,a,440,190,MUST); H_(c,"NOBODY STOPS",T,b,440,180,RED)
def S11(c,T):
    a,b,b1,d,d1,d2=[X(11,k) for k in range(1,7)]
    if T<b: NIGHT(c); on=T>a+.3; on and glow(c,560,850,800,(1,.8,.4),.55); shop(c,560,GY,1.3,"SHOP",(.93,.80,.58) if on else (.24,.24,.34),RED if on else (.22,.20,.30)); K.three(c,1,X(11),T); K.lab(c,"LIGHT YOUR BOARD",T,a,RED); pup(c,170,1800,1.0,T,OWNER,expr="glad",rh=(130,-440))
    elif T<d: rays(c,(.36,.60,.62),(.42,.66,.66),T); K.three(c,2,b,T); K.lab(c,"ONLY 2 COLOURS",T,b1); board(c,540,820,800,330,"SALE",RED if int((T-b)*1.1)%2==0 else NAVY,(1,.88,.25) if int((T-b)*1.1)%2==0 else WHITE); [cut(c,ell(410+i*260,1180,90,90,18),cl,True,10) for i,cl in enumerate(((RED,MUST) if int((T-b)*1.1)%2==0 else (NAVY,WHITE)))]; pup(c,540,1880,.95,T,OWNER,expr="glad",rh=(120,-440))
    else: DAY(c); K.three(c,3,d,T); K.lab(c,"SAY ONE THING",T,d1); board(c,540,820,860,360,"HOT LUNCH" ,TEAL); [cut(c,box(x-16,1000,32,500),(.40,.36,.34),d=5) for x in(260,820)]; T>d2 and (car(c,((T-d2)*430)%1700-300,1790,1.15,RED,T*7),word(c,"READ IT ON THE MOVE",540,1230,130,INK,P(T,d2),back=MUST))
def scr(k,w,h,T): j=int(T*1.1)%2; sun(k,w,h,T,[(.70,.03,.05),(.02,.30,.16)][j],[(.88,.10,.10),(.04,.42,.22)][j]); flat(k,["STOP HERE","OPEN NOW"][j],w*.5,h*.5,h*.50,[(1,1,1),(1,.9,.2)][j],maxw=w*.88)
def S12(c,T):
    if K.tlm(c,T,12,2,scr): return
    NIGHT(c); shop(c,540,GY,1.3,"",(.42,.38,.46),TEAL,brd=0); glow(c,540,800,880,(1,.4,.3),.42); led(c,540,800,860,440,lambda k:scr(k,860,440,T),1,px=6); [pup(c,130+j*270,1800,.88,T,[MAN,WOMAN,OLDM,GIRL][j],face=1 if j<2 else -1,expr="wow",tilt=-.2,ph=j) for j in range(4)]; H_(c,"STOP PEOPLE",T,X(12),240,170,RED); H_(c,"WITH LIGHT",T,X(12)+.7,410,160,MUST); 
def THUMB(c):
    setT(1); rays(c,(.10,.12,.24),(.14,.16,.30),0); word(c,"THE FIRST ONE",540,310,180,WHITE,1,back=NAVY); boom(c,540,1060,.86); tl(c,540,1250,.86,0); word(c,"EXPLODED",540,535,220,WHITE,1,back=RED); cop(c,180,1560,.72,1,1,expr="wow"); cop(c,900,1560,.72,1,-1,expr="wow"); word(c,"WHY RED STILL STOPS YOU",540,1625,90,INK,1,back=MUST); tex(c)
def cues(E): E+=[(X(0,1)+1.0,"boom",.9,None),(X(6,2),"boom",1.0,None),(X(1,2),"ding",.45,1320),(X(5,2),"clap",.4,None),(X(4,1)+.1,"thump",.8,None),(X(11,1)+.3,"ding",.5,1760)]+[(X(7)+i*.25,"tick",1.0,None) for i in range(8)]
K.wipe=3; K.key=-4; K.bpm=96; K.tune=1; K.dark=[(6,0,8)]; K.hits=[(0,1),(2,0),(4,1),(6,2),(8,0),(9,3)]; K.run(globals()); frame=K.frame

"""The first neon sign (Paris 1910-12). Cut-paper world. Original drawings; TLM's own logo."""
from reel7 import *
K=Kit(__file__,[4,2,6,3,5,2,4,4,5,3,3,6,8,5,2,3,3]); X=K.X; H_=K.head
NR=(1.0,.30,.20); NB=(.35,.75,1.0); NG=(.40,1.0,.60); NP_=(1.0,.40,.75); DARKB=(.09,.08,.17)
CL=dict(skin=SK3,top=(.26,.26,.36),bot=(.22,.22,.28),hair=(.24,.18,.15),mus=1,beard=0,tie=RED,gl=1); FQ=dict(skin=SK3,top=(.50,.34,.26),bot=(.32,.28,.28),hair=(.50,.34,.20),tie=MUST); PA=[dict(skin=SK3,top=(.36,.46,.60),bot=(.26,.28,.34),hair=(.28,.20,.15),mus=1),dict(skin=SK3,top=PINK,bot=MAROON,skirt=1,hs="bun",hair=(.40,.25,.16)),dict(skin=SK3,top=(.50,.56,.40),bot=(.32,.30,.32),hs="bald",hair=GREY,mus=1)]
def neo(c,t,x,y,z,col=NR,on=1.0,maxw=900):
    """glowing tube lettering"""
    if on<=.02: on=.02
    c.select_font_face("Anton"); c.set_font_size(z); tw=c.text_extents(t)[4]+len(t)*z*.05; z*=min(1,maxw/tw); c.set_font_size(z); sp=z*.05; ws=[c.text_extents(q)[4]+sp for q in t]; px=x-sum(ws)/2; e=c.text_extents(t); y0=y-e[1]-e[3]/2; c.save(); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for q,w in zip(t,ws): c.move_to(px+sp/2,y0); c.text_path(q); px+=w
    pt=c.copy_path(); c.new_path()
    for lw,a,cl in((.30,.10,col),(.19,.16,col),(.11,.35,col),(.055,1,lt(col,.25)),(.020,1,lt(col,.85))): c.append_path(pt); c.set_line_width(z*lw); rgba(c,cl,a*on if lw>.06 else (a*on+(1-on)*.5)); c.stroke()
    c.restore()
def tube(c,x0,x1,y,w,col,on,a=0): 
    if on>.02: glow(c,(x0+x1)/2,y,(x1-x0)*.62,col,.40*on)
    line(c,[(x0,y),(x1,y)],w,(.62,.66,.72),.45); on>.02 and [line(c,[(x0+w*.3,y),(x1-w*.3,y)],w*q,cl,al*on) for q,cl,al in((.95,col,.55),(.55,lt(col,.35),1),(.22,lt(col,.9),1))]; [cut(c,rbox(x-w*.7,y-w*.7,w*1.4,w*1.4,8),INK,d=5) for x in(x0,x1)]
def paris(c,ng=1):
    sheet(c,(.10,.09,.20) if ng else (.80,.84,.88)); ng and [dot(c,(i*337)%1080,60+(i*211)%700,2.5+i%3,CREAM,.8) for i in range(46)]; t=(.20,.18,.32) if ng else (.56,.54,.56)
    cut(c,[(500,380),(520,380),(560,900),(660,1330),(590,1330),(510,1100),(430,1330),(360,1330),(460,900)],t,False,9); [cut(c,box(510-w/2,y,w,26),dk(t,.8),d=3) for w,y in((120,880),(200,1090),(30,560))]
    for i,(x,w,h) in enumerate(((-60,250,620),(170,190,520),(700,200,560),(880,260,660))): cl=(.17,.15,.28) if ng else [(.90,.86,.76),(.86,.80,.70)][i%2]; cut(c,box(x,1400-h,w,h),cl,d=9); cut(c,[(x-10,1400-h),(x+w+10,1400-h),(x+w-26,1400-h-90),(x+26,1400-h-90)],(.13,.13,.24) if ng else (.46,.50,.58),d=6); [[cut(c,box(x+26+j*(w-40)/2,1400-h+40+k*150,56,90),(.80,.62,.30) if ng and (j+k+i)%2 else ((.22,.20,.34) if ng else (.60,.68,.74)),d=2) for j in range(2)] for k in range(3)]
    cut(c,box(-60,1400,1200,800),(.19,.18,.27) if ng else (.62,.59,.56),d=14)
PN,PD=cached(lambda c:paris(c)),cached(lambda c:paris(c,0))
def sal(c,x,y,k,on=1,T=0):
    if k<=.01: return
    on and glow(c,x,y-540*k,620*k,NR,.5); shop(c,x,y,k,"",(.40,.26,.30),MAROON,brd=0); cut(c,box(x-270*k,y-640*k,540*k,190*k),(.10,.07,.13),d=10); neo(c,"COIFFEUR",x,y-545*k,130*k,NR,on,480*k); pole(c,x-245*k,y-20,.32*k,T*.5,cols=(RED,(.25,.40,.72)))
def S0(c,T):
    a,b,d=X(0,1),X(0,2),X(0,3)
    if T<b: sheet(c,DARKB); f=1 if T>X(0)+.35 or int(T*18)%2 else .15; neo(c,"OPEN",540,900,430,NR,f); neo(c,"24 HOURS",540,1290,190,NB,f*(T>X(0)+.7)); H_(c,"NEON SIGNS",T,X(0)+.2,280,180,NAVY) if T<a else (H_(c,"WHO BOUGHT",T,a,260,170,RED),H_(c,"THE FIRST ONE?",T,a+.5,430,170,MUST))
    elif T<d: rays(c,(.50,.58,.62),(.55,.63,.67),T); [bld(c,140+i*290,1560,240,[700,980,800][i],[TEAL,NAVY,MAROON][i],(.90,.93,.95)) for i in range(3)]; cross(c,540,1080,340,P(T,b+.3)); H_(c,"A BIG COMPANY?",T,b,290,170,NAVY)
    else: PN(c); sal(c,540,1640,1.35*P(T,d),1,T); H_(c,"A SMALL BARBER!",T,d,290,170,RED)
def city(c,T,q):
    sheet(c,(.06,.06,.15)); [dot(c,(i*337)%1080,60+(i*211)%500,2.5+i%3,CREAM,.8) for i in range(30)]
    for i,(x,w,h) in enumerate(((-30,230,820),(215,200,1060),(430,220,760),(665,200,1120),(880,240,880))): cut(c,box(x,1560-h,w,h),[(.13,.12,.25),(.16,.13,.28)][i%2],d=9)
    W_=[("BAR",85,860,NR),("HOTEL",315,660,NB),("CAFE",540,930,NG),("SHOP",765,600,NP_),("CINEMA",975,800,MUST),("OPEN",315,1050,MUST),("MUSIC",765,1020,NR),("TAXI",85,1240,NB),("FOOD",540,1240,NR),("BOOKS",975,1190,NG)]
    for i,(t,x,y,cl) in enumerate(W_): on=1 if q*len(W_)>i else 0; on and (glow(c,x,y,200,cl,.35),neo(c,t,x,y,96,cl,1 if (T*3+i)%7>.4 else .3,170))
    cut(c,box(-60,1560,1200,500),(.15,.14,.24),d=12)
def S1(c,T): a=X(1,1); city(c,T,seg(T,X(1)-.1,a+1.1)); H_(c,"FROM THAT SIGN",T,X(1),250,160,NAVY); H_(c,"NIGHTS CHANGED",T,a,420,160,RED)
def flask(c,x,y,k,T,q=1): c.save(); c.translate(x,y); c.scale(k,k); cut(c,[(-50,-420),(50,-420),(50,-250),(190,60),(-190,60),(-50,-250)],(.84,.92,.95),False,12,.85); cut(c,[(-130,-60),(130,-60),(180,50),(-180,50)],(.42,.72,.86),d=0); [dot(c,-90+((i*53)%180),20-((T*90+i*47)%(90+q*280)),10+i%3*4,WHITE,.8) for i in range(9)]; cut(c,box(-66,-440,132,34),GREY,d=4); c.restore()
def S2(c,T):
    a,b,d,e,g=[X(2,k) for k in range(1,6)]
    if T<a: PD(c); H_(c,"PARIS",T,X(2),260,260,RED); return
    stage(c,(.86,.84,.78),(.46,.38,.34))
    if T<d: pup(c,300,1760,1.4,T,CL,expr="glad",rh=(130,-400),talk=1); deskt(c,790,1480,420,300); flask(c,790,1390,1.0,T); H_(c,"GEORGES CLAUDE",T,a,280,170,NAVY); H_(c,"TURNED AIR TO LIQUID",T,b,460,130,RED)
    else: flask(c,540,1500,1.8,T,2); H_(c,"A LEFTOVER GAS",T,d,280,170,NAVY); T>g and word(c,"NEON",540,740,360,WHITE,P(T,g),back=RED)
def S3(c,T):
    a,b=X(3,1),X(3,2); sheet(c,DARKB); on=0 if T<a else ((.4 if int(T*16)%2 else .05) if T<b else 1); on and glow(c,540,980,900,NR,.45*on); tube(c,130,950,980,110,NR,on); [line(c,[(x,1050),(x,1500),(540,1500)],10,(.45,.45,.52)) for x in(130,950)]; cut(c,rbox(430,1420,220,170,24),INK,d=10); cut(c,[(560,1435),(500,1520),(540,1520),(520,1580),(590,1490),(548,1490)],MUST,d=4)
    if T<b: H_(c,"GAS IN A GLASS TUBE",T,X(3),290,140,NAVY); H_(c,"ADD ELECTRICITY",T,a,450,150,MUST)
    else: H_(c,"RED LIGHT!",T,b,300,220,RED)
def S4(c,T):
    a,b,d,e=[X(4,k) for k in(1,2,3,4)]
    if T<a: rays(c,NAVY,lt(NAVY,.08),T); word(c,"1910",540,900,480,MUST,P(T,X(4))); return
    sheet(c,(.22,.18,.28)); [cut(c,[(i*216-10,1500),(i*216-10,760),(i*216+98,620),(i*216+206,760),(i*216+206,1500)],(.30,.25,.36),False,8) for i in range(5)]; cut(c,box(-60,1500,1200,600),(.30,.24,.24),d=12); on=eout(seg(T,b-.1,b+.4)); tube(c,60,1020,800,64,NR,on); T>d-.05 and tube(c,60,1020,960,64,NR,eout(seg(T,d-.05,d+.3))); car(c,540,1560,1.15,MAROON)
    [pup(c,130+i*270,1850,.92,T,PA[i%3],expr="wow" if T>e else "ok",tilt=-.28 if T>e else 0,ph=i,rh=(110,-440) if T>e and i%2 else (96,-250)) for i in range(4)]
    if T<b: H_(c,"PARIS MOTOR SHOW",T,a,280,150,NAVY)
    elif T<e: H_(c,"12 METRES LONG",T,b,270,170,RED); H_(c,"2 RED TUBES",T,d,450,160,MUST)
    else: H_(c,"PEOPLE AMAZED",T,e,280,180,RED)
def S5(c,T):
    a=X(5,1); q=.55 if T>X(5)+.5 else 0; stage(c,(.88,.84,.76),(.60,.48,.38)); cut(c,box(640,790,300,300),(.55,.72,.80),d=8); [cut(c,box(785,790,14,300),CREAM,d=2),cut(c,box(640,930,300,14),CREAM,d=2)]; deskt(c,320,1420,420,300); pup(c,720,1760,1.3,T,PA[1],face=-1,expr="mad" if T>a else "hm"); q and (rgba(c,NR,.42),c.rectangle(0,0,1080,1920),c.fill()); tube(c,200,880,690,46,NR,1 if q else 0); H_(c,"FOR HOMES?",T,X(5),270,190,NAVY); H_(c,"NOT RIGHT",T,a,460,190,RED)
def S6(c,T):
    a,b,d=X(6,1),X(6,2),X(6,3); rays(c,TAN_,(.98,.92,.76),T)
    if T<b: pup(c,320 if T>a else 540,1760,1.5,T,FQ,expr="wow" if T>a else "ok",rh=(130,-440)); T>a and (glow(c,760,880,420*P(T,a),(1,.85,.4),.6),cut(c,ell(760,880,150*P(T,a),150*P(T,a),18),MUST,True,9),cut(c,box(706,1010,108,86),GREY,d=6)); H_(c,"HIS CO-WORKER",T,X(6),280,180,NAVY); H_(c,"HAD AN IDEA",T,a,470,180,RED)
    else: pup(c,250,1800,1.15,T,FQ,expr="glad",rh=(130,-440),talk=1); pup(c,840,1800,1.15,T,CL,face=-1,expr="glad"); H_(c,"NOT FOR HOMES?",T,b,270,160,NAVY); H_(c,"MAKE SIGNS!",T,d,440,200,RED); T>d and (cut(c,box(150,700,780,330),(.10,.07,.13),d=16),glow(c,540,865,520,NR,.4),neo(c,"SIGNS",540,865,250,NR,1 if T>d+.4 or int(T*18)%2 else .1))
BR=dict(skin=SK3,top=WHITE,bot=(.24,.24,.30),hair=(.26,.18,.13),mus=1,btn=GREY)
TAN_=(.96,.88,.66)
def S7(c,T):
    a,b,d=X(7,1),X(7,2),X(7,3)
    if T<a: rays(c,RED,lt(RED,.1),T); word(c,"1912",540,900,480,WHITE,P(T,X(7))); return
    PN(c)
    if T<d: cut(c,box(160,780,760,360),(.10,.07,.13),d=16); glow(c,540,960,600,NR,.45); neo(c,"FIRST",540,960,270,NR,1); T>a+.6 and word(c,"SOLD!",800,1230,220,WHITE,P(T,a+.6),back=GREEN,rot=-.1,maxw=420); pup(c,240,1800,1.05,T,FQ,expr="glad",rh=(130,-440)); H_(c,"FIRST NEON SIGN",T,a,280,170,NAVY); H_(c,"THE BUYER?",T,b,460,170,MUST)
    else: sal(c,560,1640,1.35,1,T); pup(c,200,1820,1.15,T,BR,expr="glad",rh=(130,-440)); H_(c,"A SMALL BARBER",T,d,270,160,NAVY); H_(c,"IN PARIS",T,d+.6,440,180,RED)
def dealer(c,T,on): cut(c,box(120,900,840,600),(.26,.22,.34),d=14); cut(c,box(180,1130,560,330),(.72,.78,.80) if on else (.40,.42,.50),d=5); car(c,460,1465,.95,MAROON); cut(c,box(790,1130,120,370),(.40,.26,.20),d=5); on and glow(c,540,900,760,(1,.45,.2),.5); [(cut(c,box(170+i*390,740,350,170),(.10,.07,.13),d=10),neo(c,"MOTORS",345+i*390,825,120,(1,.50,.18),on,300)) for i in range(2)]
def S8(c,T):
    a,b,d,e=[X(8,k) for k in(1,2,3,4)]
    if T<a: rays(c,NAVY,lt(NAVY,.08),T); word(c,"1923",540,900,480,MUST,P(T,X(8))); return
    NIGHT(c); dealer(c,T,1 if T>b+.2 else 0)
    if T<d: H_(c,"A CAR SHOP IN L.A.",T,a,270,150,NAVY); H_(c,"2 NEON SIGNS",T,b,440,170,RED)
    elif T<e: [pup(c,110+i*215,1820+(i%2)*40,.98,T,PA[i%3],expr="wow",tilt=-.30,ph=i) for i in range(5)]; H_(c,"PEOPLE STOPPED",T,d,270,170,NAVY); H_(c,"JUST TO LOOK",T,d+.7,450,160,MUST)
    else: [car(c,120+i*330,1700+(i%2)*170,.86,[RED,TEAL,MUST,NAVY,GREEN][i],0,1 if i%2 else -1) for i in range(4)]; H_(c,"ROAD BLOCKED?",T,e,270,180,RED); H_(c,"SO THEY SAY",T,e+.6,450,150,CREAM)
def S9(c,T):
    a,b=X(9,1),X(9,2)
    if T<a: rays(c,RED,lt(RED,.1),T); word(c,"THINK",540,900,440,WHITE,P(T,X(9))); return
    rays(c,TAN_,(.98,.92,.76),T)
    if T<b: car(c,540,1180,1.9,MAROON); cross(c,540,1000,300,P(T,a+.3)); H_(c,"NOT THE CAR",T,a,300,200,NAVY)
    else: cut(c,box(120,760,840,360),(.10,.07,.13),d=18); glow(c,540,940,640,(1,.5,.2),.5); neo(c,"MOTORS",540,940,280,(1,.50,.18),1,740); [pup(c,130+i*205,1800,.95,T,PA[i%3],expr="wow",tilt=-.28,ph=i) for i in range(5)]; H_(c,"THE SIGN!",T,b,300,230,RED)
def S10(c,T):
    a,b=X(10,1),X(10,2); sheet(c,DARKB); glow(c,540,1000,700,NR,.4); d_=["MON","TUE","WED","THU","FRI"][int(max(0,T-X(10))/.55)%5]; neo(c,"OPEN",540,1000,400,NR,1 if (T*2)%5>.2 else .3); word(c,d_,540,1400,170,INK,1,back=CREAM); pup(c,170,1860,.9,T,OWNER,expr="hm",rh=(130,-430)); H_(c,"ONE PROBLEM",T,X(10),280,190,RED); H_(c,"THE WORDS",T,a,470,170,NAVY); H_(c,"CAN'T CHANGE",T,b,640,180,MUST)
def scr(k,w,h,T):
    j=int(T*1.2)%4
    if j==3: sun(k,w,h,T,(.95,.55,.08),(1,.72,.12)); pup(k,w*.30,h*1.5,h/470,T,WOMAN,expr="glad",rh=(110,-430)); flat(k,"HELLO!",w*.70,h*.5,h*.42,(.5,.03,.08),maxw=w*.46)
    else: sun(k,w,h,T,[(.75,.06,.12),(.03,.36,.42),(.10,.14,.40)][j],[(.90,.14,.16),(.06,.47,.52),(.16,.22,.55)][j]); flat(k,["OPEN","50% OFF","NEW TODAY"][j],w*.5+24*math.sin(T*3),h*.5,h*.50,[(1,1,1),(1,.9,.2),(.4,1,.6)][j],maxw=w*.86)
def lets(k,w,h,T): rgba(k,(.03,.03,.10)); k.paint(); [flat(k,q,w*(.14+i*.18),h*.5+20*math.sin(T*5+i),h*.44,[(1,.3,.2),(1,.9,.2),(.4,1,.6),(.4,.8,1),(1,.5,.8)][i]) for i,q in enumerate("ABCDE")]
def pic(k,w,h,T): rgba(k,(.45,.75,.90)); k.paint(); rgba(k,(1,.85,.2)); k.arc(w*.80,h*.28,h*.15,0,math.tau); k.fill(); rgba(k,(.25,.60,.35)); k.move_to(0,h); k.line_to(w*.28,h*.32); k.line_to(w*.52,h*.8); k.line_to(w*.70,h*.5); k.line_to(w,h); k.close_path(); k.fill()
def S11(c,T):
    a,b,d,e,g=[X(11,k) for k in range(1,6)]; NIGHT(c)
    if T<a: neo(c,"OPEN",540,950,330,NR,1-seg(T,X(11)+.6,a)*.8); H_(c,"TODAY, THAT LIGHT",T,X(11),270,150,NAVY); H_(c,"IS NEW",T,X(11)+.7,440,200,RED); return
    f=(lambda k:(rgba(k,(.10,.02,.05)),k.paint(),flat(k,"LED",460,250,330,(1,.9,.2)))) if T<b else (lambda k:lets(k,920,500,T)) if T<d else (lambda k:pic(k,920,500,T)) if T<e else (lambda k:scr(k,920,500,T*(1 if T<g else 2)))
    glow(c,540,950,900,(1,.75,.4),.4); led(c,540,950,920,500,f,1,px=6); [cut(c,box(x,1210,40,290),(.30,.32,.42),d=6) for x in(300,740)]; t=[("LED",a,RED),("LETTERS",b,NAVY),("PICTURES",d,TEAL),("VIDEO",e,MAROON),("CHANGE IN 1 SECOND",g,MUST)]; q=max(j for j in range(5) if T>=t[j][1]-.001 or j==0); H_(c,t[q][0],T,t[q][1],330,220,t[q][2]); [pup(c,130+j*270,1800,.88,T,[MAN,WOMAN,OLDM,GIRL][j],face=1 if j<2 else -1,expr="wow",tilt=-.2,ph=j) for j in range(4)]
def S12(c,T):
    a,a2,b,b1,d,d1,d2=[X(12,k) for k in range(1,8)]; NIGHT(c)
    if T<b: shop(c,640,GY,1.2,"MY SHOP",(.36,.33,.42),(.24,.24,.36)); K.three(c,1,X(12),T); K.lab(c,"GO OUT AT NIGHT",T,a); pup(c,200,1800,1.1,T,OWNER,expr="hm",look=.7); T>a2 and word(c,"LOOK AT YOUR SHOP",540,1650,130,INK,P(T,a2),back=MUST)
    elif T<d: shop(c,540,GY,1.35,"",(.36,.33,.42),(.24,.24,.36),brd=0); board(c,540,800,640,200,"???",(.17,.17,.28),(.34,.35,.45)); K.three(c,2,b,T); K.lab(c,"READ THE NAME?",T,b1,RED); eye(c,540,1330,.62*P(T,b1),0,-.9,T); pup(c,170,1820,1.0,T,OWNER,expr="hm",rh=(60,-460))
    else: shop(c,270,GY,.86,"",(.36,.33,.42),(.24,.24,.36),brd=0); board(c,270,1055,420,130,"YOU",(.17,.17,.28),(.40,.42,.52)); glow(c,820,1050,560,(1,.6,.3),.55); shop(c,820,GY,.86,"",(.93,.80,.58),RED,brd=0); led(c,820,1040,430,200,lambda k:scr(k,430,200,T),1,px=5); K.three(c,3,d,T); K.lab(c,"NEXT DOOR?",T,d1,NAVY); T>d2 and word(c,"WHO GETS SEEN?",540,1640,170,WHITE,P(T,d2),back=RED); 
def S13(c,T):
    if K.tlm(c,T,13,2,scr): return
    rays(c,NAVY,lt(NAVY,.1),T); word(c,"IF NOT YOU...",540,760,220,WHITE,P(T,X(13))); word(c,"WE ARE HERE",540,1060,260,MUST,P(T,X(13,1)),back=RED)
def THUMB(c):
    setT(1); sheet(c,DARKB); glow(c,540,1050,900,NR,.5); word(c,"WHO BOUGHT THE",540,320,170,WHITE,1,back=NAVY); word(c,"FIRST NEON SIGN?",540,500,170,INK,1,back=MUST); cut(c,box(110,690,860,400),(.10,.07,.13),d=18); glow(c,540,890,620,NR,.45); neo(c,"OPEN",540,890,330,NR,1); pup(c,230,1560,.75,1,BR,expr="glad",rh=(130,-440)); pup(c,540,1560,.75,1,PA[1],expr="wow",tilt=-.25); pup(c,850,1560,.75,1,PA[0],face=-1,expr="wow",tilt=-.25); word(c,"NOT A BIG COMPANY",540,1625,100,WHITE,1,back=RED); tex(c)
def cues(E): E+=[(X(3,1),"tick",1.4,None),(X(3,2),"ding",.8,900),(X(6,1),"ding",.5,1568),(X(7,1)+.6,"clap",.5,None),(X(5,1),"boing",.5,None),(X(8,4),"boing",.5,None),(X(8,2)+.2,"ding",.5,1100),(X(12,6),"note",.5,None)]
K.wipe=1; K.key=-5; K.bpm=100; K.tune=0; K.dark=[(12,0,13)]; K.hits=[(0,3),(2,5),(3,2),(4,0),(7,0),(8,0),(9,2),(11,1)]; K.smooth=[15,11]; K.run(globals()); frame=K.frame

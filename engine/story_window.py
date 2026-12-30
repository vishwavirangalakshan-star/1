"""The shop window (Francis Place, London about 1800; Selfridge 1909). Cut-paper world. Original drawings; TLM's own logo."""
from reel7 import *
K=Kit(__file__,[4,3,4,3,4,2,5,3,3,5,2,3,8,5,2,3,3]); X=K.X; H_=K.head
GL=(.74,.88,.90); FP=dict(skin=SK3,top=(.22,.30,.26),bot=(.80,.76,.66),hair=(.34,.23,.16),tie=CREAM); LA=dict(skin=SK3,top=(.56,.36,.50),bot=(.62,.42,.56),skirt=1,hs="bun",hair=(.42,.27,.17)); GA=dict(skin=SK3,top=(.36,.28,.24),bot=(.62,.58,.50),hair=(.28,.20,.15),tie=CREAM); GB=dict(skin=SK3,top=NAVY,bot=(.70,.66,.56),hs="bald",hair=GREY,tie=CREAM); SF=dict(skin=SK3,top=(.20,.20,.26),bot=(.30,.30,.36),hair=(.55,.50,.46),mus=1,tie=RED); E9=[LA,GA,dict(LA,top=TEAL,bot=dk(TEAL,.8)),GB]
def tophat(c,x,y,k): c.save(); c.translate(x,y-600*k); c.scale(k,k); cut(c,box(-54,-120,120,120),INK,d=6); cut(c,box(-90,-14,190,24),INK,d=5); cut(c,box(-54,-40,120,22),RED,d=0); c.restore()
def man(c,x,y,k,T,o,**kw): pup(c,x,y,k,T,o,**kw); o in(GA,FP) and not kw.get("tilt") and not kw.get("walk") and tophat(c,x+4*kw.get("face",1)*k,y+ (0),k)
def roll(c,x,y,k,col): cut(c,rbox(x-34*k,y-190*k,68*k,190*k,18*k+1),col,d=5); cut(c,ell(x,y-190*k,34*k,13*k,12),lt(col,.3),True,2)
def coat(c,x,y,k,col): c.save(); c.translate(x,y); c.scale(k,k); cut(c,box(-8,-20,16,120),(.40,.28,.20),d=3); cut(c,[(-46,-210),(46,-210),(90,-150),(74,-20),(60,20),(-60,20),(-74,-20),(-90,-150)],col,False,8); cut(c,[(-22,-210),(22,-210),(0,-120)],CREAM,d=2); [dot(c,0,-100+i*34,6,BRASS) for i in range(3)]; cut(c,ell(0,-236,22,26,12),KRAFT,True,3); c.restore()
def front(c,x,y,k,big=0,name="TAILOR",lit=0,dark=0,goods_=1,col=(.42,.28,.24)):
    """old London shop front: big 0 = small panes, 1 = one large plate"""
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k,k); w=(.24,.20,.26) if dark else (.74,.60,.50); col=dk(col,.55) if dark else col
    cut(c,box(-330,-1000,660,1000),w,d=14); [cut(c,box(-250+i*200,-950,100,130),(.95,.80,.45) if dark else GL,d=4) for i in range(3)]; cut(c,box(-330,-780,660,780),col,d=9); cut(c,box(-300,-760,600,110),dk(col,.7),d=4); flat(c,name,0,-705,82,(1,.88,.55),maxw=520)
    cut(c,box(140,-600,150,600),dk(col,.62),d=5); cut(c,box(160,-570,110,220),(.90,.80,.50) if lit else GL,d=2); dot(c,165,-290,10,BRASS)
    g=(1,.90,.58) if lit else ((.30,.34,.42) if dark else GL); lit and glow(c,-85,-340,420,(1,.80,.4),.55); cut(c,box(-300,-600,410,450),g,d=4)
    if goods_: c.save(); c.rectangle(-300,-600,410,450); c.clip(); coat(c,-205,-190,1.25,RED if big else dk(RED,.7)); coat(c,5,-190,1.25,TEAL if big else dk(TEAL,.7)); [roll(c,-275+i*66,-150,.62,[MUST,PINK,NAVY,GREEN,CREAM,MAROON][i]) for i in range(6)]; c.restore()
    if big: cut(c,[(-270,-570),(-190,-570),(-280,-400),(-280,-480)],WHITE,d=0,a=.35,edge=False); [line(c,p,14,dk(col,.7)) for p in([(-300,-600),(110,-600)],[(110,-600),(110,-150)],[(110,-150),(-300,-150)],[(-300,-150),(-300,-600)])]
    else: rgba(c,(.30,.28,.26),.38); c.rectangle(-300,-600,410,450); c.fill(); [line(c,[(-300+i*58.6,-600),(-300+i*58.6,-150)],13,dk(col,.75)) for i in range(8)]; [line(c,[(-300,-600+i*75),(110,-600+i*75)],13,dk(col,.75)) for i in range(7)]
    c.restore()
def ldn(c,ng=0):
    sheet(c,(.09,.10,.21) if ng else (.82,.83,.78)); ng and [dot(c,(i*337)%1080,60+(i*211)%600,2.5+i%3,CREAM,.8) for i in range(40)]
    for i,(x,w,h) in enumerate(((-60,250,900),(200,230,1040),(660,220,980),(870,280,880))): cl=lt((.13,.13,.24),.03*i) if ng else [(.72,.62,.54),(.78,.70,.60)][i%2]; cut(c,box(x,GY-h,w,h),cl,d=9); cut(c,[(x-14,GY-h),(x+w+14,GY-h),(x+w/2,GY-h-120)],dk(cl,.8),d=6); [[cut(c,box(x+30+j*(w-60)/2,GY-h+60+q*180,56,100),(.75,.58,.30) if ng and (q+j+i)%3==0 else ((.20,.20,.32) if ng else (.56,.60,.60)),d=2) for j in range(2)] for q in range(4)]
    cut(c,box(-60,GY,1200,600),(.18,.18,.27) if ng else (.60,.56,.50),d=14); [cut(c,ell((i*151)%1080,GY+60+(i%6)*70,46,16,10),(.23,.23,.32) if ng else (.55,.51,.45),True,1) for i in range(26)]
LD_,LN_=cached(lambda c:ldn(c)),cached(lambda c:ldn(c,1))
def S0(c,T):
    a,b,d=X(0,1),X(0,2),X(0,3)
    if T<b: LD_(c); front(c,540,GY+20,1.15,1); H_(c,"A BIG SHOP WINDOW",T,X(0)+.2,270,150,NAVY); T>a and [man(c,x,1830,1.0,T,o,face=f,expr="mad",talk=1,rh=(120,-430)) for x,o,f in((150,GA,1),(930,LA,-1),(360,GB,1))]; H_(c,"PEOPLE WERE ANGRY",T,a,440,150,RED)
    elif T<d: rays(c,MUST,lt(MUST,.2),T); front(c,540,1620,1.25,1); H_(c,"BUT IN THE END...",T,b,280,160,NAVY)
    else: rays(c,TEAL,lt(TEAL,.1),T); [front(c,190+(i%3)*350,1000+(i//3)*560,.50*P(T,d+i*.1),1,["TAILOR","BAKER","SHOES","HATS","TOYS","BOOKS"][i],col=[(.42,.28,.24),TEAL,NAVY,MAROON,(.36,.46,.30),(.30,.28,.42)][i]) for i in range(6)]; H_(c,"EVERYONE COPIED IT",T,d,280,150,RED)
def S1(c,T):
    a,b=X(1,1),X(1,2); DAY(c)
    if T<a: [shop(c,190+i*350,GY,.60,["SHOES","PHONES","CAKES"][i],[(.93,.80,.58),(.80,.86,.80),PINK][i],[RED,NAVY,MAROON][i]) for i in range(3)]; v=(T-X(1))*130; [pup(c,((i*300+v)%1500)-150,1800,.9,T,[MAN,WOMAN,OLDM,GIRL,KID][i],walk=1,expr="ok",ph=i) for i in range(5)]; H_(c,"NOW EVERYWHERE",T,X(1),280,170,NAVY)
    else: shop(c,560,GY,1.35,"YOUR SHOP",(.93,.80,.58),TEAL); pup(c,190,1800,1.05,T,OWNER,expr="wow",rh=(110,-430)); H_(c,"ITS STORY",T,a,260,170,MUST); H_(c,"A LESSON FOR YOU",T,b,440,150,RED)
def S2(c,T):
    a,b,d=X(2,1),X(2,2),X(2,3)
    if T<a: rays(c,(.36,.30,.34),(.41,.35,.39),T); word(c,"200",540,740,500,MUST,P(T,X(2))); word(c,"YEARS AGO",540,1130,240,WHITE,P(T,X(2)+.3),back=RED); return
    LD_(c); T>b and man(c,540,1780,1.6,T,FP,expr="glad",rh=(120,-420)); H_(c,"LONDON",T,a,250,190,RED) if T<b else H_(c,"FRANCIS PLACE",T,b,250,170,NAVY); H_(c,"A TAILOR",T,d,430,180,RED)
    T>d and (strip(c,(880,900),(780,1180),16,GREY,5),strip(c,(780,900),(880,1180),16,GREY,5),[(c.new_sub_path(),c.arc(x,1220,38,0,math.tau),c.set_line_width(14),rgba(c,RED),c.stroke()) for x in(775,885)],pin(c,830,1040))
def S3(c,T):
    a,b=X(3,1),X(3,2); LD_(c); front(c,560,GY+20,1.2,0); man(c,170,1830,1.1,T,GA,expr="hm" if T>a else "ok",look=.8,rh=(70,-440) if T>a else (96,-250))
    if T<a: H_(c,"SMALL PANES",T,X(3),260,190,NAVY)
    else: H_(c,"WHAT'S INSIDE?",T,a,260,170,MUST); H_(c,"CAN'T SEE",T,b,440,190,RED)
def S4(c,T):
    a,b,d=X(4,1),X(4,2),X(4,3); LD_(c); q=eout(seg(T,a,a+.7)); front(c,560,GY+20,1.2,1 if T>a+.7 else 0,goods_=0 if (T>a+.7 and T<d-.1) else 1)
    if a<T<a+.7: cut(c,box(200-900*(1-q),800,492,540),GL,d=14,a=.9)
    if T>b and T<d: coat(c,300+20*math.sin(T*3),1760,1.4,RED)
    man(c,150,1830,1.1,T,FP,expr="glad",rh=(140,-430)); H_(c,"PLACE PUT IN",T,X(4),260,160,NAVY) if T<a else (H_(c,"ONE BIG GLASS",T,a,260,170,RED) if T<b else (H_(c,"HIS BEST CLOTH",T,b,260,160,NAVY),H_(c,"RIGHT BEHIND IT",T,d,430,160,MUST)))
def S5(c,T):
    a=X(5,1); LD_(c); front(c,540,GY+20,1.0,1); [man(c,x,1830+dy,1.02,T,o,face=f,expr="mad",talk=1,rh=(120,-440+20*math.sin(T*7+x)),ph=x) for x,dy,o,f in((130,0,GA,1),(350,60,LA,1),(740,60,GB,-1),(950,0,dict(LA,top=TEAL,bot=dk(TEAL,.8)),-1))]; H_(c,"MANY WERE AGAINST",T,X(5),260,150,NAVY); T>a and bub(c,560,600,840,260,P(T,a)) and T>a+.1 and flat(c,"WHAT MADNESS?!",560,600,150,RED,maxw=760)
def S6(c,T):
    a,b,d,e=[X(6,k) for k in(1,2,3,4)]
    if T<a: stage(c,(.86,.80,.68),(.48,.36,.28)); pup(c,540,1700,1.5,T,FP,expr="hm",rh=(110,-330)); deskt(c,540,1430,760,340); cut(c,box(330,1330,300,70),CREAM,d=5); [coin(c,700+i*34,1380-(i%4)*22,.9,"£") for i in range(6)]; H_(c,"HE COUNTED",T,X(6),290,200,NAVY); return
    rays(c,(.96,.88,.66),(.98,.92,.76),T); front(c,250,1200,.62,1); H_(c,"WINDOW SALES ALONE",T,a,260,140,NAVY); n=int(min(30,(T-a)*14)); [coin(c,560+(i%5)*92,1190-(i//5)*62,1.35,"£") for i in range(n)]
    for i,(t0,t) in enumerate(((b,"WAGES"),(d,"HOME COSTS"))): T>t0 and (word(c,t,450,1370+i*190,160,WHITE,P(T,t0),back=[TEAL,MAROON][i],maxw=620),tick(c,900,1370+i*190,80,P(T,e+i*.2)))
    H_(c,"PAID FOR BOTH!",T,e,430,170,RED)
def S7(c,T):
    a,b=X(7,1),X(7,2); rays(c,RED,lt(RED,.1),T)
    if T<a: word(c,"THAT MEANS...",540,900,230,WHITE,P(T,X(7))); return
    front(c,540,1620,1.2,1); H_(c,"THE GLASS WAS",T,a,260,160,NAVY); H_(c,"HIS BEST SALESMAN",T,b,430,160,MUST)
    if T>b: x,y=440,1010; [dot(c,x+g*70,y,26,INK) for g in(-1,1)]; [dot(c,x+g*70+8,y-9,9,WHITE) for g in(-1,1)]; c.new_sub_path(); c.arc(x,y+50,80,.3,math.pi-.3); c.set_line_width(20); c.set_line_cap(cairo.LINE_CAP_ROUND); rgba(c,INK); c.stroke(); w=30*math.sin(T*9); strip(c,(700,1080),(880,960+w),44,(.42,.28,.24),6); cut(c,ell(890,945+w,40,40,12),CREAM,True,5)
def big(c,x,y,k,lit=0,ng=0,name="SELFRIDGE"):
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k,k); w=(.34,.32,.42) if ng else (.93,.90,.82); lit and glow(c,0,-150,700,(1,.80,.4),.5); cut(c,box(-480,-820,960,820),w,d=16); cut(c,box(-510,-860,1020,60),dk(w,.9),d=8); [cut(c,box(-470+i*156,-800,40,560),lt(w,.4 if not ng else .1),d=6) for i in range(7)]; [[cut(c,box(-420+i*156,-770+j*180,96,140),(.95,.80,.45) if ng and (i+j)%3==0 else ((.24,.25,.36) if ng else GL),d=2) for i in range(6)] for j in range(3)]
    cut(c,box(-480,-240,960,60),NAVY,d=5); flat(c,name,0,-210,56,(1,.9,.6)); g=(1,.90,.58) if lit else (GL if not ng else (.22,.24,.34))
    for i in range(4): wx=-460+i*236; cut(c,box(wx,-170,212,170),g,d=3); [dress_(c,wx+60+j*90,-14,.52,[RED,TEAL,MUST,PINK,NAVY,MAROON,GREEN,RED][i*2+j]) for j in range(2)]
    c.restore()
def dress_(c,x,y,k,col): c.save(); c.translate(x,y); c.scale(k,k); cut(c,box(-5,-60,10,60),(.4,.3,.2),d=1); cut(c,[(-34,-240),(34,-240),(24,-160),(70,-40),(-70,-40),(-24,-160)],col,False,5); cut(c,ell(0,-262,18,20,10),KRAFT,True,2); c.restore()
def S8(c,T):
    a,b=X(8,1),X(8,2)
    if T<a: rays(c,NAVY,lt(NAVY,.08),T); word(c,"1909",540,900,480,MUST,P(T,X(8))); return
    LD_(c); T>b and big(c,540,GY+20,1.02*P(T,b)); man(c,540 if T<b else 160,1760 if T<b else 1840,1.6 if T<b else 1.05,T,SF,expr="glad",rh=(130,-430)); H_(c,"MR SELFRIDGE",T,a,250,170,NAVY); H_(c,"A GIANT SHOP",T,b,430,180,RED)
def S9(c,T):
    a,b,d,e=[X(9,k) for k in(1,2,3,4)]; on=1 if T>a+.15 else 0; LN_(c); big(c,540,GY+20,1.02,on,1)
    if T<b: H_(c,"HIS WINDOWS",T,X(9),260,170,NAVY); H_(c,"LIT AT NIGHT",T,a,440,180,MUST); T<a+.8 and man(c,160,1840,1.05,T,SF,expr="glad",rh=(130,-440))
    elif T<d: board(c,540,1700,460,170,"CLOSED",RED,k=P(T,b)); H_(c,"SHOP CLOSED",T,b,270,190,NAVY)
    else: board(c,540,1700,460,170,"CLOSED",RED); H_(c,"THE WINDOW",T,d,260,180,NAVY); H_(c,"STILL WORKS",T,e,450,190,RED)
def S10(c,T): a=X(10,1); LN_(c); big(c,540,GY-60,1.02,1,1); [pup(c,110+(i%5)*215+(i//5)*70,1720+(i//5)*130,.82,T,E9[i%4],expr="wow",face=1 if i%2 else -1,ph=i,tilt=-.06) for i in range(9) if T>X(10)+i*.08]; H_(c,"EVEN AT NIGHT",T,X(10),260,180,NAVY); H_(c,"CROWDS CAME",T,a,450,180,RED)
def S11(c,T):
    a,b=X(11,1),X(11,2); NIGHT(c); q=eio(seg(T,a,a+.8)); shop(c,540,GY,1.4,"YOUR SHOP",(.60,.52,.46) if q<.5 else (.34,.31,.40),TEAL if q<.5 else (.18,.26,.32)); h=390*q; h>4 and (cut(c,box(170,GY-400,730,h),(.42,.44,.50),d=8),[line(c,[(170,GY-400+i*28),(900,GY-400+i*28)],4,(.32,.34,.40)) for i in range(int(h//28)+1)]); v=max(0,T-a)*150; T>a and [pup(c,((i*420+v)%1500)-150,1810,.95,T,[MAN,WOMAN,OLDM,GIRL][i],walk=1,expr="ok",look=.7,ph=i) for i in range(3)]
    if T<b: H_(c,"NOW, YOUR SHOP",T,X(11),270,160,NAVY); H_(c,"SHUTTER DOWN",T,a,450,170,RED)
    else: H_(c,"WHAT DO THEY SEE?",T,b,270,150,MUST); word(c,"NOTHING",540,1290,280,WHITE,P(T,b+.7),back=INK)
def S12(c,T):
    a,a2,b,b1,b2,d,d1=[X(12,k) for k in range(1,8)]
    if T<b: DAY(c); shop(c,600,GY,1.35,"SHOP",(.93,.80,.58),TEAL); K.three(c,1,X(12),T); K.lab(c,"BEST ITEM",T,a) if T<a2 else K.lab(c,"BRING IT FRONT",T,a2,RED); k=eout(seg(T,a2,a2+.6)); T>a and cakebox(c,470,1390+170*k,.55+.75*k,T); pup(c,170,1820,1.05,T,OWNER,expr="glad",rh=(140,-420))
    elif T<d: rays(c,(.36,.60,.62),(.42,.66,.66),T); K.three(c,2,b,T); K.lab(c,"SHOW ONE THING",T,b1); cut(c,box(130,560,820,760),GL,d=16); [line(c,p,24,(.42,.28,.24)) for p in([(130,560),(950,560)],[(950,560),(950,1320)],[(950,1320),(130,1320)],[(130,1320),(130,560)])]; (cakebox(c,540,1270,1.75*P(T,b1),T) if T<b2 or T>b2+1.0 else ([cakebox(c,250+(i%4)*195,860+(i//4)*200,.52,T) for i in range(10) if i<12],cross(c,540,950,330,P(T,b2+.3)))); T>b2 and word(c,"NOT TEN",640,1490,190,WHITE,P(T,b2),back=RED); pup(c,150,1880,.85,T,OWNER,expr="glad",rh=(130,-440))
    else: NIGHT(c); on=T>d1+.2; on and glow(c,560,850,820,(1,.8,.4),.55); shop(c,560,GY,1.35,"SHOP",(.93,.80,.58) if on else (.24,.24,.34),RED if on else (.22,.20,.30)); K.three(c,3,d,T); K.lab(c,"LIGHT AT NIGHT",T,d1,RED); pup(c,170,1820,1.05,T,OWNER,expr="glad",rh=(130,-440))
def cakebox(c,x,y,k,T): 
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k,k); cut(c,box(-110,-20,220,24),CREAM,d=5); cut(c,rbox(-90,-120,180,102,14),PINK,d=7); cut(c,[(-90,-120),(90,-120),(90,-84),(60,-66),(30,-86),(0,-62),(-30,-86),(-60,-66),(-90,-84)],WHITE,d=3); cut(c,rbox(-60,-196,120,78,12),lt(PINK,.3),d=5); dot(c,0,-212,17,RED); c.restore()
def scr(k,w,h,T): j=int(T*1.0)%3; sun(k,w,h,T,[(.75,.06,.12),(.03,.36,.42),(.10,.14,.40)][j],[(.90,.14,.16),(.06,.47,.52),(.16,.22,.55)][j]); k.save(); k.translate(w*.25,h*.86); k.scale(h/330,h/330); cakebox(k,0,0,1,T); k.restore(); flat(k,["FRESH CAKE","ORDER NOW","OPEN 8AM"][j],w*.70,h*.5,h*.40,[(1,.9,.2),(1,1,1),(.4,1,.6)][j],maxw=w*.52)
def S13(c,T):
    if K.tlm(c,T,13,2,scr): return
    a=X(13,1); NIGHT(c); shop(c,540,GY,1.3,"",(.42,.38,.46),TEAL,brd=0); T>a-.05 and glow(c,540,800,880,(1,.75,.4),.42); led(c,540,800,860,440,lambda k:scr(k,860,440,T) if T>a-.05 else None,1,px=6); [pup(c,130+j*270,1800,.88,T,[MAN,WOMAN,OLDM,GIRL][j],face=1 if j<2 else -1,expr="wow" if T>a else "ok",tilt=-.2 if T>a else 0,ph=j) for j in range(4)]; H_(c,"A NIGHT WINDOW?",T,X(13),240,150,NAVY); H_(c,"AN LED SCREEN",T,a,410,170,RED)
def THUMB(c):
    setT(1); rays(c,MUST,lt(MUST,.2),0); front(c,540,1560,1.0,1); word(c,"PEOPLE HATED",540,320,190,WHITE,1,back=NAVY); word(c,"THIS WINDOW",540,525,190,WHITE,1,back=RED); man(c,150,1570,.85,1,GA,expr="mad",rh=(120,-440)); pup(c,930,1570,.85,1,LA,face=-1,expr="mad",rh=(120,-440)); word(c,"NOW EVERY SHOP HAS ONE",540,1630,90,WHITE,1,back=NAVY); tex(c)
def cues(E): E+=[(X(4,1)+.6,"impact",.6,None),(X(6,4),"clap",.5,None),(X(9,1)+.15,"ding",.6,1568),(X(5,1),"boing",.5,None),(X(11,2)+.7,"boom",.6,None),(X(12,7)+.2,"ding",.5,1760),(X(12,5)+.3,"boing",.4,None)]+[(X(6,1)+i*.18,"ding",.16,2200+i*40) for i in range(9)]
K.wipe=2; K.key=3; K.bpm=106; K.tune=1; K.dark=[(11,0,12)]; K.hits=[(0,1),(0,3),(2,0),(4,1),(7,2),(8,0),(9,4)]; K.run(globals()); frame=K.frame

"""The dancing tube man (Atlanta 1996). Cut-paper world. Original drawings; TLM's own logo."""
from reel7 import *
K=Kit(__file__,[4,6,3,4,3,5,5,4,4,3,4,6,8,5,2,3,3]); X=K.X; H_=K.head
ART=dict(skin=SK1,top=TEAL,bot=(.35,.28,.24),hair=GREY,mus=1,btn=MUST); MAKER=dict(skin=SK2,top=(.86,.52,.24),bot=NAVY,hair=(.30,.24,.22),gl=1)
def tman(c,x,y,k,T,col=RED,ph=0,up=1.0,legs=0,face=1,fan=1,h=640):
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k,k)
    def limb(px,py,a0,n,ln,w,sp,amp,q):
        a=a0; pts=[(px,py)]
        for j in range(n): a+=amp*math.sin(T*sp+q-j*.75)*(.4+j/n)+(1-up)*.55*(1 if q%2<1 else -1); px+=ln*math.sin(a); py-=ln*math.cos(a)*(up*.8+.2 if up<1 else 1); pts.append((px,min(py,0))); 
        for a_,b_ in zip(pts,pts[1:]): strip(c,a_,b_,w,col,5)
        return pts,a
    if legs: limb(-70,0,.10,3,h/9,56,4.4,.10,ph); limb(70,0,-.10,3,h/9,56,4.4,.10,ph); y0=-h/3.2
    else: y0=-20
    p,a=limb(0,y0,0,7,h/7*(.72 if legs else 1),88,4.4,.13,ph); m=p[4]
    for g in(-1,1): q,_=limb(m[0]+g*30,m[1],g*1.0,4,h/12,40,6.2,.34,ph+g*1.4+2)
    hx,hy=p[-1]; c.save(); c.translate(hx,hy); c.rotate(a*.8); cut(c,box(-46,-70,92,100),lt(col,.10),d=5); [dot(c,g*20,-28,10,WHITE) for g in(-1,1)]; [dot(c,g*20+2,-27,5) for g in(-1,1)]; cut(c,[(-26,-6),(26,-6),(14,16),(-14,16)],(.35,.06,.10),d=0) if face else None
    for j in range(5): u=(j-2)*.35+.35*math.sin(T*8+j+ph); strip(c,((j-2)*18,-66),((j-2)*18+60*math.sin(u),-66-60*math.cos(u)),12,MUST,3)
    c.restore()
    if fan: cut(c,rbox(-74,-44,148,64,16),INK,d=7); [line(c,[(-50+i*25,-34),(-50+i*25,8)],5,GREY) for i in range(5)]
    c.restore()
def stad(c,ng=1):
    sheet(c,(.09,.11,.25) if ng else SKY); [dot(c,(i*337)%1080,60+(i*211)%600,2.5+i%3,CREAM,.8) for i in range(40)]
    cut(c,ell(540,1330,820,420,24),(.24,.27,.46),True,12)
    for r in range(5):
        for i in range(26): u=math.pi+math.pi*(i+.5)/26; dot(c,540+(790-r*62)*math.cos(u),1330+(390-r*36)*math.sin(u),13,[RED,MUST,TEAL,PINK,CREAM][(i*3+r)%5],.75)
    cut(c,ell(540,1420,900,260,24),(.20,.44,.36),True,10); [cut(c,[(x-14,700),(x+14,700),(x+20,1240),(x-20,1240)],(.36,.38,.52),d=6) for x in(70,1010)]; [cut(c,box(x-70,620,140,90),(.95,.93,.80),d=6) for x in(70,1010)]
STAD=cached(stad)
def carlot(c,T): DAY(c); board(c,540,760,700,150,"CAR SALE",TEAL); [cut(c,box(x-12,830,24,480),(.45,.44,.44),d=5) for x in(260,820)]; [strip(c,(i*120-30,1000+34*math.sin(i*1.9)),(i*120+90,1000+34*math.sin(i*1.9+1.9)),6,INK,2) for i in range(10)]; [cut(c,[(i*60,1010),(i*60+44,1010),(i*60+22,1074)],IT_[i%4],d=3) for i in range(19)]; car(c,280,1560,1.0,RED); car(c,820,1560,1.0,MUST,f=-1)
IT_=[RED,MUST,TEAL,PINK]
def S0(c,T):
    a,b=X(0,2),X(0,3)
    if T<b: DAY(c); shop(c,690,GY,1.2,"SHOP",(.93,.80,.58),TEAL); tman(c,240,1640,1.55,T,RED); H_(c,"SEEN HIM?",T,X(0,1),280,200,RED) if T<a else (H_(c,"HIS FIRST DANCE?",T,a,260,150,NAVY),H_(c,"NOT AT A SHOP",T,a+1.0,430,150,MUST),cross(c,690,1130,230,P(T,a+1.0)))
    else: STAD(c); tman(c,540,1560,1.4,T,RED); H_(c,"THE OLYMPICS!",T,b,290,190,MUST)
def S1(c,T):
    a,b=X(1,2),X(1,4)
    if T<a: rays(c,MUST,lt(MUST,.22),T); tman(c,540,1720,1.75,T,TEAL); H_(c,"YES, REALLY!",T,X(1),300,190,RED)
    elif T<b: carlot(c,T); tman(c,540,1700,1.35,T,RED); H_(c,"SHOPS CAME LATER",T,a,280,160,NAVY)
    else: DAY(c); shop(c,560,GY,1.3,"YOUR SHOP",(.93,.80,.58),RED); pup(c,190,1780,1.0,T,OWNER,expr="wow",rh=(110,-430)); H_(c,"A LESSON",T,b,260,170,RED); H_(c,"FOR YOUR SHOP",T,X(1,5),440,150,MUST)
def S2(c,T):
    a,b=X(2,1),X(2,2)
    if T<b: rays(c,NAVY,lt(NAVY,.08),T); word(c,"1996",540,760,480,MUST,P(T,X(2))); word(c,"ATLANTA OLYMPICS",540,1130,190,WHITE,P(T,a),back=RED); return
    STAD(c); [pup(c,200+i*340,1690+(i%2)*60,1.0,T,[TECH,GIRL,MAN][i],walk=1,expr="ok",ph=i,rh=(100,-430)) for i in range(3)]; [strip(c,(170+i*340,1330),(300+i*340,1210),14,KRAFT,5) for i in range(3)]; H_(c,"THE OPENING SHOW",T,b,280,160,NAVY); H_(c,"GETTING READY",T,b+.9,450,140,MUST)
def puppet(c,x,y,k,T):
    c.save(); c.translate(x,y); c.scale(k,k); w=.10*math.sin(T*2.4); c.rotate(w*.5); [strip(c,(0,-520),(g*330,-660+60*math.sin(T*2.4+g)),30,MUST,7) for g in(-1,1)]
    for j in range(9): u=(j-4)*.30+w; cut(c,[(0,-560),(430*math.sin(u-.12),-560-430*math.cos(u-.12)),(430*math.sin(u+.12),-560-430*math.cos(u+.12))],[RED,MUST,TEAL,PINK,SKY][j%5],d=6)
    cut(c,[(-90,-560),(90,-560),(210,-90),(-210,-90)],RED,d=10); [cut(c,[(-190+i*95,-90),(-95+i*95,-90),(-142+i*95,-20)],[MUST,TEAL][i%2],d=4) for i in range(4)]; cut(c,ell(0,-600,92,104,16),CREAM,True,9); [dot(c,g*32,-615,13) for g in(-1,1)]; line(c,[(-30,-566),(0,-554),(30,-566)],8,RED); c.restore()
def S3(c,T):
    a,b=X(3,1),X(3,2)
    if T<a: sheet(c,(.36,.66,.74)); [line(c,[(-20,q*110),(540,q*110+24+8*math.sin(T*2+q)),(1100,q*110)],4,WHITE,.4) for q in range(18)]; cut(c,[(300,900),(420,840),(700,860),(800,820),(760,960),(780,1160),(640,1230),(330,1220),(420,1130),(400,1000)],GREEN,True,16); flat(c,"TRINIDAD",570,1030,84,WHITE); cut(c,ell(900,740,70,34,12),GREEN,True,10); H_(c,"AN ARTIST FROM",T,X(3),330,150,NAVY); H_(c,"TRINIDAD",T,X(3)+.5,510,180,RED); return
    rays(c,PINK,lt(PINK,.25),T); T>b and puppet(c,680,1640,1.35*P(T,b),T); pup(c,240 if T>b else 540,1760,1.35,T,ART,expr="glad",rh=(120,-440),talk=1); H_(c,"PETER MINSHALL",T,a,270,160,NAVY); H_(c,"GIANT PUPPETS",T,b,440,150,RED)
def tubes(c,T,up=1,wild=0): [ (lambda x,cl:[strip(c,(x+(40*math.sin(T*3+j*.8+x) if up else 110*math.sin(j*1.3+x))*(j/8),1560-j*110*up+(0 if up else (j%2)*30)),(x+(40*math.sin(T*3+(j+1)*.8+x) if up else 110*math.sin((j+1)*1.3+x))*((j+1)/8),1560-(j+1)*110*up+(0 if up else ((j+1)%2)*30)),74,cl,6) for j in range(8)])(200+i*230,[TEAL,RED,MUST,PINK][i]) for i in range(4)]
def S4(c,T):
    b=X(4,2); stage(c,(.86,.90,.86),(.62,.66,.62)); u=1-eio(seg(T,b-.1,b+.5)); tubes(c,T,max(.02,u) if T<b+.5 else .02); [cut(c,rbox(130+i*230,1540,140,60,14),INK,d=6) for i in range(4)]; pup(c,900 if T<b else 540,1850,.95,T,ART,face=-1,expr="hm" if T<b else "sad")
    if T<b: H_(c,"TUBES OF AIR",T,X(4),280,190,NAVY); H_(c,"TRY SOMETHING NEW",T,X(4,1),460,130,MUST)
    else: H_(c,"DIDN'T WORK",T,b,280,190,RED); cross(c,540,920,190,P(T,b+.3))
def bulb(c,x,y,k,T): k>.01 and (glow(c,x,y,420*k,(1,.85,.4),.6),cut(c,ell(x,y,130*k,130*k,18),MUST,True,9),cut(c,box(x-52*k,y+116*k,104*k,80*k),GREY,d=6),[line(c,[(x+175*k*math.cos(u),y+175*k*math.sin(u)),(x+230*k*math.cos(u),y+230*k*math.sin(u))],12,MUST) for u in[i*math.pi/5-math.pi for i in range(6)]])
def S5(c,T):
    a,b,d,e=[X(5,k) for k in(1,2,3,4)]
    if T<a: rays(c,NAVY,lt(NAVY,.1),T); bulb(c,540,820,1.4*P(T,X(5)),T); pup(c,540,1800,1.2,T,ART,expr="wow",rh=(130,-450)); H_(c,"NEW IDEA!",T,X(5),320,200,RED); return
    rays(c,(.96,.86,.62),(.98,.91,.73),T)
    if T<b: strip(c,(540,1600),(540,800),100,RED,9); H_(c,"THIS TUBE...",T,a,300,170,NAVY)
    elif T<e: tman(c,540,1720,1.5*P(T,b),T,RED); H_(c,"...LIKE A PERSON?",T,b,300,160,NAVY); H_(c,"IT WILL DANCE!",T,d,480,170,RED)
    else: tman(c,540,1660,1.35,T,RED); [pup(c,x,1800,1.0,T,o,expr="glad",lh=(-110,-430-60*math.sin(T*7+i)),rh=(110,-430+60*math.sin(T*7+i)),hop=26*abs(math.sin(T*5+i)),tilt=.14*math.sin(T*6+i)) for i,(x,o) in enumerate(((170,dict(GIRL,top=MUST)),(910,dict(MAN,top=TEAL))))]; H_(c,"LIKE PEOPLE",T,e,280,170,NAVY); H_(c,"DANCE BACK HOME",T,e+.5,450,150,RED)
def S6(c,T):
    a,b,d,e=[X(6,k) for k in(1,2,3,4)]
    if T<b: stage(c,(.80,.84,.88),(.55,.58,.62)); pup(c,330,1720,1.45,T,MAKER,rh=(150,-330),expr="glad"); cut(c,rbox(560,1340,330,330,40),INK,d=12); cut(c,ell(725,1505,130,130,18),(.72,.75,.80),True,4); u=T*7*seg(T,a,a+1); [strip(c,(725,1505),(725+110*math.cos(u+i*math.tau/3),1505+110*math.sin(u+i*math.tau/3)),46,TEAL,4) for i in range(3)]; H_(c,"DORON GAZIT",T,X(6),280,190,NAVY); H_(c,"MADE IT WORK",T,a,460,160,RED); return
    grid(c); f=eout(seg(T,d,d+.7)); cut(c,rbox(390,1500,300,130,24),INK,d=10); [line(c,[(430+i*44,1520),(430+i*44,1610)],8,GREY) for i in range(6)]
    if T<e: T>d and strip(c,(540,1500),(540+30*math.sin(T*5),1500-820*f),120,RED,9); T>d and [strip(c,(460+i*80,1450-((T*620+i*170)%620)),(460+i*80,1380-((T*620+i*170)%620)),26,SKY,4) for i in range(3)]; H_(c,"A FAN BELOW",T,b,290,190,CREAM); H_(c,"AIR GOES UP",T,d,480,180,TEAL)
    else: tman(c,540,1560,1.36*P(T,e),T,RED,legs=1); strip(c,(150,1560),(150,560),16,WHITE,4); [strip(c,(120,1560-i*166),(180,1560-i*166),10,WHITE,3) for i in range(7)]; pup(c,880,1600,.36,T,MAN,expr="wow",tilt=-.4); H_(c,"60 FEET TALL",T,e,300,200,RED)
def S7(c,T):
    a,b=X(7,1),X(7,2); STAD(c); glow(c,540,1300,900,(1,.8,.4),.28)
    if T<b: [tman(c,x,1500,.9,T,cl,ph=x) for x,cl in((300,TEAL),(780,RED))]; H_(c,"SHOW NIGHT",T,X(7),280,190,NAVY); H_(c,"THE WORLD WATCHED",T,a,460,150,MUST)
    else: [tman(c,x,y,k*P(T,b+i*.08),T,cl,ph=i*1.7,legs=1) for i,(x,y,k,cl) in enumerate(((130,1440,1.0,TEAL),(950,1440,1.0,PINK),(330,1560,1.3,MUST),(750,1560,1.3,RED),(540,1720,1.45,WHITE)))]; H_(c,"GIANTS DANCED",T,b,280,190,RED)
def S8(c,T):
    a,b=X(8,1),X(8,2); carlot(c,T); tman(c,540,1660,1.5,T,RED); H_(c,"CAR DEALERS",T,X(8),250,170,NAVY); H_(c,"SAW THIS",T,a,420,160,MUST) if T<b else H_(c,"HEADS TURNED!",T,b,430,170,RED)
    v=(T-X(8))*120; [pup(c,((i*330+v)%1500)-150,1860,.85,T,[MAN,WOMAN,OLDM,KID][i],walk=1,expr="wow" if T>b else "ok",tilt=-.3 if T>b else 0,ph=i) for i in range(4)]
def S9(c,T):
    a,b=X(9,1),X(9,2); sheet(c,SKY); cut(c,ell(850,380,110,110,18),MUST,True,10); cut(c,[(-60,1150),(300,1020),(700,1090),(1140,980),(1140,2000),(-60,2000)],GREEN,True,12); [[cut(c,[(x,y),(x-24,y-60),(x+4,y-44),(x+26,y-70),(x+16,y)],dk(GREEN,.78) if (r+i)%2 else (.72,.70,.32),d=3) for i,x in enumerate(range(30,1080,96))] for r,y in enumerate((1250,1390,1540,1700,1860))]; tman(c,540,1660,1.5,T,MUST,face=1); pup(c,170,1800,1.0,T,dict(OLDM,skin=SK2,hat="cap",hc=KRAFT),expr="glad",rh=(110,-430)); f=eio(seg(T,b-.1,b+1.3))
    if T>a-.1:
        for i in range(6): x=720+(i%3)*110+f*600; y=760+(i//3)*110+i*14-f*420; q=30*math.sin(T*16+i); cut(c,[(x-50,y-q),(x,y+10),(x+50,y-q),(x+10,y+26),(x-10,y+26)],INK,False,6)
    H_(c,"FARMERS TOO",T,X(9),270,190,NAVY); T<b and H_(c,"BIRDS EAT CROPS",T,a,450,140,MUST); H_(c,"BYE BYE, BIRDS!",T,b,450,150,RED)
def S10(c,T):
    a,b,d=X(10,1),X(10,2),X(10,3)
    if T<a: rays(c,RED,lt(RED,.10),T); word(c,"WHY",540,740,460,WHITE,P(T,X(10))); word(c,"DOES IT WORK?",540,1080,190,MUST,P(T,X(10)+.2)); return
    sheet(c,(.90,.86,.78)); m=T>b
    for r in range(5):
        for i in range(5):
            x,y=140+i*200,700+r*210; hot=(r,i)==(2,3); k=1.0
            if hot and m: x+=40*math.sin(T*13); y+=22*math.cos(T*11); k=1.25
            cut(c,box(x-62*k,y-62*k,124*k,124*k),RED if hot and m else (.66,.66,.66),d=8)
    if T<b: H_(c,"EVERYTHING IS STILL",T,a,300,140,NAVY)
    elif T<d: H_(c,"THEN ONE MOVES",T,b,300,160,RED)
    else: eye(c,540,480,.95*P(T,d),.5+.1*math.sin(T*6),.8,T); H_(c,"YOUR EYE GOES THERE",T,d,230,130,NAVY)
def S11(c,T):
    a,b,d,e=X(11,1),X(11,2),X(11,4),X(11,5); (DAY if int((T-X(11))*1.6)%2==0 or T<a or T>d else NIGHT)(c); shop(c,540,GY,1.35,"MY SHOP",(.86,.78,.62),(.50,.48,.44),old=1)
    if T<a: H_(c,"NOW YOUR BOARD",T,X(11),270,160,NAVY)
    elif T<d: H_(c,"SAME PLACE",T,b,270,180,NAVY); T<b and H_(c,"FOR YEARS",T,a,270,180,RED); H_(c,"SAME LOOK",T,X(11,3),440,160,MUST)
    else: v=(T-d)*200; [pup(c,((i*300+v)%1500)-150,1800+(i%2)*50,.95,T,[MAN,WOMAN,OLDM,GIRL,KID][i],walk=1,expr="ok",look=.8,held=phn,rh=(80,-360),ph=i) for i in range(5)]; H_(c,"NOBODY SEES IT",T,e,280,170,RED)
def S12(c,T):
    a,a2,b,b1,b2,d,e=[X(12,k) for k in range(1,8)]
    if T<b: DAY(c); shop(c,680,GY,1.15,"SHOP",(.93,.80,.58),TEAL); tman(c,250,1640,1.4*P(T,a),T,RED); K.three(c,1,X(12),T); K.lab(c,"MAKE IT MOVE",T,a2)
    elif T<d:
        rays(c,(.96,.88,.66),(.98,.92,.76),T); K.three(c,2,b,T); K.lab(c,"KEEP IT SHORT",T,b1); pup(c,190,1840,1.0,T,OWNER,expr="glad",rh=(130,-440)); W_=["HOT","BREAD","AT","5PM","TODAY"]; cut(c,box(170,560,740,760),TEAL,d=16)
        [flat(c,w,540,640+i_*146,130,[WHITE,(1,.88,.3)][i_%2],maxw=660) for i_,w in enumerate(W_) if T>b+.25+i_*.22]; T>b2 and word(c,"5 WORDS",650,1480,190,WHITE,P(T,b2),back=RED,maxw=660)
    else: rays(c,(.36,.60,.62),(.42,.66,.66),T); K.three(c,3,d,T); K.lab(c,"CHANGE IT OFTEN",T,e,RED); j=int((T-d)/.42)%4; cut(c,box(150,600,780,620),NAVY,d=16); cut(c,box(180,630,720,560),[MUST,RED,GREEN,PINK][j],d=0); flat(c,["NEW TODAY","50% OFF","OPEN LATE","FRESH FISH"][j],540,910,170,INK if j in(0,3) else WHITE,maxw=660); pup(c,240,1840,1.0,T,OWNER,expr="glad",rh=(130,-440))
def scr(k,w,h,T): j=int(T*.9)%3; sun(k,w,h,T,[(.75,.06,.12),(.03,.36,.42),(.10,.14,.40)][j],[(.90,.14,.16),(.06,.47,.52),(.16,.22,.55)][j]); flat(k,["BIG SALE","NEW STOCK","OPEN NOW"][j],w*.5+30*math.sin(T*3),h*.5,h*.42,[(1,.9,.2),(1,1,1),(.4,1,.6)][j],maxw=w*.86)
def S13(c,T):
    if K.tlm(c,T,13,2,scr): return
    DAY(c); shop(c,540,GY,1.3,"",(.93,.80,.58),TEAL,brd=0); led(c,540,800,860,440,lambda k:scr(k,860,440,T),1,px=6); H_(c,"MOVES + SHORT + NEW",T,X(13),240,140,NAVY); H_(c,"ONE LED SCREEN",T,X(13,1),420,160,RED); [pup(c,130+j*270,1800,.88,T,[MAN,WOMAN,OLDM,GIRL][j],expr="wow",tilt=-.2,ph=j) for j in range(4)]
def THUMB(c):
    setT(1); rays(c,MUST,lt(MUST,.22),0); word(c,"HE STARTED AT",540,330,170,WHITE,1,back=NAVY); word(c,"THE OLYMPICS",540,530,190,WHITE,1,back=RED); tman(c,540,1560,1.12,.62,RED); pup(c,150,1560,.85,1,WOMAN,expr="wow",tilt=-.2); pup(c,930,1560,.85,1,MAN,face=-1,expr="wow",tilt=-.2); word(c,"THE TRICK EVERY SHOP CAN USE",540,1625,90,WHITE,1,back=NAVY); tex(c)
def cues(E):
    E+=[(X(4,2),"boing",.6,None),(X(5),"ding",.5,1568),(X(12,2),"ding",.45,1320),(X(9,2),"w2",.7,None),(X(7),"clap",.5,None)]
K.wipe=0; K.key=0; K.bpm=112; K.tune=0; K.dark=[(4,2,5)]; K.hits=[(0,3),(2,0),(6,4),(7,2),(10,0),(11,5)]; K.run(globals()); frame=K.frame

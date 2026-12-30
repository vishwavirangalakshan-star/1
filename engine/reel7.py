"""Shared kit for the one-a-day story reels: beats, clock, headings, closing scenes, frame wipe. usage in a story: from reel7 import *; K=load(__file__,NP) ; K.run(globals())"""
import json,os,re
import story_pole as SP
from story_pole import *
import qrcode
for _n in [n for n in list(globals()) if re.fullmatch(r"S\d+|FN|CUTS|END|frame|THUMB|X|L|s",n)]: del globals()[_n]   # keep the other story's scenes out
def coin(c,x,y,k=1,t="Rs"): cut(c,ell(x,y,30*k,30*k,14),MUST,True,5); flat(c,t,x,y,30*k,MAROON)
def phn(c): cut(c,rbox(-34,-96,68,124,10),INK,d=5); dot(c,-14,-78,7,GREY)
_q=qrcode.QRCode(border=3,error_correction=qrcode.constants.ERROR_CORRECT_M); _q.add_data("https://wa.me/94703333050"); _q.make(); QM=_q.get_matrix()
def qr(c,x,y,w,a=1,fg=INK,bg=WHITE,d=12,n=None):
    """real code: opens a WhatsApp chat with 070 3333 050"""
    m=len(QM); u=w/m; cut(c,box(x-w/2,y-w/2,w,w),bg,d=d,edge=False,rough=0); rgba(c,fg); tot=sum(map(sum,QM)); z=0
    for i,r in enumerate(QM):
        for j,v in enumerate(r):
            if v:
                z+=1
                if n is None or z<=n*tot: c.rectangle(x-w/2+j*u,y-w/2+i*u,u+.4,u+.4)
    c.fill()
def bars(c,x,y,w,h,q=1,col=INK,seed=3):
    """barcode look, invented pattern"""
    cut(c,box(x-w/2,y-h/2,w,h),WHITE,d=8); u=w/60; p=x-w/2+u*4; i=0
    while p<x+w/2-u*5:
        b=[1,2,1,3,1,2,2,1,3,1][(i*seed)%10]*u; (p-(x-w/2))/w<q and (rgba(c,col),c.rectangle(p,y-h/2+h*.10,b,h*.80 if i%7 else h*.86),c.fill()); p+=b+[1,1,2,1,2][(i*3)%5]*u; i+=1
def frm(c,x,y,k,o,T,rot=0,t="",sky=SKY,**kw):
    if k<=.01: return
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); cut(c,box(-250,-300,500,640),WHITE,d=16); cut(c,box(-215,-265,430,470),sky,d=0); c.save(); c.rectangle(-215,-265,430,470); c.clip(); pup(c,-20,440,.95,T,o,expr=kw.get("expr","glad"),rh=kw.get("rh",(110,-430)),face=kw.get("face",1)); c.restore(); t and flat(c,t,0,272,58,INK,maxw=430); c.restore()
def sun(k,w,h,T,a,b,x=.5,y=.5,n=16): rgba(k,a); k.paint(); [ (k.move_to(w*x,h*y),k.line_to(w*x+2*w*math.cos(u),h*y+2*w*math.sin(u)),k.line_to(w*x+2*w*math.cos(u+math.pi/n),h*y+2*w*math.sin(u+math.pi/n)),k.close_path(),rgba(k,b),k.fill()) for u in[i*math.tau/n+T*.25 for i in range(n)]]
def grid(c,col=(.12,.30,.44)): sheet(c,col); [(c.rectangle(i*60,-20,1.6,2000),c.rectangle(-20,i*60,1120,1.6)) for i in range(33)]; rgba(c,(1,1,1),.13); c.fill()
def stage(c,wall=(.92,.86,.74),floor=(.70,.60,.48),y=1400): sheet(c,wall); cut(c,box(-60,y,1200,800),floor,d=12); cut(c,box(-60,y-26,1200,30),dk(floor,.8),d=5)
def deskt(c,x,y,w,h=230,col=(.55,.36,.25)): cut(c,box(x-w/2+30,y,40,h),dk(col,.8),d=5); cut(c,box(x+w/2-70,y,40,h),dk(col,.8),d=5); cut(c,box(x-w/2,y-34,w,44),col,d=9)
def car(c,x,y,k,col=RED,T=0,f=1):
    if k<=.01: return
    c.save(); c.translate(x,y); c.scale(k*f,k); cut(c,[(-120,-150),(-70,-235),(80,-235),(140,-150)],dk(col,.92),False,8); cut(c,[(-92,-155),(-58,-216),(-4,-216),(-4,-155)],(.80,.92,.94),d=2); cut(c,[(12,-155),(12,-216),(68,-216),(108,-155)],(.80,.92,.94),d=2); cut(c,rbox(-230,-160,460,110,34),col,d=9); dot(c,214,-112,13,(1,.93,.65))
    for q in(-130,130): dot(c,q,-46,46,INK); dot(c,q,-46,22,GREY); u=T; line(c,[(q-18*math.cos(u),-46-18*math.sin(u)),(q+18*math.cos(u),-46+18*math.sin(u))],5,INK)
    c.restore()
class Kit:
    def __init__(s,file,NP,hs=290):
        s.n=os.path.basename(file)[:-3]; f=os.path.join(os.path.dirname(os.path.abspath(file)),s.n+"_beats.json"); s.NP=NP; s.NS=len(NP)
        if os.path.exists(f): d=json.load(open(f)); s.L,s.PH=d["L"],d["P"]
        else:
            s.L=[0.0]; s.PH=[]
            for m in NP: s.PH.append([s.L[-1]+j*1.4 for j in range(m)]); s.L.append(s.L[-1]+m*1.4+.3)
        s.cues=[]; s.smooth=[s.NS-2]; s.dark=[]
        s.CUTS=[0.0]+[round((s.L[i]-.10)*30)/30 for i in range(1,s.NS)]+[round((s.L[s.NS]+3.4)*30)/30]; s.END=s.CUTS[-1]
    def X(s,i,k=0,o=0.0): return s.PH[i][k]-.05+o
    _b=0
    def head(s,c,t,T,t0,y=290,z=150,back=NAVY,col=None,rot=0):
        """heading on a paper strip; a second one in the same scene slides below the first"""
        if T<t0-.001: return
        c.select_font_face("Anton"); c.set_font_size(z); tw=sum(c.text_extents(q)[4]+z*.035 for q in t); r=z*min(1,890/tw); h=r*.64
        if s._b and y-h<s._b-6: y=s._b-6+h
        s._b=y+h; word(c,t,540,y,z,col or (INK if back in(MUST,CREAM,WHITE,SKY) else WHITE),P(T,t0),back=back,rot=rot)
    def frame(s,c,T0):
        i=max(k for k in range(s.NS) if s.CUTS[k]<=T0+1e-6); T=T0 if i in s.smooth else max(s.CUTS[i],math.floor(T0*15+1e-6)/15); setT(T); t=T-s.CUTS[i]
        def d(k): s._b=0; c.save(); s.FN[k](c,T); c.restore()
        if i and t<.34:
            d(i-1); q=eout((t+.03)/.34); ox,oy=[(1100*(1-q),0),(0,1960*(1-q)),(-1100*(1-q),0),(0,-1960*(1-q))][(i+s.wipe)%4]; c.save(); c.translate(ox,oy)
            for w,a in((60,.05),(34,.08),(14,.12)): rgba(c,(.08,.04,.08),a); c.rectangle(-w,-w,W+2*w,H+2*w); c.fill()
            c.rectangle(0,0,W,H); c.clip(); d(i); c.restore()
        else: d(i)
        tex(c)
    wipe=0
    # ---- closing scenes ----
    def three(s,c,n,t0,T,col=RED,x=150,y=270): k=P(T,t0); k>.01 and (cut(c,ell(x,y,110*k,110*k,20),col,True,12),flat(c,str(n),x,y,160*k,WHITE))
    def lab(s,c,t,T,t0,back=NAVY,z=150): T>=t0-.001 and word(c,t,640,270,z,INK if back in(MUST,CREAM) else WHITE,P(T,t0),back=back,maxw=700)
    def tlm(s,c,T,i,k0,screen,intro="",col=RED,npeople=4,kn=None):
        """paragraph i: from phrase k0 'we are TownLight Media', then k0+1 build, k0+2 install"""
        X=s.X; a,e,g=X(i,k0),X(i,k0+1),X(i,min(k0+2,s.NP[i]-1)); b=min(a+1.15,(a+e)/2+.25)
        if T<a: return False
        if T<b: rays(c,CREAM,(.93,.87,.76),T); logo(c,540,900,820*P(T,a)); return True
        NIGHT(c); shop(c,540,GY,1.3,"",(.42,.38,.46),TEAL,brd=0); glow(c,540,800,880,(1,.75,.4),.42); led(c,540,800,860,440,lambda k:screen(k,860,440,T),1,px=6); [pup(c,130+j*270,1800,.88,T,[MAN,WOMAN,OLDM,GIRL][j],face=1 if j<2 else -1,expr="wow" if j%2 else "glad",tilt=-.2,rh=(110,-430) if j%2 else (96,-250),ph=j) for j in range(4)]
        s.head(c,"WE BUILD IT",T,e,230,140,NAVY); s.head(c,"WE INSTALL IT",T,g,390,140,MUST); return True
    def photo(s,c,T,i,col=(.28,.62,.44)):
        X=s.X; a=X(i,1)
        if T<a: DAY(c); shop(c,560,1400,1.0,"MY SHOP",(.93,.80,.58),TEAL); [strip(c,p,q,16,WHITE,5) for p,q in(((180,560),(300,560)),((180,560),(180,680)),((920,560),(800,560)),((920,560),(920,680)),((180,1440),(300,1440)),((180,1440),(180,1320)),((920,1440),(800,1440)),((920,1440),(920,1320)))]; pup(c,230,1850,1.0,T,OWNER,rh=(140,-420),held=phn); s.head(c,"TAKE A PHOTO",T,X(i),300,180,RED); f=seg(T,a-.3,a); f>0 and (rgba(c,(1,1,1),(1-f)*.9),c.paint()); return
        rays(c,col,lt(col,.08),T); cut(c,rbox(190,420,700,1160,70),INK,d=22); cut(c,box(224,510,632,980),(.90,.93,.86),d=0); cut(c,box(224,510,632,120),(.07,.45,.36),d=5); flat(c,"TownLight Media",540,570,62,WHITE); k=max(.02,P(T,a+.1)); c.save(); c.translate(600,960); c.scale(k,k); cut(c,rbox(-220,-240,440,470,24),(.80,.95,.72),d=8); cut(c,box(-190,-210,380,380),SKY,d=0); shop(c,0,165,.50,"MY SHOP",(.93,.80,.58),TEAL); c.restore(); s.head(c,"WHATSAPP US",T,a,270,180,NAVY)
    def number(s,c,T,i,walk=None,edge=((.95,.10,.12),(1,.8,.2))):
        NIGHT(c); glow(c,540,850,1050,(1,.6,.4),.45)
        def f(k): rgba(k,(.03,.03,.10)); k.paint(); [(rgba(k,edge[j%2]),k.rectangle(((j*80+T*160)%1120)-80,y_,80,26),k.fill()) for j in range(14) for y_ in(0,694)]; flat(k,"CALL / WHATSAPP",480,130,110,(.40,1,.65),maxw=800); [flat(k,q,480,280+j*160,165,(1,1,1) if j==1 else (1,.90,.20)) for j,q in enumerate(("070","3333","050")) if T>=s.X(i,j)]
        led(c,540,850,960,720,f,1,frame=(.16,.18,.28)); [cut(c,box(x,1220,40,300),(.30,.32,.42),d=6) for x in(300,740)]; v=(T-s.L[i])*110
        if walk: walk(c,T,v)
        else: [pup(c,((j*300+v)%1500)-150,1800+(j%2)*50,.9,T,[MAN,WOMAN,OLDM,GIRL,KID][j],walk=1,expr="wow" if j%2 else "glad",tilt=-.22,ph=j) for j in range(5)]
    def end(s,c,T,i,back=CREAM):
        rays(c,back,dk(back,.95),T,y=800); cut(c,rbox(90,360,900,820,50),WHITE,d=22); k=P(T,s.L[i]+.05,.4); k>.02 and logo(c,540,770,760*k); t=s.L[s.NS]+.1; T>t and word(c,"070 3333 050",540,1340,150,WHITE,P(T,t),back=MAROON); T>t+.25 and word(c,"070 3333 548",540,1530,120,WHITE,P(T,t+.25),back=TEAL)
    def run(s,g):
        n=s.NS; s.FN=[g.get(f"S{i}") for i in range(n)]
        s.FN[n-3]=s.FN[n-3] or (lambda c,T:s.photo(c,T,n-3)); s.FN[n-2]=s.FN[n-2] or (lambda c,T:s.number(c,T,n-2)); s.FN[n-1]=s.FN[n-1] or (lambda c,T:s.end(c,T,n-1)); assert all(s.FN),[i for i,f in enumerate(s.FN) if not f]
        s.THUMB=g["THUMB"]

"""Cut-paper stop-motion style: layered coloured paper, soft shadows, jointed puppets with brass pins. Plus an LED dot-matrix look."""
import cairocffi as cairo, math, numpy as np, cv2, os
from tlm import seg, eout, eio, eback, clamp, W, H
from ink import ik
CREAM=(.965,.925,.84); RED=(.80,.17,.16); NAVY=(.10,.16,.29); SKY=(.56,.76,.82); MUST=(.95,.71,.25); TEAL=(.10,.45,.44); MAROON=(.55,.10,.22); KRAFT=(.77,.61,.43); WHITE=(.99,.98,.95); INK=(.13,.12,.15); GREEN=(.40,.60,.36); PINK=(.93,.66,.60); GREY=(.70,.70,.69); BRASS=(.86,.68,.30); LEAF=(.25,.47,.33); STONE=(.63,.62,.62)
SK1=(.55,.36,.25); SK2=(.68,.46,.32); SK3=(.93,.74,.61)
class S: b=0; T=0
_R=[np.random.default_rng(k+11).uniform(-1,1,4096) for k in range(3)]
def setT(T): S.T=T; S.b=int(T*4)%3
def N(i,a=1.0): return _R[0][int(i)%4096]*a
def rgba(c,col,a=1): c.set_source_rgba(col[0],col[1],col[2],a)
def dk(col,k=.8): return tuple(q*k for q in col)
def lt(col,k=.25): return tuple(q+(1-q)*k for q in col)
def _path(c,p,smooth,rough=1.6):
    n=len(p); key=int(abs(p[0][0]*2.3+p[0][1]*5.1)+n*17)
    if smooth:
        c.move_to(*p[0])
        for i in range(n):
            a,b,d,e=p[(i-1)%n],p[i],p[(i+1)%n],p[(i+2)%n]; c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,d[0],d[1])
    else:
        first=True
        for i in range(n):
            a,b=p[i],p[(i+1)%n]; L=math.hypot(b[0]-a[0],b[1]-a[1]); m=max(1,min(14,int(L/70)))
            for j in range(m):
                q=j/m; r=0 if j==0 else rough; x=a[0]+(b[0]-a[0])*q+_R[1][(key+i*31+j*2)%4096]*r; y=a[1]+(b[1]-a[1])*q+_R[1][(key+i*31+j*2+1)%4096]*r
                (c.move_to if first else c.line_to)(x,y); first=False
    c.close_path()
def cut(c,p,col,smooth=False,d=8,a=1.0,edge=True,rough=1.6):
    """one piece of paper: soft shadow, flat colour, light cut edge"""
    _path(c,p,smooth,rough); pt=c.copy_path(); c.new_path()
    if d:
        c.save(); c.translate(d*.55,d*.95)
        for w,al in((d*1.5,.05),(d*.8,.08),(0,.17)):
            c.append_path(pt); rgba(c,(.10,.06,.10),al*a)
            if w: c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(w); c.stroke_preserve()
            c.fill()
        c.restore()
    c.append_path(pt); rgba(c,col,a); c.fill()
    if edge: c.save(); c.append_path(pt); c.clip(); c.translate(1.6,2.0); c.append_path(pt); c.set_line_width(3.2); rgba(c,(1,1,1),.0); c.new_path(); c.translate(-1.6,-2.0); c.append_path(pt); c.set_line_width(3.4); rgba(c,lt(col,.45),.65*a); c.stroke(); c.restore()
def box(x,y,w,h): return [(x,y),(x+w,y),(x+w,y+h),(x,y+h)]
def rbox(x,y,w,h,r=30): return [(x+r,y),(x+w-r,y),(x+w,y+r),(x+w,y+h-r),(x+w-r,y+h),(x+r,y+h),(x,y+h-r),(x,y+r)]
def ell(x,y,rx,ry,n=16): return [(x+rx*math.cos(i*math.tau/n),y+ry*math.sin(i*math.tau/n)) for i in range(n)]
def dot(c,x,y,r,col=INK,a=1): c.new_sub_path(); c.arc(x,y,r,0,math.tau); rgba(c,col,a); c.fill()
def line(c,p,w,col=INK,a=1):
    c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); rgba(c,col,a); c.stroke()
def strip(c,a,b,w,col,d=5,r=1):
    """paper strip with round ends"""
    an=math.atan2(b[1]-a[1],b[0]-a[0]); n=5; p=[(b[0]+w/2*math.cos(an-math.pi/2+i*math.pi/n),b[1]+w/2*math.sin(an-math.pi/2+i*math.pi/n)) for i in range(n+1)]+[(a[0]+w/2*math.cos(an+math.pi/2+i*math.pi/n),a[1]+w/2*math.sin(an+math.pi/2+i*math.pi/n)) for i in range(n+1)]; cut(c,p,col,False,d,rough=.5)
def pin(c,x,y,r=6): dot(c,x+1.5,y+2,r,(.2,.1,.1),.35); dot(c,x,y,r,BRASS); dot(c,x-r*.3,y-r*.3,r*.35,(1,.95,.75))
def P(T,t0,d=.32): return eback(seg(T,t0,t0+d))
def word(c,s,x,y,size,col=WHITE,k=1.0,font="Anton",rot=0.0,d=9,maxw=890,back=None,tilt=1.0):
    """headline with letters cut one by one. back: colour of a paper strip behind"""
    if k<=.01: return
    c.select_font_face(font); c.set_font_size(size); sp=size*.035; ws=[c.text_extents(q)[4]+sp for q in s]; tw=sum(ws)
    if tw>maxw: size*=maxw/tw; c.set_font_size(size); sp=size*.035; ws=[c.text_extents(q)[4]+sp for q in s]; tw=sum(ws)
    hgt=size*(.86 if font=="Anton" else .74); c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k)
    if back: cut(c,[(-tw/2-size*.24,-hgt/2-size*.17),(tw/2+size*.2,-hgt/2-size*.21),(tw/2+size*.26,hgt/2+size*.17),(-tw/2-size*.2,hgt/2+size*.2)],back,False,d)
    cx=-tw/2
    for i,q in enumerate(s):
        c.save(); c.translate(cx+ws[i]/2,hgt/2+N(i*7+len(s)*3,size*.018)*tilt); c.rotate(N(i*13+len(s),.035)*tilt); c.select_font_face(font); c.set_font_size(size); e=c.text_extents(q); c.translate(-e[4]/2,0)
        if not back:
            for o,al in((d*.9,.10),(d*.55,.22)): c.move_to(o*.6,o); c.text_path(q); rgba(c,(.10,.06,.10),al); c.set_line_width(o*.7); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.fill()
        c.move_to(0,0); c.text_path(q); rgba(c,col); c.fill_preserve(); c.set_line_width(1.6); rgba(c,lt(col,.5),.5); c.stroke(); c.restore(); cx+=ws[i]
    c.restore()
# ---- paper texture over the frame (multiply-like dark/light fibres) ----
_g=np.random.default_rng(4); _n=cv2.resize(_g.normal(0,1,(H//2,W//2)).astype(np.float32),(W,H)); _b=cv2.resize(cv2.GaussianBlur(_g.normal(0,1,(H//4,W//4)).astype(np.float32),(0,0),5)*9,(W,H)); _yy,_xx=np.mgrid[0:H,0:W]; _v=(((_xx-W/2)/W)**2+((_yy-H/2)/H)**2)*70
_al=np.clip(9+_n*5+_b*5+_v,0,80).astype(np.uint8); _ar=np.zeros((H,W,4),np.uint8); _ar[...,3]=_al; _ar[...,2]=(_al*.22).astype(np.uint8); _ar[...,1]=(_al*.14).astype(np.uint8); _ar[...,0]=(_al*.16).astype(np.uint8)
TEX=cairo.ImageSurface.create_for_data(memoryview(_ar.copy()).cast('B'),cairo.FORMAT_ARGB32,W,H)
def tex(c): c.set_source_surface(TEX,0,0); c.paint()
def cached(fn):
    o={}
    def f(c):
        if 0 not in o: z=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); k=cairo.Context(z); fn(k); z.flush(); o[0]=z
        c.set_source_surface(o[0],0,0); c.paint()
    return f
def cam(c,z,x=540,y=960): c.translate(x,y); c.scale(z,z); c.translate(-x,-y)
def sheet(c,col): rgba(c,col); c.rectangle(-60,-60,W+120,H+120); c.fill()
# ---- puppet: feet at origin, about 600 tall ----
def pup(c,x,y,s,T,o,face=1,lh=(-96,-250),rh=(96,-250),walk=0,expr="ok",look=0,held=None,ph=0,hop=0,tilt=0,talk=0):
    if s<=.01: return
    sk=o.get("skin",SK2); top=o.get("top",WHITE); bot=o.get("bot",NAVY); slv=o.get("slv",top); w=math.sin(T*8+ph); br=2*math.sin(T*2.2+ph)
    c.save(); c.translate(x,y); c.scale(s*face,s); c.save(); c.scale(1,.13); dot(c,6,20,120,(.1,.05,.1),.22); c.restore(); c.translate(0,-hop-abs(w)*10*walk); c.rotate(w*.02*walk)
    if o.get("skirt"): [strip(c,(g*24,-110),(g*24+g*w*22*walk,-18),24,sk,4) for g in(-1,1)]; [cut(c,ell(g*24+g*w*22*walk+10,-8,28,13,10),INK,True,3) for g in(-1,1)]; cut(c,[(-62,-250),(62,-250),(96+w*8*walk,-66),(-92+w*8*walk,-60)],bot,False,6)
    else:
        for g in(-1,1): f=g*30+g*w*52*walk; strip(c,(g*28,-226),(f,-34),44,bot if g>0 else dk(bot,.86),5); cut(c,[(f-22,-28),(f+18,-30),(f+48,-8),(f+48,4),(f-24,4)],o.get("shoe",INK),False,4)
    def arm(h,g,front):
        e,hd=ik(g*66,-420+br,h[0],h[1],104,104,(-1 if g>0 else 1)*(-1 if h[1]<-370 else 1)); cc=slv if front else dk(slv,.88); strip(c,e,hd,30,sk if o.get("short") else cc,5); strip(c,(g*66,-420+br),e,40,cc,5); cut(c,ell(hd[0],hd[1],23,23,10),sk,True,4); pin(c,e[0],e[1],5); pin(c,g*66,-420+br,6); return hd
    arm(lh,-1,False)
    q=o.get("w",1); T0=[(-74*q,-452+br),(74*q,-452+br),(86*q,-238),(-86*q,-238)]; strip(c,(0,-450+br),(0,-480+br),46,dk(sk,.88),3); cut(c,T0,top,False,8)
    if o.get("apron"): cut(c,[(-52,-420+br),(52,-420+br),(74,-190),(-74,-190)],o["apron"],False,5); line(c,[(-52,-420+br),(-30,-455+br)],7,o["apron"]); line(c,[(52,-420+br),(30,-455+br)],7,o["apron"])
    if o.get("tie"): cut(c,[(-11,-452+br),(11,-452+br),(17,-350),(0,-326),(-17,-350)],o["tie"],False,3)
    if o.get("sash"): cut(c,[(-74,-452+br),(-30,-452+br),(86,-238),(30,-238)],o["sash"],False,4)
    if o.get("btn"): [dot(c,0,-420+i*44+br,6,o["btn"]) for i in range(4)]
    c.save(); c.translate(0,-478+br); c.rotate(tilt+.02*math.sin(T*1.7+ph)); hr=o.get("hair",INK); hs=o.get("hs","short")
    if hs=="bun": cut(c,ell(-66,-70,34,32,12),hr,True,5)
    if hs=="long": cut(c,[(-78,-120),(70,-126),(84,-60),(76,26),(-84,30),(-92,-50)],hr,True,5)
    cut(c,ell(-64,-62,15,20,10),dk(sk,.9),True,3); cut(c,[(-62,-118),(-20,-140),(34,-138),(66,-108),(70,-56),(52,-6),(14,14),(-26,10),(-58,-20),(-68,-66)],sk,True,7)
    lx=look*9; bl=.12 if (T*.31+ph*.37)%1<.03 else 1
    for ex in(8,48): c.save(); c.translate(ex+lx,-66); c.scale(1,bl if expr!="glad" else 1); (line(c,[(-10,3),(0,-7),(10,3)],6) if expr=="glad" else dot(c,0,0,8.5 if expr!="wow" else 11)); (expr!="glad") and dot(c,3,-3,2.6,WHITE); c.restore()
    bw={"ok":(0,0),"glad":(-4,-4),"sad":(-10,6),"mad":(9,-9),"wow":(-12,-12),"hm":(-9,3)}.get(expr,(0,0)); line(c,[(-6+lx,-90+bw[1]*.3),(20+lx,-90+bw[0]*.6)],7,hr if hs!="bald" else INK); line(c,[(36+lx,-90+bw[0]*.6),(60+lx,-90+bw[1]*.3)],7,hr if hs!="bald" else INK)
    cut(c,[(28+lx,-66),(46+lx,-34),(24+lx,-34)],dk(sk,.84),False,2); dot(c,-8,-34,12,(.9,.45,.40),.28)
    op=talk*(.5+.5*math.sin(T*17+ph)); my=-14
    if expr=="wow": cut(c,ell(28+lx,my,11,14,10),(.45,.10,.12),True,0,edge=False)
    elif op>.15: cut(c,[(10+lx,my-4),(48+lx,my-6),(42+lx,my+6+12*op),(18+lx,my+7+12*op)],(.45,.10,.12),True,0,edge=False)
    else: line(c,[(10+lx,my+(4 if expr in("sad","mad") else -2)),(28+lx,my+(-3 if expr in("sad","mad") else (2 if expr=="hm" else 6))),(46+lx,my+(4 if expr in("sad","mad") else -4))],5.5,(.45,.12,.12))
    if o.get("mus"): cut(c,[(0,-28),(26,-34),(54,-29),(60,-17),(28,-23),(-6,-16)],hr,True,2)
    if o.get("beard"): cut(c,[(-54,-40),(-30,-20),(4,-24),(30,-28),(56,-26),(66,-46),(58,10),(20,36),(-24,28),(-54,2)],hr,True,3); line(c,[(14+lx,-9),(42+lx,-9)],6,(.45,.12,.12))
    if hs=="short": cut(c,[(-72,-58),(-78,-112),(-40,-156),(24,-162),(72,-132),(74,-104),(30,-116),(-24,-112),(-50,-88),(-54,-54)],hr,True,5)
    elif hs in("bun","long"): cut(c,[(-74,-46),(-80,-108),(-40,-154),(24,-160),(72,-128),(76,-92),(40,-124),(-10,-114),(-44,-80),(-54,-40)],hr,True,5)
    elif hs=="bald": cut(c,[(-70,-44),(-78,-84),(-62,-108),(-52,-80),(-52,-40)],hr,True,3)
    elif hs=="spiky": cut(c,[(-72,-58),(-80,-120),(-56,-150),(-44,-186),(-14,-160),(12,-192),(34,-160),(66,-172),(76,-104),(30,-116),(-30,-110),(-54,-60)],hr,False,5)
    if o.get("hat")=="cap": cut(c,[(-76,-108),(-60,-164),(20,-172),(66,-138),(74,-112)],o.get("hc",RED),True,6); cut(c,[(44,-122),(118,-106),(114,-94),(40,-100)],dk(o.get("hc",RED),.85),False,4)
    if o.get("hat")=="med": cut(c,[(-84,-104),(-70,-160),(0,-186),(60,-172),(110,-190),(92,-140),(80,-104)],o.get("hc",RED),True,6); cut(c,[(-86,-116),(82,-118),(84,-92),(-84,-90)],dk(o.get("hc",RED),.8),False,4)
    if o.get("gl"): [ (c.new_sub_path(),c.arc(ex+lx,-64,20,0,math.tau),c.set_line_width(5),rgba(c,INK),c.stroke()) for ex in(8,48)]; line(c,[(-12+lx,-66),(-58,-72)],5)
    c.restore(); hd=arm(rh,1,True)
    if held: c.save(); c.translate(*hd); held(c); c.restore()
    c.restore()
OWNER=dict(skin=SK2,top=(.93,.86,.70),bot=NAVY,hair=INK,mus=1,apron=TEAL,short=1)
WOMAN=dict(skin=SK2,top=MUST,bot=MAROON,skirt=1,hs="bun",sash=RED,short=1)
MAN=dict(skin=SK1,top=(.46,.66,.76),bot=(.32,.34,.40),btn=NAVY)
OLDM=dict(skin=SK2,top=WHITE,bot=KRAFT,hs="bald",hair=GREY,mus=1,w=1.15)
KID=dict(skin=SK2,top=RED,bot=(.30,.40,.60),hs="spiky",short=1)
GIRL=dict(skin=SK1,top=PINK,bot=TEAL,skirt=1,hs="long",short=1)
BARB=dict(skin=SK3,top=(.42,.34,.46),bot=(.34,.28,.24),hs="none",hat="med",hc=RED,hair=(.50,.30,.16),beard=1,apron=CREAM)
DOC1=dict(skin=SK3,top=WHITE,bot=(.35,.38,.44),hair=(.45,.32,.22),gl=1,tie=RED); DOC2=dict(skin=SK3,top=WHITE,bot=(.35,.38,.44),hair=(.25,.20,.20),tie=TEAL,mus=1)
TECH=dict(skin=SK1,top=TEAL,bot=NAVY,hat="cap",hc=MAROON)
# ---- barber pole. origin = bottom centre; ~700 tall at s=1 ----
def pole(c,x,y,s,spin=0.0,lit=0.0,cols=(RED,),wind=0,T=0):
    if s<=.01: return
    c.save(); c.translate(x,y); c.scale(s,s)
    if lit: 
        glow(c,0,-340,620,(1,.80,.62),.42*lit)
    cut(c,box(-92,-560,184,440),WHITE,False,12); c.save(); c.rectangle(-92,-560,184,440); c.clip()
    pitch=176; off=(spin*pitch)%pitch
    for j,cl in enumerate(cols):
        for i in range(-2,6): y0=-560+i*pitch-off+j*pitch/len(cols)*1.0; cut(c,[(-104,y0+96),(104,y0),(104,y0+64),(-104,y0+160)],cl,False,6,rough=.8)
    g=cairo.LinearGradient(-92,0,92,0); g.add_color_stop_rgba(0,0,0,0,.26); g.add_color_stop_rgba(.3,1,1,1,.16+.2*lit); g.add_color_stop_rgba(.62,1,1,1,0); g.add_color_stop_rgba(1,0,0,0,.30); c.rectangle(-92,-560,184,440); c.set_source(g); c.fill(); c.restore()
    for yy,g in((-560,1),(-120,-1)): cut(c,box(-112,yy-26,224,46),BRASS,False,7); cut(c,[(-88,yy-26*g+(0 if g>0 else 0)),(88,yy-26*g),(58,yy-84*g),(-58,yy-84*g)],dk(BRASS,.86),False,6)
    cut(c,ell(0,-676,44,44,14),BRASS if not lit else lt(MUST,.4),True,7); cut(c,[(-20,-36),(20,-36),(10,0),(-10,0)],dk(BRASS,.8),False,4)
    if wind:
        a=spin*math.tau; [ (lambda q:(line(c,[(0,-740),(120*q,-740)],9,INK),cut(c,ell(120*q,-740,30*abs(q)+12,30,12),RED if i%2 else NAVY,True,5)))(math.cos(a+i*math.pi/2)) for i in range(4)]; line(c,[(0,-712),(0,-746)],10,INK)
    c.restore()
# ---- LED screen: content drawn small, shown as glowing dots ----
def leddots(small,px,on=1.0):
    """small: BGRx uint8 (h,w,3) -> glowing dot image (h*px,w*px,3)"""
    h,w=small.shape[:2]; big=cv2.resize(small,(w*px,h*px),interpolation=cv2.INTER_NEAREST); m=_mask(px,h,w); d=cv2.multiply(big,m,scale=1/255.0); glow=cv2.resize(cv2.GaussianBlur(small,(0,0),1.6),(w*px,h*px),interpolation=cv2.INTER_LINEAR)
    o=cv2.addWeighted(d,1.12,glow,.42,3); return cv2.convertScaleAbs(o,alpha=on) if on<1 else o
_mk={}
def _mask(px,h,w):
    if (px,h,w) not in _mk:
        y,x=np.mgrid[0:px,0:px]; r=np.hypot(x-(px-1)/2,y-(px-1)/2); t=np.clip((px*.46-r)*1.4+.5,0,1); t=(t*235+20).astype(np.uint8); _mk[(px,h,w)]=np.repeat(np.tile(t,(h,w))[...,None],3,2)
    return _mk[(px,h,w)]
def led(c,x,y,w,h,fn,on=1.0,px=8,frame=NAVY,T=0,d=16):
    """centre x,y. fn(ctx) draws in full-size units (w x h, origin top left)"""
    nw,nh=int(w//px),int(h//px); w,h=nw*px,nh*px; cut(c,box(x-w/2-20,y-h/2-20,w+40,h+40),frame,False,d)
    z=cairo.ImageSurface(cairo.FORMAT_RGB24,nw,nh); k=cairo.Context(z); k.scale(1/px,1/px); k.set_source_rgb(.01,.01,.03); k.paint(); on>0 and fn(k); z.flush(); a=np.frombuffer(z.get_data(),np.uint8).reshape(nh,z.get_stride()//4,4)[:,:nw,:3].copy()
    o=leddots(a,px,on); b=np.dstack([o,np.full(o.shape[:2],255,np.uint8)]).copy(); q=cairo.ImageSurface.create_for_data(memoryview(b).cast('B'),cairo.FORMAT_RGB24,w,h); c.save(); c.translate(x-w/2,y-h/2); c.set_source_surface(q,0,0); c.paint(); c.restore()
def glow(c,x,y,r,col=(1,.85,.5),a=.35):
    g=cairo.RadialGradient(x,y,0,x,y,r); g.add_color_stop_rgba(0,*col,a); g.add_color_stop_rgba(1,*col,0); c.set_source(g); c.rectangle(x-r,y-r,2*r,2*r); c.fill()
def flat(c,s,x,y,size,col,font="Anton",maxw=None):
    c.select_font_face(font); c.set_font_size(size); e=c.text_extents(s)
    if maxw and e[2]>maxw: size*=maxw/e[2]; c.set_font_size(size); e=c.text_extents(s)
    c.move_to(x-e[0]-e[2]/2,y-e[1]-e[3]/2); rgba(c,col); c.show_text(s)
LOGO=cairo.ImageSurface.create_from_png(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","assets","logo.png"))
def logo(c,x,y,w): k=w/LOGO.get_width(); c.save(); c.translate(x-w/2,y-LOGO.get_height()*k/2); c.scale(k,k); c.set_source_surface(LOGO,0,0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()

"""Ink & paper storybook style: wobbling ink outlines, cel shading, expressive jointed characters (original designs)."""
import cairocffi as cairo, math, random
import numpy as np
from tlm import seg, eout, eio, eback, pop, clamp, W, H, rgba, text_w
INK=(.15,.10,.09); PAPER=(.955,.89,.765); RED=(.78,.24,.17); MUST=(.93,.66,.20); TEAL=(.15,.45,.44); DTEAL=(.09,.28,.29)
BLUE=(.36,.56,.68); GREEN=(.42,.56,.28); WHITE=(.985,.965,.91); BROWN=(.47,.29,.18); LBROWN=(.72,.50,.30); SKIN=(.76,.52,.36); PINK=(.86,.52,.48); GREY=(.66,.63,.58); NIGHT=(.13,.17,.27); BISC=(.89,.66,.36)
F="Lilita One"
class S: b=0
def setT(T): S.b=int(T*7)%4
_J=[np.random.default_rng(k+5).uniform(-1,1,4096) for k in range(4)]
def jit(i,a): return _J[S.b][int(i)%4096]*a
_n=[0]
def _key(p): return int(abs(p[0][0]*3.1+p[0][1]*7.7+len(p)*13))
def path(ctx,p,smooth=True,closed=True,wob=2.0):
    k=_key(p); q=[(x+jit(k+i*2,wob),y+jit(k+i*2+1,wob)) for i,(x,y) in enumerate(p)]; n=len(q)
    if not smooth:
        ctx.move_to(*q[0]); [ctx.line_to(*a) for a in q[1:]]
        if closed: ctx.close_path()
        return
    ctx.move_to(*q[0])
    for i in range(n if closed else n-1):
        g=(lambda j:q[j%n]) if closed else (lambda j:q[max(0,min(n-1,j))])
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        ctx.curve_to(b[0]+(c[0]-a[0])/6,b[1]+(c[1]-a[1])/6,c[0]-(d[0]-b[0])/6,c[1]-(d[1]-b[1])/6,c[0],c[1])
    if closed: ctx.close_path()
def shp(ctx,p,col,smooth=True,ow=6,sh=(12,9),wob=2.0,a=1.0,line=INK):
    path(ctx,p,smooth,True,wob); pt=ctx.copy_path(); rgba(ctx,col,a); ctx.fill()
    if sh:
        ctx.save(); ctx.append_path(pt); ctx.clip(); ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        ctx.rectangle(-4000,-4000,8000,8000); ctx.save(); ctx.translate(-sh[0],-sh[1]); ctx.append_path(pt); ctx.restore(); rgba(ctx,(.25,.10,.12),.22*a); ctx.fill(); ctx.set_fill_rule(cairo.FILL_RULE_WINDING); ctx.restore()
    if ow: ctx.append_path(pt); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_width(ow); rgba(ctx,line,a); ctx.stroke()
def ell(x,y,rx,ry,n=12,rot=0): return [(x+rx*math.cos(i*math.tau/n)*math.cos(rot)-ry*math.sin(i*math.tau/n)*math.sin(rot),y+rx*math.cos(i*math.tau/n)*math.sin(rot)+ry*math.sin(i*math.tau/n)*math.cos(rot)) for i in range(n)]
def box(x,y,w,h): return [(x,y),(x+w,y),(x+w,y+h),(x,y+h)]
def ln(ctx,p,w=6,col=INK,smooth=True,wob=1.6,a=1.0):
    path(ctx,p,smooth and len(p)>2,False,wob); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_width(w); rgba(ctx,col,a); ctx.stroke()
def dot(ctx,x,y,r,col=INK,a=1.0): ctx.new_sub_path(); ctx.arc(x,y,r,0,math.tau); rgba(ctx,col,a); ctx.fill()
def limb(ctx,p,w,col): ln(ctx,p,w+11,INK,len(p)>2,0); ln(ctx,p,w,col,len(p)>2,0)
def T_(ctx,s,x,y,size,col,k=1.0,rot=0.0,line=INK,sw=.16,shadow=True,font=F,a=1.0):
    if k<=.01: return
    if x==540: ctx.select_font_face(font); ctx.set_font_size(size); w0=ctx.text_extents(s)[2]+size*sw; size=size*min(1,865/w0)
    ctx.save(); ctx.translate(x,y); ctx.rotate(rot+jit(len(s)*7+int(x),.006)); ctx.scale(k,k); ctx.select_font_face(font); ctx.set_font_size(size); e=ctx.text_extents(s); as_=ctx.font_extents()[0]*.70
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    if shadow and line: ctx.move_to(-e[0]-e[2]/2+size*.05,as_/2+size*.07); ctx.text_path(s); rgba(ctx,line,a); ctx.set_line_width(size*sw); ctx.stroke_preserve(); ctx.fill()
    ctx.move_to(-e[0]-e[2]/2,as_/2); ctx.text_path(s)
    if line: rgba(ctx,line,a); ctx.set_line_width(size*sw); ctx.stroke_preserve()
    rgba(ctx,col,a); ctx.fill(); ctx.restore()
# paper grain, multiplied over the finished frame
_g=np.random.default_rng(2); _t=_g.normal(0,1,(H//2,W//2)); 
import cv2
_t=cv2.resize((_t+cv2.GaussianBlur(_g.normal(0,1,(H//2,W//2)),(0,0),6)*7).astype(np.float32),(W,H)); _yy,_xx=np.mgrid[0:H,0:W]; _v=((_xx-W/2)/W)**2*1.0+((_yy-H/2)/H)**2*1.0
_al=np.clip(10+_t*6+_v*95,0,105).astype(np.uint8); _arr=np.zeros((H,W,4),np.uint8); _arr[...,3]=_al; _arr[...,2]=(_al*.30).astype(np.uint8); _arr[...,1]=(_al*.16).astype(np.uint8); _arr[...,0]=(_al*.08).astype(np.uint8)
GRAIN=cairo.ImageSurface.create_for_data(memoryview(_arr.copy()).cast('B'),cairo.FORMAT_ARGB32,W,H)
def grain(ctx): ctx.set_source_surface(GRAIN,0,0); ctx.paint()

# ================= characters (origin = feet, about 560 tall at s=1) =================
def ik(sx,sy,hx,hy,l1,l2,bend):
    dx,dy=hx-sx,hy-sy; d=max(1,math.hypot(dx,dy)); m=l1+l2-2
    if d>m: hx,hy=sx+dx*m/d,sy+dy*m/d; dx,dy=hx-sx,hy-sy; d=m
    q=(l1*l1-l2*l2+d*d)/(2*d); h=math.sqrt(max(0,l1*l1-q*q)); return (sx+dx*q/d-dy*h/d*bend,sy+dy*q/d+dx*h/d*bend),(hx,hy)
def ch(ctx,x,y,s,T,c,face=1,expr="happy",look=0.0,lh=None,rh=None,walk=0.0,lean=0.0,hop=0.0,ph=0.0,talk=0.0,held=None,sq=0.0,tilt=0.0,spd=7.5,sweat=0):
    """c: costume dict. lh/rh: hand targets (body coords, +x = facing side). held(ctx) is drawn at the front hand."""
    if s<=.01: return
    sk=c.get("skin",SKIN); wd=c.get("w",1.0); top=c.get("top",WHITE); bot=c.get("bot",TEAL); kid=c.get("kid",0)
    ctx.save(); ctx.translate(x,y); ctx.scale(s,s); ctx.save(); ctx.scale(1,.15); dot(ctx,0,40,120*wd,(.2,.1,.08),.28); ctx.restore()
    w=math.sin(T*spd+ph); br=math.sin(T*2.4+ph); ctx.translate(0,-hop-abs(w)*12*walk); ctx.scale(face*(1+sq*.12),1-sq*.12+br*.006); ctx.rotate(lean+w*.03*walk)
    # legs
    st=w*58*walk
    if c.get("bt","sarong")=="trousers":
        for sx,d in ((-30,-st),(30,st)):
            kx=(sx+d)/2+abs(d)*.15; limb(ctx,[(sx*wd,-185),(kx+sx*.3,-95),(sx+d,-22)],38,bot); shp(ctx,ell(sx+d+14,-14,36,16,9),(.25,.17,.14),ow=5,sh=None)
    else:
        for sx,d in ((-26,-st*.5),(26,st*.5)): limb(ctx,[(sx,-90),(sx+d,-22)],20,sk); shp(ctx,ell(sx+d+12,-13,30,13,9),sk if c.get("bare") else (.36,.22,.16),ow=5,sh=None)
        q=58*wd; f=(70 if c.get("bt")!="saree" else 92)*wd; P=[(-q,-205),(q,-205),(f+st*.25,-52),(0,-44),(-f+st*.25,-52)]; shp(ctx,P,bot,False,6)
        if c.get("check"):
            ctx.save(); path(ctx,P,False); ctx.clip()
            for i in range(-3,4): ln(ctx,[(i*27,-205),(i*32+st*.2,-45)],5,c["check"],a=.8)
            for yy in (-170,-130,-90): ln(ctx,[(-110,yy),(110,yy)],5,c["check"],a=.8)
            ctx.restore(); ln(ctx,P+[P[0]],6,smooth=False)
        if c.get("bt")=="saree": ln(ctx,[(-f,-66),(f,-66)],9,c.get("trim",MUST))
    # back arm
    sw=w*46*walk; L=lh or (-78*wd-sw*.6,-205+abs(sw)*.2); e,h_=ik(-52*wd,-338,L[0],L[1],78,78,1 if L[1]>-335 else -1)
    limb(ctx,[(-52*wd,-338),e],36,top); limb(ctx,[e,h_],26 if c.get("short",1) else 34,sk if c.get("short",1) else top); shp(ctx,ell(h_[0],h_[1],20,19,8),sk,ow=5,sh=None)
    # torso
    B=[(-50*wd,-365),(50*wd,-365),(68*wd,-300),(64*wd,-190),(-64*wd,-190),(-68*wd,-300)]
    if wd>1.15: B=[(-54,-365),(54,-365),(84*wd,-280),(78*wd,-190),(-72*wd,-190),(-70*wd,-290)]
    shp(ctx,B,top,ow=6)
    if c.get("vest"):
        for g in (1,-1): shp(ctx,[(g*18,-368),(g*52*wd,-362),(g*66*wd,-300),(g*62*wd,-196),(g*8,-196),(g*10,-290)],c["vest"],False,5,sh=None)
    if c.get("coat"):
        for g in (1,-1): shp(ctx,[(g*20,-370),(g*54*wd,-362),(g*72*wd,-300),(g*74*wd,-150),(g*10,-160),(g*8,-280)],c["coat"],False,5,sh=(7,5))
    if c.get("tie"): shp(ctx,[(-9,-362),(9,-362),(15,-262),(0,-240),(-15,-262)],c["tie"],False,4,sh=None)
    if c.get("apron"): shp(ctx,[(-34,-330),(34,-330),(52*wd,-200),(56*wd,-120),(-56*wd,-120),(-52*wd,-200)],c["apron"],False,5)
    if c.get("bt")=="saree": shp(ctx,[(-52,-360),(-14,-368),(66,-215),(60,-185),(20,-190)],bot,False,5,sh=None); ln(ctx,[(-52,-356),(24,-190)],6,c.get("trim",MUST))
    if not (c.get("tie") or c.get("apron") or c.get("bt")=="saree"): [dot(ctx,2,-330+i*38,4.5) for i in range(3)]
    # head
    ctx.save(); ctx.translate(0,-372); ctx.rotate(tilt+math.sin(T*1.9+ph)*.025); shp(ctx,[(-18,-22),(18,-22),(20,14),(-20,14)],sk,False,5,sh=None)
    lx=look*12+6; hr=c.get("hair",(.13,.09,.09)); hs=c.get("hs","short")
    if hs=="bun": shp(ctx,ell(-74,-70,34,32,10),hr)
    if hs=="long": shp(ctx,[(-80,-120),(40,-150),(60,-60),(20,10),(-70,14),(-92,-40)],hr)
    shp(ctx,ell(-70,-72,17,22,8),sk,ow=5,sh=None)
    shp(ctx,[(-66,-120),(-20,-152),(34,-146),(70,-108),(74,-66),(56,-22),(14,2),(-34,-6),(-66,-42)],sk,ow=6)
    # hair
    if hs in("short","bun","long"): shp(ctx,[(-78,-72),(-84,-124),(-46,-168),(18,-176),(70,-146),(76,-112),(46,-128),(4,-122),(-34,-128),(-52,-104),(-58,-74)],hr,ow=5)
    if hs=="side": shp(ctx,[(-78,-66),(-86,-122),(-44,-170),(24,-172),(72,-140),(74,-108),(30,-136),(-24,-124),(-54,-100),(-60,-68)],hr,ow=5)
    if hs=="tuft": shp(ctx,[(-78,-72),(-84,-126),(-50,-160),(-30,-196),(0,-168),(30,-198),(40,-166),(74,-140),(74,-112),(38,-130),(-10,-124),(-52,-104),(-58,-74)],hr,ow=5)
    if hs=="bald":
        shp(ctx,[(-76,-64),(-82,-104),(-62,-118),(-54,-92),(-58,-66)],hr,ow=5)
    # face
    bl=.1 if (T*.31+ph*.7)%1<.03 else 1; E={"happy":(1,.10,-8),"grin":(1,-.12,-6),"sad":(.9,.35,2),"shock":(1.35,-.25,-14),"sly":(.55,-.42,8),"angry":(.8,-.5,8),"think":(.9,.1,-6),"disgust":(.5,-.35,8),"calm":(.85,.05,0),"smile":(.12,0,-8),"proud":(.7,.05,-6)}[expr]
    for i,ex in enumerate((-8,40)):
        cx=ex+lx; o=E[0]*bl
        if expr=="smile": ln(ctx,[(cx-13,-72),(cx,-84),(cx+13,-72)],7)
        else:
            ctx.save(); ctx.translate(cx,-76); ctx.scale(1,max(.08,o)); dot(ctx,0,0,20,INK); dot(ctx,0,0,15.5,WHITE); ctx.restore()
            if o>.2: ctx.save(); ctx.translate(cx,-76); ctx.scale(1,max(.08,o)); dot(ctx,look*7+2,0,8.5,INK); dot(ctx,look*7+5,-4,3,WHITE); ctx.restore()
        g=1 if i else -1; by=-108+E[2]*1.0; ln(ctx,[(cx-17,by-g*E[1]*-14),(cx,by-6),(cx+17,by+g*E[1]*-14)] ,9 if c.get("hs")!="x" else 7,hr if hs!="bald" else INK)
    ln(ctx,[(16+lx,-70),(30+lx,-50),(14+lx,-46)],5)
    if c.get("glasses"): [ln(ctx,ell(cx+lx,-76,25,24,10)+[ell(cx+lx,-76,25,24,10)[0]],5) for cx in(-10,42)]; ln(ctx,[(15+lx,-78),(18+lx,-78)],5)
    mx=20+lx; op=talk*(.5+.5*abs(math.sin(T*11+ph)))
    if expr in("happy","grin","proud","calm") or (expr=="smile"):
        big=24 if expr in("grin","smile") else 18
        if op>.15 or expr in("grin","smile"): d=max(op*24,14 if expr!="calm" else 0); shp(ctx,[(mx-big,-32),(mx,-28),(mx+big,-32),(mx+big*.6,-32+d*.8),(mx,-32+d),(mx-big*.6,-32+d*.8)],(.45,.10,.10),ow=5,sh=None)
        else: ln(ctx,[(mx-big,-32),(mx,-21),(mx+big,-33)],6)
    elif expr=="shock": shp(ctx,ell(mx,-22,14,17+op*6,9),(.45,.10,.10),ow=5,sh=None)
    elif expr=="sly": ln(ctx,[(mx-24,-24),(mx+4,-20),(mx+28,-38)],6)
    elif expr=="disgust": ln(ctx,[(mx-24,-18),(mx-10,-28),(mx+2,-18),(mx+14,-28),(mx+26,-18)],6); shp(ctx,[(mx-4,-22),(mx+16,-22),(mx+14,2),(mx+2,4)],(.86,.40,.38),ow=4,sh=None)
    elif expr=="think": ln(ctx,[(mx-12,-24),(mx+14,-28)],6)
    else: ln(ctx,[(mx-20,-18),(mx,-29),(mx+20,-18)],6)
    if c.get("kid") or c.get("blush"): dot(ctx,-18+lx,-46,11,PINK,.55); dot(ctx,56+lx,-46,10,PINK,.55)
    if c.get("beard"): shp(ctx,[(-52,-58),(-30,-34),(mx-26,-44),(mx,-49),(mx+26,-44),(74,-56),(66,-8),(30,34),(4,40),(-30,16)],hr,ow=5,sh=None); shp(ctx,[(mx-15,-27),(mx,-30),(mx+15,-27),(mx+9,-15-op*8),(mx-9,-15-op*8)],(.45,.10,.10),ow=3,sh=None)
    m=c.get("mus")
    if m=="thin": ln(ctx,[(mx-20,-40),(mx,-45),(mx+20,-40)],7,hr)
    if m=="thick": shp(ctx,[(mx-30,-34),(mx-14,-50),(mx,-46),(mx+14,-50),(mx+30,-34),(mx,-38)],hr,ow=3,sh=None)
    if m=="curl": ln(ctx,[(mx-44,-56),(mx-36,-38),(mx-14,-42),(mx,-47),(mx+14,-42),(mx+36,-38),(mx+44,-56)],8,hr)
    if c.get("hat")=="bowler": shp(ctx,[(-62,-134),(-52,-196),(0,-216),(50,-196),(60,-134)],c.get("hc",(.24,.17,.17))); shp(ctx,ell(0,-134,98,14,12),c.get("hc",(.24,.17,.17)),sh=None); ln(ctx,[(-58,-150),(58,-150)],12,RED)
    if c.get("hat")=="baker": shp(ctx,[(-60,-140),(-88,-190),(-50,-232),(0,-244),(52,-230),(88,-188),(60,-140)],WHITE); ln(ctx,[(-58,-146),(58,-146)],8)
    if c.get("hat")=="cap": shp(ctx,[(-70,-132),(-58,-180),(6,-192),(60,-170),(70,-134)],c.get("hc",BLUE)); shp(ctx,ell(66,-134,40,11,9),c.get("hc",BLUE),sh=None)
    if sweat:
        for i in range(3): q=(T*1.3+i/3)%1; shp(ctx,ell(-96+i*92,-150-q*46,8,12,7),(.62,.80,.86),ow=4,sh=None,a=1-q)
    ctx.restore()
    # front arm
    R=rh or (76*wd+sw*.6,-205+abs(sw)*.2); e,h_=ik(52*wd,-338,R[0],R[1],78,78,-1 if R[1]>-335 else 1)
    limb(ctx,[(52*wd,-338),e],36,top if not c.get("coat") else c["coat"]); limb(ctx,[e,h_],26 if c.get("short",1) else 34,sk if c.get("short",1) else (c.get("coat") or top))
    if held: ctx.save(); ctx.translate(*h_); held(ctx); ctx.restore()
    shp(ctx,ell(h_[0],h_[1],21,20,8),sk,ow=5,sh=None); ctx.restore()

BOY=dict(top=WHITE,bot=TEAL,check=(.75,.85,.80),bare=1,hs="tuft")
MAN=dict(top=WHITE,bot=(.62,.24,.20),check=(.90,.72,.55),hs="side",mus="thin",vest=None)
OWNER=dict(top=WHITE,bot=WHITE,hs="side",mus="thin",vest=DTEAL)
OLD=dict(top=WHITE,bot=WHITE,hs="side",hair=(.74,.72,.70),mus="thin",glasses=1,short=0)
VIL=dict(top=(.88,.80,.62),bot=(.30,.24,.27),bt="trousers",coat=(.44,.18,.24),short=0,hs="side",mus="curl",hat="bowler",hc=(.23,.15,.2),w=.86,skin=(.80,.58,.40),tie=(.15,.12,.12))
UNCLE=dict(top=(.93,.82,.55),bot=(.32,.42,.50),bt="trousers",hs="bald",mus="thick",w=1.25)
BRO1=dict(top=(.55,.68,.50),bot=(.36,.30,.42),check=(.70,.62,.75),hs="short"); BRO2=dict(top=(.90,.70,.42),bot=(.25,.40,.48),check=(.60,.75,.80),hs="tuft")
CLERK=dict(top=WHITE,bot=(.40,.38,.36),bt="trousers",hs="side",tie=RED,glasses=1,short=0); LADY=dict(top=RED,bot=(.92,.66,.26),bt="saree",trim=RED,hs="bun"); LADY2=dict(top=TEAL,bot=(.80,.45,.52),bt="saree",trim=MUST,hs="bun"); WORK=dict(top=BLUE,bot=(.50,.36,.24),bt="trousers",hs="short",hat="cap",hc=(.60,.42,.25)); KID=dict(top=MUST,bot=(.28,.38,.55),bt="trousers",hs="tuft",kid=1)

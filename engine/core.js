import {geoNaturalEarth1,geoOrthographic,geoPath,geoGraticule10,geoInterpolate,geoDistance,geoCircle} from 'd3-geo';
import {feature} from 'topojson-client';
import land110 from 'world-atlas/land-110m.json';
const W=1920,H=1080,TAU=Math.PI*2;
const land=feature(land110,land110.objects.land);
const cv=document.getElementById('c');const G=cv.getContext('2d');
const mk=(w=W,h=H)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const P=(t,a,b)=>cl((t-a)/(b-a));
const io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const out=x=>1-Math.pow(1-x,3);
const back=x=>x<=0?0:x>=1?1:1+2.2*Math.pow(x-1,3)+1.2*Math.pow(x-1,2);
const L=(a,b,x)=>a+(b-a)*x;
const R=i=>{const s=Math.sin(i*127.1+311.7)*43758.5453;return s-Math.floor(s)};
const CY='#5fe6ff',AM='#ffb547';
function lg(g,x0,y0,x1,y1,...s){const q=g.createLinearGradient(x0,y0,x1,y1);s.forEach(([o,c])=>q.addColorStop(o,c));return q}
function rg(g,x,y,r,...s){const q=g.createRadialGradient(x,y,0,x,y,r);s.forEach(([o,c])=>q.addColorStop(o,c));return q}
function glow(g,x,y,r,c,a=1){g.save();g.globalAlpha*=a;g.globalCompositeOperation='lighter';g.fillStyle=rg(g,x,y,r,[0,c],[.25,c+'66'],[1,c+'00']);g.fillRect(x-r,y-r,2*r,2*r);g.restore()}
function txt(g,s,x,y,size,col='#fff',a=1,al='center',sc=1){if(a<=0)return;g.save();g.globalAlpha*=a;g.translate(x,y);g.scale(sc,sc);g.font=size+'px Bebas';g.textAlign=al;g.textBaseline='middle';g.shadowColor='rgba(0,8,20,.75)';g.shadowBlur=26;g.fillStyle=col;g.fillText(s,0,0);g.restore()}
const pop=(t,a)=>({a:P(t,a,a+.22),s:.82+.18*back(P(t,a,a+.45))});
function rr(g,x,y,w,h,r){g.beginPath();g.roundRect(x,y,w,h,r)}
// noise
const noise=mk(480,270);{const n=noise.getContext('2d'),d=n.createImageData(480,270);for(let i=0;i<d.data.length;i+=4){const v=R(i)*255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=16}n.putImageData(d,0,0)}
function snow(g,t,n,a=.5,seed=0){g.save();g.fillStyle='#bfeaff';for(let i=0;i<n;i++){const z=.3+R(i+seed)*1.1;const x=((R(i*3+seed)*2200+t*14*z)%2200)-140,y=((R(i*7+seed)*1240+t*22*z)%1240)-80;g.globalAlpha=a*(.12+.4*R(i*5))*z;g.beginPath();g.arc(x,y,1.2+z*1.9,0,TAU);g.fill()}g.restore()}
// seabed painted plate (w 2600)
function plate(seed){const c=mk(2600,1080),g=c.getContext('2d');
 g.fillStyle=lg(g,0,0,0,1080,[0,'#06354c'],[.55,'#04202f'],[1,'#020d16']);g.fillRect(0,0,2600,1080);
 for(let i=0;i<6;i++){g.save();g.globalAlpha=.055;g.fillStyle=lg(g,0,0,0,820,[0,'#9ff'],[1,'#0ff0']);const x=R(i+seed)*2600;g.beginPath();g.moveTo(x,-10);g.lineTo(x+90,-10);g.lineTo(x+330,900);g.lineTo(x-120,900);g.fill();g.restore()}
 const ridge=(base,amp,c1,c2,s)=>{g.beginPath();g.moveTo(0,1080);for(let x=0;x<=2600;x+=8){g.lineTo(x,base-amp*(.5*Math.sin(x*.0021+s)+.3*Math.sin(x*.0057+s*2)+.12*Math.sin(x*.017+s*3)))}g.lineTo(2600,1080);g.closePath();g.fillStyle=lg(g,0,base-amp,0,1080,[0,c1],[1,c2]);g.fill()};
 ridge(720,150,'#0a3b4e','#06222f',seed+1);ridge(800,90,'#0c4150','#051b26',seed+2.4);ridge(872,42,'#17525a','#04141c',seed+4);
 for(let i=0;i<900;i++){const x=R(i*2+seed)*2600,y=880+R(i*3+seed)*200;g.globalAlpha=.10+.12*R(i);g.fillStyle=R(i*9)>.5?'#8fd':'#001018';g.beginPath();g.ellipse(x,y,2+R(i*4)*9,1+R(i*5)*2.4,0,0,TAU);g.fill()}
 g.globalAlpha=1;for(let i=0;i<16;i++){const x=R(i*12+seed)*2600,y=885+R(i*13+seed)*170,r=12+R(i*14)*38;g.fillStyle=lg(g,0,y-r,0,y+r*.4,[0,'#2a6167'],[1,'#04151c']);g.beginPath();for(let k=0;k<=9;k++){const a=Math.PI+k/9*Math.PI;g.lineTo(x+Math.cos(a)*r*1.4,y+Math.sin(a)*r*(.65+.35*R(i*20+k)))}g.closePath();g.fill()}
 return c}
const PL=[plate(1),plate(7)];const soft=mk(2600,1080);{const g=soft.getContext('2d');g.drawImage(PL[0],0,0);g.globalCompositeOperation='destination-in';g.fillStyle=lg(g,0,0,0,620,[0,'rgba(0,0,0,0)'],[1,'#000']);g.fillRect(0,0,2600,1080)}
const seaY=x=>918+10*Math.sin(x*.004+1)+5*Math.sin(x*.011);
function tube(g,f,x0,x1,w,t,o={}){ // shaded cable along y=f(x)
 const path=(dy=0)=>{g.beginPath();for(let x=x0;x<=x1;x+=10)x===x0?g.moveTo(x,f(x)+dy):g.lineTo(x,f(x)+dy)};
 g.save();g.lineCap='round';g.lineJoin='round';
 g.strokeStyle='rgba(0,8,14,.55)';g.lineWidth=w*1.15;path(w*.4);g.stroke();
 for(const [k,dy,c] of [[1,0,'#071a22'],[.86,-.04,'#123340'],[.62,-.1,'#1e4b59'],[.34,-.2,'#3c7685'],[.12,-.29,'#8fd0dc']]){g.strokeStyle=c;g.lineWidth=w*k;path(w*dy);g.stroke()}
 g.globalCompositeOperation='lighter';g.strokeStyle='#35d6ff';g.globalAlpha=(o.gl??.35);g.lineWidth=Math.max(2,w*.1);g.shadowColor=CY;g.shadowBlur=30;path();g.stroke();g.restore();
 const n=o.n??7,sp=o.sp??.32;for(let i=0;i<n;i++){const u=((i/n+t*sp)%1),x=L(x0,x1,u),y=f(x);
  glow(g,x,y,w*1.5+34,i%4===2?AM:CY,.75);g.save();g.globalCompositeOperation='lighter';g.strokeStyle=i%4===2?'#ffd9a0':'#d8fbff';g.lineWidth=Math.max(3,w*.13);g.lineCap='round';g.beginPath();for(let k=0;k<=8;k++){const xx=x-k*(w*.4+8);k?g.lineTo(xx,f(xx)):g.moveTo(xx,f(xx))}g.globalAlpha=.85;g.stroke();g.restore()}}
function phone(g,x,y,s,t){g.save();g.translate(x,y);g.scale(s,s);g.rotate(-.05+.015*Math.sin(t));
 g.shadowColor='#36c8ff88';g.shadowBlur=70;g.fillStyle='#0a1020';rr(g,-120,-235,240,470,36);g.fill();g.shadowBlur=0;g.strokeStyle='#8fb4d6';g.lineWidth=4;g.stroke();
 g.fillStyle=lg(g,0,-220,0,220,[0,'#1e4fa8'],[1,'#36c0dc']);rr(g,-107,-222,214,444,26);g.fill();
 g.fillStyle='#ffffff30';rr(g,-85,-160,170,96,14);g.fill();g.fillStyle='#fff';g.beginPath();g.moveTo(-14,-132);g.lineTo(18,-112);g.lineTo(-14,-92);g.fill();
 for(let i=0;i<3;i++){g.fillStyle=i%2?'#ffffffd8':'#ffffff55';rr(g,i%2?-40:-85,-35+i*62,125,44,18);g.fill()}
 g.restore()}
function clouds(g,t,y0){for(let i=0;i<9;i++){const x=((R(i*3)*2400+t*(8+10*R(i)))%2400)-240,y=y0+120+R(i*4)*560;g.save();g.globalAlpha=.10+.1*R(i*2);g.fillStyle='#a9c4ee';g.beginPath();for(let k=0;k<5;k++){const ex=x+k*62-120,ey=y-Math.sin(k/4*Math.PI)*38;g.moveTo(ex+86,ey);g.ellipse(ex,ey,86,42,0,0,TAU)}g.fill();g.restore()}}
function stars(g,n,h,a=1,t=0){g.save();g.fillStyle='#fff';for(let i=0;i<n;i++){g.globalAlpha=a*(.25+.6*R(i*3))*(.75+.25*Math.sin(t*2+i));g.beginPath();g.arc(R(i)*W,R(i*2+9)*h,.8+1.5*R(i*5),0,TAU);g.fill()}g.restore()}
// A
function sA(g,t){const dive=io(P(t,2.9,6.5));const cam=dive*3240;const zm=1+.0*t+.55*io(P(t,6.9,9.2));
 g.save();g.translate(960,900);g.scale(zm,zm);g.translate(-960,-900);
 g.save();g.translate(0,-cam);
 g.fillStyle=lg(g,0,0,0,1300,[0,'#050b1f'],[.6,'#15305e'],[1,'#3f6f9e']);g.fillRect(0,0,W,1320);
 if(cam<1400){stars(g,150,800,1,t);clouds(g,t,0);
  for(let i=0;i<3;i++){const u=(t*.55+i/3)%1;g.save();g.globalAlpha=.75*(1-u)*(1-P(t,2.6,3.3));g.strokeStyle=CY;g.lineWidth=7;g.lineCap='round';g.beginPath();g.arc(960,300,60+u*320,-Math.PI*.78,-Math.PI*.22);g.stroke();g.restore()}}
 const sy=1250;g.fillStyle=lg(g,0,sy,0,4320,[0,'#1b86a5'],[.12,'#0c5c7c'],[.45,'#06354c'],[1,'#04202f']);g.beginPath();g.moveTo(0,4400);for(let x=0;x<=W;x+=16)g.lineTo(x,sy+10*Math.sin(x*.012+t*2.4)+6*Math.sin(x*.031-t*3));g.lineTo(W,4400);g.fill();
 if(cam>150&&cam<2900){g.save();g.beginPath();g.rect(0,sy+16,W,2000);g.clip();for(let i=0;i<8;i++){g.globalAlpha=.09;g.fillStyle=lg(g,0,sy,0,sy+1300,[0,'#dff'],[1,'#dff0']);const x=R(i*8)*W+30*Math.sin(t+i);g.beginPath();g.moveTo(x,sy);g.lineTo(x+110,sy);g.lineTo(x+420,sy+1300);g.lineTo(x+60,sy+1300);g.fill()}g.restore();
  for(let i=0;i<22;i++){const x=300+i%6*64+R(i)*50+t*60,y=2150+Math.floor(i/6)*46+R(i*3)*36;g.save();g.translate(x,y);g.fillStyle='#04202fcc';g.beginPath();g.ellipse(0,0,22,8,0,0,TAU);g.fill();g.beginPath();g.moveTo(-18,0);g.lineTo(-36,-10);g.lineTo(-36,10);g.fill();g.restore()}}
 if(cam>2100)g.drawImage(soft,-200,3240);
 // guide line
 const gx=y=>960+60*Math.sin(y*.0016+.4)*P(y,800,1500);const ge=L(720,4158,io(P(t,2.7,6.2)));if(t>2.7){g.save();g.beginPath();for(let y=720;y<=ge;y+=20)y===720?g.moveTo(gx(y),y):g.lineTo(gx(y),y);g.strokeStyle='#8df0ff';g.globalAlpha=.85*(1-.75*P(t,7,8.5));g.lineWidth=5;g.shadowColor=CY;g.shadowBlur=24;g.stroke();g.restore();if(ge<4150)glow(g,gx(ge),ge,90,CY)}
 phone(g,960,520+8*Math.sin(t*1.4),1.05,t);
 g.restore();
 if(cam>2100){g.save();g.translate(0,3240-cam);tube(g,seaY,-60,1980,L(16,34,P(t,6.9,9)),t,{n:6,sp:.2});g.restore()}
 g.restore();
 if(cam>1200)snow(g,t,90,.6*P(cam,1200,2400));
 // hose
 const h=pop(t,8.55);if(h.a>0){g.save();g.globalAlpha=h.a;g.translate(1370,560);g.scale(h.s,h.s);for(let i=0;i<5;i++){const rx=250-i*8,ry=74-i*2,y=70-i*36;for(const [w,c] of [[36,'#0d3d1f'],[30,'#2d9150'],[14,'#58c47d'],[4,'#c0f5cf']]){g.strokeStyle=c;g.lineWidth=w;g.beginPath();g.ellipse(0,y-(w<20?5:0),rx,ry,0,0,TAU);g.stroke()}}
  g.strokeStyle='#2d9150';g.lineWidth=30;g.lineCap='round';g.beginPath();g.moveTo(-236,60);g.quadraticCurveTo(-330,150,-430,96);g.stroke();g.fillStyle=AM;g.save();g.translate(-440,92);g.rotate(.5);rr(g,-62,-19,70,38,8);g.fill();g.restore();g.restore();txt(g,'GARDEN HOSE',560,430,170,'#fff',h.a,'center',h.s)}
}
// B
function icon(g,k,x,y,s){g.save();g.translate(x,y);g.scale(s,s);glow(g,0,0,170,k==2?AM:CY,.55);g.fillStyle='#062538ee';g.strokeStyle=k==2?AM:CY;g.lineWidth=6;g.beginPath();g.arc(0,0,92,0,TAU);g.fill();g.stroke();g.fillStyle='#fff';
 if(k==0){rr(g,-48,-38,96,64,18);g.fill();g.beginPath();g.moveTo(-24,20);g.lineTo(-30,48);g.lineTo(4,22);g.fill();g.fillStyle='#0a3850';for(let i=-1;i<2;i++){g.beginPath();g.arc(i*24,-6,7,0,TAU);g.fill()}}
 if(k==1){rr(g,-52,-32,68,64,13);g.fill();g.beginPath();g.moveTo(24,-8);g.lineTo(54,-28);g.lineTo(54,28);g.lineTo(24,8);g.fill()}
 if(k==2){g.beginPath();g.moveTo(-54,-14);g.lineTo(0,-50);g.lineTo(54,-14);g.fill();for(let i=0;i<4;i++)g.fillRect(-42+i*24,-8,12,38);g.fillRect(-54,34,108,12)}g.restore()}
function sB(g,t){const u=t-10.7;g.drawImage(PL[1],-u*26,0);snow(g,t,80,.6,50);const f=x=>850+34*Math.sin(x*.0022+.6);tube(g,f,-80,2000,76,t,{n:9,sp:.34});
 const p=pop(t,11.35),v=99*out(P(t,11.35,12.7));const up=io(P(t,16.1,16.7));txt(g,Math.floor(v+.001)+'%+',960,L(400,235,up),L(420,250,up),'#fff',p.a,'center',p.s);
 [[0,16.58],[1,17.74],[2,19.24]].forEach(([k,a])=>{if(t<a-.1)return;const q=t-a,x=430+k*530+q*26,y0=f(x)-20,y=L(y0,540+10*Math.sin(t*2+k),back(P(q,0,.6)));g.save();g.globalAlpha=P(q,0,.2);g.strokeStyle=k==2?AM:CY;g.globalAlpha*=.6;g.lineWidth=4;g.setLineDash([6,14]);g.lineDashOffset=-t*50;g.beginPath();g.moveTo(x,y+90);g.lineTo(x,y0);g.stroke();g.restore();g.save();g.globalAlpha=P(q,0,.2);icon(g,k,x,y,1.12*back(P(q,0,.5)));g.restore()})}
// C
function tower(g,x,y,s,a){g.save();g.translate(x,y);g.scale(s,s);g.globalAlpha=a;g.strokeStyle='#a9d5e6';g.lineWidth=7;g.lineCap='round';g.beginPath();g.moveTo(-70,0);g.lineTo(0,-330);g.lineTo(70,0);for(let i=0;i<5;i++){const y1=-i*62,y2=-(i+1)*62,w1=70*(1+y1/330),w2=70*(1+y2/330);g.moveTo(-w1,y1);g.lineTo(w2,y2);g.moveTo(w1,y1);g.lineTo(-w2,y2)}g.stroke();g.strokeStyle=CY;for(let i=1;i<4;i++){g.globalAlpha=a*(1-i*.22);g.beginPath();g.arc(0,-335,i*34,-.7,.7);g.stroke();g.beginPath();g.arc(0,-335,i*34,Math.PI-.7,Math.PI+.7);g.stroke()}g.restore()}
function bg(g,c='#0c3a55'){g.fillStyle=rg(g,960,470,1250,[0,c],[.6,'#05192a'],[1,'#020912']);g.fillRect(0,0,W,H)}
function sC(g,t){bg(g);snow(g,t,60,.35,90);const o=io(P(t,25.35,25.95));
 if(o<1){g.save();g.globalAlpha=1-o;g.translate(-o*300,0);const f=x=>330+60*Math.sin(x*.0024+t*.25);tube(g,f,-80,2000,90,t,{n:8});
  const sw=.05*Math.sin(t*1.8),b=back(P(t,22.3,23));if(b>0){g.save();g.translate(960,f(960)+30);g.rotate(sw);g.scale(1,b);g.strokeStyle='#e9d6b0';g.lineWidth=6;g.beginPath();g.moveTo(0,0);g.lineTo(0,120);g.stroke();g.shadowColor='#000a';g.shadowBlur=50;g.fillStyle=lg(g,0,100,0,520,[0,'#ffc766'],[1,'#f09a28']);g.beginPath();g.moveTo(-90,100);g.lineTo(90,100);g.lineTo(480,210);g.lineTo(480,500);g.lineTo(-480,500);g.lineTo(-480,210);g.closePath();g.fill();g.shadowBlur=0;g.fillStyle='#05192a';g.beginPath();g.arc(0,140,20,0,TAU);g.fill();
   const v=Math.round(250*out(P(t,22.7,24.4)));g.font='270px Bebas';g.textAlign='center';g.textBaseline='middle';g.fillStyle='#1c1204';g.fillText('$'+v,0,310);g.font='104px Bebas';g.fillText('MILLION',0,440);g.restore()}g.restore()}
 if(o>0){g.save();g.globalAlpha=o;const d=io(P(t,27.35,28.2));
  [[430,1],[960,1.15],[1490,1]].forEach(([x,s],i)=>tower(g,x,L(860,1290,d),s*1.25,back(P(t,25.7+i*.14,26.2+i*.14))*L(1,.14,d)));
  g.fillStyle='#03111c';g.fillRect(0,860,W,220);g.fillStyle='#1b5a70';g.fillRect(0,858,W,3);
  if(d>0){[[270,430,250],[590,560,270],[1330,660,290],[1650,500,260]].forEach(([x,h,w],i)=>{const e=back(P(t,27.45+i*.12,28.1+i*.12));if(e<=0)return;const hh=h*e;g.fillStyle=lg(g,x-w/2,0,x+w/2,0,[0,'#12435c'],[1,'#071e2d']);g.fillRect(x-w/2,860-hh,w,hh);for(let r=0;r<Math.floor(hh/44)-1;r++)for(let c=0;c<6;c++){g.fillStyle=R(r*7+c*3+i*50+Math.floor(t*.7+R(r*c+i)))>.45?'#ffcf7a':'#0c3246';g.globalAlpha=o*.9;g.fillRect(x-w/2+22+c*(w-44)/6,860-hh+26+r*44,22,22)}g.globalAlpha=o});
   const p=pop(t,28.1);txt(g,'?',960,430,620,AM,p.a,'center',p.s)}g.restore()}}
// D
function sD(g,t){g.fillStyle='#010710';g.fillRect(0,0,W,H);const u=t-29.4,cx=960+40*Math.sin(t*.8),cy=520+24*Math.cos(t*.7);
 const gold=io(P(t,33.35,34));g.save();g.globalCompositeOperation='lighter';
 for(let i=0;i<30;i++){const z=((i/30-u*.22)%1+1)%1;const r=70/(z*.95+.045);g.globalAlpha=(1-z)*.34*P(z,0,.08);g.strokeStyle=gold>.5?'#c98a2a':'#1c8fb8';g.lineWidth=2+9*(1-z);g.beginPath();g.arc(L(960,cx,z),L(540,cy,z),r,0,TAU);g.stroke()}
 for(let i=0;i<260;i++){const a=R(i)*TAU,z=((R(i*3)-u*(.5+.5*R(i*4)))%1+1)%1,z2=Math.min(1,z+.05),rad=26+44*R(i*5),r1=rad/(z*.95+.03),r2=rad/(z2*.95+.03);g.globalAlpha=(1-z)*.95;g.strokeStyle=R(i*8)<gold*.75+.12?'#ffc15c':'#7eeaff';g.lineWidth=1.5+5*(1-z);g.beginPath();g.moveTo(L(960,cx,z)+Math.cos(a)*r1,L(540,cy,z)+Math.sin(a)*r1);g.lineTo(L(960,cx,z2)+Math.cos(a)*r2,L(540,cy,z2)+Math.sin(a)*r2);g.stroke()}g.restore();
 glow(g,cx,cy,420,gold>.5?AM:CY,.8);
 if(gold>0)for(let i=0;i<26;i++){const z=((R(i*13)-u*.33)%1+1)%1,a=R(i*17)*TAU,r=(60+80*R(i*2))/(z+.09),s=7/(z+.09),sq=Math.abs(Math.cos(t*3+i));const x=cx+Math.cos(a)*r,y=cy+Math.sin(a)*r;g.save();g.globalAlpha=gold*(1-z)*P(z,0,.1);g.translate(x,y);g.scale(.25+.75*sq,1);g.fillStyle='#c97a16';g.beginPath();g.arc(4,3,s,0,TAU);g.fill();g.fillStyle='#ffc659';g.beginPath();g.arc(0,0,s,0,TAU);g.fill();g.fillStyle='#8a5208';g.font=s*1.5+'px Bebas';g.textAlign='center';g.textBaseline='middle';g.fillText('$',0,s*.08);g.restore()}
 g.fillStyle=rg(g,960,540,800,[0,'rgba(0,8,18,.72)'],[.6,'rgba(0,8,18,.25)'],[1,'rgba(0,8,18,0)']);g.fillRect(0,0,W,H);
 const p=pop(t,31.2);txt(g,'HOW DOES IT WORK?',960,540,230,'#fff',p.a*(1-P(t,33.2,33.45)),'center',p.s);const q=pop(t,34.0);txt(g,'WHO GETS PAID?',960,540,270,AM,q.a,'center',q.s)}
// E
const NY=[-73,40.3],UKC=[-5.6,49.9],C=(...a)=>a;
const CB=[C(NY,[-50,45],UKC),C(NY,[-40,44],[-9.3,38.6]),C([-76,36.8],[-40,42],[-3,43.6]),C([-71,41.5],[-50,48.5],[-10,53.5]),C([-80,26.3],[-65,28],[-30,35],[-9.3,38.6]),C([-80,26.3],[-73,24],[-64,19],[-50,8],[-34,-4],[-38.3,-3.6]),C([-38.3,-3.6],[-33,-7],[-38,-16],[-41,-23.6],[-46,-24.3]),C([-46,-24.3],[-48,-29],[-56,-36]),C([-38.3,-3.6],[-20,8],[-17.6,14.7],[-20,22],[-9.3,38.6]),C([-38.3,-3.6],[-10,-6],[13,-8.8]),
C(UKC,[-11,46],[-10,37],[-19,20],[-19,12],[-9,3.5],[3,5.8]),C([3,5.8],[7,0],[8,-15],[15,-32],[18,-34]),C([18,-34.4],[25,-36],[34,-28],[42,-14],[41,-4]),C([41,-4],[50,5],[53,13],[59,23]),C(UKC,[-11,44],[-10,36.4],[-5.6,35.9],[4,38],[5.3,43]),C([5.3,43],[8,39.5],[11.5,37.8],[19,35],[30,31.7]),C([33,29],[36,25],[39,19],[43,12.6],[50,13],[62,18],[72.6,18.9]),C([72.6,18.9],[73,10],[79,5.4],[90,5.8],[96,5.8],[103.5,1.2]),C([80.4,12.9],[88,9],[96,5.9],[103.5,1.2]),C([56.5,25],[62,22],[72.6,18.9]),
C([103.9,1.2],[107,6],[112,14],[114.3,22]),C([114.3,22],[119,21],[122,26],[128,30.5],[139,34.5]),C([103.9,1.2],[109,4],[115,10],[119,18],[121.5,25.6]),C([139.8,34.7],[160,42],[180,46],[-150,46],[-124,45]),C([139.8,34.7],[165,40],[-170,42],[-140,39],[-122,36.5]),C([121.5,24.8],[140,29],[170,36],[-150,37],[-120.8,35]),C([139.8,34.7],[144.7,13.5],[150,0],[156,-14],[153,-27]),C([151.4,-33.9],[165,-31],[174.6,-36.6]),C([174.9,-36.6],[-175,-18],[-158,21]),C([-158,21],[-140,30],[-120.8,35]),C([151.4,-33.9],[165,-22],[178,-18.5],[-158,21]),C([144.7,13.5],[170,20],[-158,21]),C([115.6,-32],[108,-18],[104.5,-7],[106,-5.6]),C([-120.8,35],[-118,27],[-108,17],[-92,9],[-80,7]),C([-80,7],[-82,-3],[-78,-13],[-72.5,-33]),C([-79.5,9.6],[-78,17],[-74.5,23],[-80,26.3]),C([18.2,-34.5],[-10,-28],[-46,-24.3]),C([-22,63.6],[-15,59],[-7.5,57.5],[-5,58.8],[2,58.5],[5,59]),C([7.8,55.5],[2,59.6],[-6,59.8],[-40,54],[-55,46],NY),C([72.8,18.9],[60,5],[57.6,-20],[45,-30],[32,-30])];
const PLN=[C([-80,31.5],[-40,33],[-9.6,37]),C([-46,-24.5],[-15,-32],[17.8,-34.6]),C([32,-30.5],[70,-25],[115,-33]),C([139.9,34],[-175,33],[-125,33]),C([72.6,18.8],[62,8],[50,8]),C([151.6,-34],[-170,-35],[-100,-38],[-73,-34]),C([104,1],[112,1],[128,3],[146,12]),C([115,-32.5],[90,-8],[80,5.3])];
const samp=c=>{const o=[];for(let i=0;i<c.length-1;i++){const f=geoInterpolate(c[i],c[i+1]),n=Math.max(4,Math.ceil(geoDistance(c[i],c[i+1])*40));for(let k=0;k<n;k++)o.push(f(k/n))}o.push(c[c.length-1]);return o};
const CS=CB.map(samp),PS=PLN.map(samp);
const pj=geoNaturalEarth1().fitExtent([[30,40],[1890,1080]],{type:'Sphere'});
const mapC=mk();{const g=mapC.getContext('2d');g.fillStyle=lg(g,0,0,0,H,[0,'#05202f'],[1,'#03101b']);g.fillRect(0,0,W,H);const p=geoPath(pj,g);g.strokeStyle='#0e3a4e';g.lineWidth=1;g.globalAlpha=.5;g.beginPath();p(geoGraticule10());g.stroke();g.globalAlpha=1;g.beginPath();p(land);g.fillStyle='#12384a';g.fill();g.strokeStyle='#2b6d84';g.lineWidth=1.6;g.stroke()}
const px=s=>s.map(q=>pj(q));const CP=CS.map(px),PP=PS.map(px);
function line(g,pts,f,col,w,dash,t){const n=Math.floor(pts.length*f);if(n<2)return;g.beginPath();let pr=null;for(let i=0;i<n;i++){const q=pts[i];if(!pr||Math.abs(q[0]-pr[0])>300)g.moveTo(q[0],q[1]);else g.lineTo(q[0],q[1]);pr=q}g.strokeStyle=col;g.lineWidth=w;g.setLineDash(dash||[]);g.stroke();return pr}
function sE(g,t){const gl=io(P(t,43.75,44.6));
 if(gl<1){g.save();g.globalAlpha=1-gl;const z=1.02+.012*(t-36);g.translate(960,540);g.scale(z,z);g.translate(-960,-540);g.drawImage(mapC,0,0);g.save();g.globalCompositeOperation='lighter';g.lineCap='round';
  CP.forEach((p,i)=>{const a=36.5+i*.085,f=io(P(t,a,a+1.1));if(f<=0)return;g.globalAlpha=(1-gl)*.28;line(g,p,f,'#22b8e6',9);g.globalAlpha=1-gl;const e=line(g,p,f,'#8bf0ff',2.6);if(e&&f<1)glow(g,e[0],e[1],34,CY);if(f>=1){const k=Math.floor(((t*.35+R(i))%1)*(p.length-1));glow(g,p[k][0],p[k][1],20,'#ffffff',.8)}const s=p[0];g.fillStyle='#e8fdff';g.beginPath();g.arc(s[0],s[1],4,0,TAU);g.fill()});
  PP.forEach((p,i)=>{const f=io(P(t,41.7+i*.07,42.7+i*.07));g.globalAlpha=1-gl;line(g,p,f,AM,4,[12,10])});g.restore();g.setLineDash([]);g.restore();
  g.save();g.globalAlpha=1-gl;g.fillStyle=rg(g,960,560,620,[0,'rgba(2,12,20,.62)'],[1,'rgba(2,12,20,0)']);g.fillRect(0,0,W,H);
  const p=pop(t,37.3);const sh=io(P(t,41.5,42));const n=Math.round(607*out(P(t,37.3,39.3)));txt(g,''+n,L(960,640,sh),540,L(430,330,sh),'#fff',p.a,'center',p.s);const q=pop(t,42);txt(g,'+102',1290,540,330,AM,q.a,'center',q.s);g.restore()}
 if(gl>0){g.save();g.globalAlpha=gl;bg(g,'#0b3048');stars(g,120,H,.5,t);const m=io(P(t,45.3,46)),cx=L(960,1330,m),cy=540,r=400;const o=geoOrthographic().translate([cx,cy]).scale(r).rotate([40-(t-43)*16,-14]);const pa=geoPath(o,g);
  glow(g,cx,cy,640,'#1c8fc0',.55);g.beginPath();pa({type:'Sphere'});g.fillStyle=rg(g,cx-120,cy-140,640,[0,'#0f5674'],[1,'#03141f']);g.fill();g.beginPath();pa(land);g.fillStyle='#1f5d6d';g.fill();g.strokeStyle='#4aa0b4';g.lineWidth=1.5;g.stroke();
  g.save();g.globalCompositeOperation='lighter';g.strokeStyle='#8bf0ff';g.lineWidth=2.4;const fade=1-.75*P(t,49.8,50.4);g.globalAlpha=gl*fade;CS.forEach(s=>{g.beginPath();pa({type:'LineString',coordinates:s});g.stroke()});g.restore();
  const wr=P(t,50,52.4)*40;if(wr>0){for(let i=0;i<Math.ceil(wr);i++){const fr=Math.min(1,wr-i),yy=(i-19.5)/20*r*.93,rx=Math.sqrt(r*r-yy*yy)+7;g.save();g.translate(cx,cy);g.rotate(-.24);g.strokeStyle='#8bf0ff';g.shadowColor=CY;g.shadowBlur=8;g.lineWidth=5;g.beginPath();g.ellipse(0,yy,rx,rx*.13,0,Math.PI,Math.PI-Math.PI*fr,true);g.stroke();g.restore()}}
  const e=1-P(t,49.7,49.95);const p=pop(t,45.9);const v=(1.7*out(P(t,45.9,47.6))).toFixed(1);txt(g,v+' MILLION KM',90,540,165,'#fff',p.a*e,'left',1);
  const q=pop(t,50.1);txt(g,Math.max(1,Math.round(wr))+'×',480,540,480,AM,q.a,'center',q.s);g.restore()}}
// F
function sat(g,x,y,s,a){g.save();g.translate(x,y);g.rotate(a);g.scale(s,s);for(const d of [-1,1]){g.save();g.translate(d*150,0);g.fillStyle=lg(g,-95,0,95,0,[0,'#1d4e9e'],[1,'#3f8be0']);g.fillRect(-95,-42,190,84);g.strokeStyle='#bcd9ff';g.lineWidth=3;for(let i=0;i<=5;i++){g.beginPath();g.moveTo(-95+i*38,-42);g.lineTo(-95+i*38,42);g.stroke()}g.strokeRect(-95,-42,190,84);g.beginPath();g.moveTo(-95,0);g.lineTo(95,0);g.stroke();g.restore()}
 g.fillStyle=lg(g,0,-50,0,50,[0,'#f7fbff'],[1,'#8ba4b8']);rr(g,-46,-50,92,100,10);g.fill();g.fillStyle='#dfeaf2';g.beginPath();g.ellipse(0,74,44,20,0,0,TAU);g.fill();g.fillStyle='#6b8496';g.beginPath();g.ellipse(0,78,34,13,0,0,TAU);g.fill();g.restore()}
function sF(g,t){const o=io(P(t,59.3,60));const sx=960+60*Math.sin((t-53)*.35),sy=250;
 if(o<1){g.save();g.globalAlpha=1-o;g.fillStyle=lg(g,0,0,0,H,[0,'#020617'],[.7,'#0a2350'],[1,'#184d7a']);g.fillRect(0,0,W,H);stars(g,220,820,1,t);
  glow(g,960,1500,1100,'#2f9fe0',.7);g.fillStyle=lg(g,0,760,0,1080,[0,'#14567a'],[1,'#052235']);g.beginPath();g.ellipse(960,2060,2350,1260,0,0,TAU);g.fill();g.strokeStyle='#8fe0ff';g.lineWidth=4;g.globalAlpha*=.7;g.stroke();g.globalAlpha=1-o;
  const T=[[430,880,56.95],[960,650,57.55],[1490,880,58.1]];T.forEach(([x,y,a],k)=>{const p=P(t,a-.25,a+.1);if(p>0){g.save();g.globalAlpha=(1-o)*p*.38;g.fillStyle=lg(g,sx,sy,x,y,[0,CY],[1,'#5fe6ff22']);g.beginPath();g.moveTo(sx-10,sy+80);g.lineTo(sx+10,sy+80);g.lineTo(x+110,y);g.lineTo(x-110,y);g.fill();g.restore()}
   const s=back(P(t,a-.2,a+.3));g.save();g.translate(x,y);g.scale(s*1.25,s*1.25);
   if(k==0){g.fillStyle='#e9f1f6';g.beginPath();g.moveTo(-110,0);g.lineTo(110,0);g.lineTo(80,42);g.lineTo(-86,42);g.fill();g.fillStyle='#d9533f';g.fillRect(-88,26,170,12);['#ffb547','#4fb3d9','#e0705f','#5fc58d'].forEach((c,i)=>{g.fillStyle=c;g.fillRect(-84+i*32,-26,29,26)});g.fillStyle='#fff';g.fillRect(52,-52,36,52)}
   if(k==1){g.rotate(-.1);g.fillStyle='#7fa3ba';g.beginPath();g.moveTo(-6,-6);g.lineTo(-46,-62);g.lineTo(-22,-62);g.lineTo(38,-6);g.fill();g.fillStyle='#f5fafd';g.beginPath();g.ellipse(0,0,112,17,0,0,TAU);g.fill();g.fillStyle='#4fb3d9';g.beginPath();g.moveTo(-106,-3);g.lineTo(-124,-46);g.lineTo(-98,-46);g.lineTo(-68,-10);g.fill();g.fillStyle='#c4d8e4';g.beginPath();g.moveTo(16,4);g.lineTo(-44,58);g.lineTo(-18,58);g.lineTo(46,6);g.fill()}
   if(k==2){[[-70,0,1],[0,-10,1.25],[74,2,.95]].forEach(([dx,dy,z])=>{g.save();g.translate(dx,dy);g.scale(z,z);g.fillStyle='#e8d6b2';g.fillRect(-26,-22,52,48);g.fillStyle='#b5563a';g.beginPath();g.moveTo(-36,-20);g.lineTo(0,-52);g.lineTo(36,-20);g.fill();g.fillStyle='#ffcf6b';g.fillRect(-9,-6,18,18);g.restore()})}g.restore()});
  sat(g,sx,sy,1.15,-.12+.04*Math.sin(t));g.restore()}
 if(o>0){g.save();g.globalAlpha=o;bg(g,'#0a2f45');
  sat(g,280,290,.75,-.1);const yS=290,yC=770;
  for(let i=0;i<9;i++){const u=((i/9+t*.16)%1),x=L(500,1780,u);glow(g,x,yS,26,CY,.8*Math.sin(u*Math.PI));g.fillStyle='#d8fbff';g.globalAlpha=o*Math.sin(u*Math.PI);g.beginPath();g.arc(x,yS,6,0,TAU);g.fill();g.globalAlpha=o}
  const k=io(P(t,61.9,62.9));const h=L(26,185,k);g.fillStyle='#0b2430';rr(g,130,yC-h-16,1660,2*h+32,Math.min(h+16,90));g.fill();g.strokeStyle='#3c7685';g.lineWidth=8;g.stroke();g.save();rr(g,134,yC-h-12,1652,2*h+24,Math.min(h+12,86));g.clip();g.globalCompositeOperation='lighter';
  const N=Math.floor(L(40,620,k));for(let i=0;i<N;i++){const sp=.35+.5*R(i*3),u=((R(i)+t*sp)%1),x=L(80,1840,u),y=yC+(R(i*7)*2-1)*h*.95,l=50+110*R(i*2);g.strokeStyle=R(i*11)>.85?AM:R(i*5)>.5?'#7eeaff':'#2bb4e0';g.globalAlpha=o*.75;g.lineWidth=2+4*R(i*9);g.beginPath();g.moveTo(x,y);g.lineTo(x-l,y);g.stroke()}g.restore();
  const p=pop(t,63.2);txt(g,'FAR MORE DATA',960,470,150,'#fff',p.a*(1-P(t,64.35,64.55)),'center',p.s);const q=pop(t,64.75);txt(g,'FRACTION OF THE COST',960,470,150,AM,q.a,'center',q.s);g.restore()}}
// G
function sG(g,t){const pan=io(P(t,67.6,68.8));const cam=pan*1080;g.save();g.translate(0,-cam);g.fillStyle=lg(g,0,0,0,1080,[0,'#030817'],[1,'#17406e']);g.fillRect(0,0,W,1084);stars(g,260,1000,1,t);sat(g,960,430,1.5,-.1+.05*Math.sin(t));glow(g,960,430,520,'#3f8be0',.4);
 g.save();g.translate(0,1080);const s=1+.02*(t-67);g.translate(960,900);g.scale(s,s);g.translate(-960,-900);g.fillStyle='#0b4a66';g.beginPath();g.moveTo(-100,300);for(let x=-100;x<=2020;x+=16)g.lineTo(x,-8+10*Math.sin(x*.012+t*2.4)+6*Math.sin(x*.031-t*3));g.lineTo(2020,300);g.fill();g.fillStyle=lg(g,0,0,0,620,[0,'#0b4a66'],[1,'#04202f']);g.fillRect(-300,14,2600,1080);g.drawImage(soft,-260,0);tube(g,x=>860+30*Math.sin(x*.0022+2),-80,2000,64,t,{n:12,sp:.4,gl:.6});glow(g,960,860,900,'#1fb6e6',.35*P(t,68.6,69.6));g.restore();g.restore();
 if(cam>500)snow(g,t,90,.6,20);const p=pop(t,69.15);txt(g,'THE SEABED DOES THE WORK',960,430,210,'#fff',p.a,'center',p.s);
 }

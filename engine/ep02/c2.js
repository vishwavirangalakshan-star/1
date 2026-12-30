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

function bg(g,c='#0c3a55'){g.fillStyle=rg(g,960,470,1250,[0,c],[.6,'#05192a'],[1,'#020912']);g.fillRect(0,0,W,H)}
const samp=c=>{const o=[];for(let i=0;i<c.length-1;i++){const f=geoInterpolate(c[i],c[i+1]),n=Math.max(4,Math.ceil(geoDistance(c[i],c[i+1])*40));for(let k=0;k<n;k++)o.push(f(k/n))}o.push(c[c.length-1]);return o};
function line(g,pts,f,col,w,dash,t){const n=Math.floor(pts.length*f);if(n<2)return;g.beginPath();let pr=null;for(let i=0;i<n;i++){const q=pts[i];if(!pr||Math.abs(q[0]-pr[0])>300)g.moveTo(q[0],q[1]);else g.lineTo(q[0],q[1]);pr=q}g.strokeStyle=col;g.lineWidth=w;g.setLineDash(dash||[]);g.stroke();return pr}

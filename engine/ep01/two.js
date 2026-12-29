// ===== shared props =====
const fy=x=>{const a=cl((x-190)/430),b=cl((1730-x)/430);return 285+ (600*io(Math.min(a,b))) + 26*Math.sin(x*.009)*Math.min(a,b)+12*Math.sin(x*.023)*Math.min(a,b)};
const PROF=mk();{const g=PROF.getContext('2d');g.fillStyle=lg(g,0,0,0,300,[0,'#071330'],[1,'#2a5b8e']);g.fillRect(0,0,W,300);stars(g,90,200,.8);
 g.fillStyle=lg(g,0,292,0,H,[0,'#147a9c'],[.35,'#0a4a66'],[1,'#03202f']);g.fillRect(0,292,W,H);
 for(let i=0;i<7;i++){g.globalAlpha=.06;g.fillStyle=lg(g,0,292,0,850,[0,'#dff'],[1,'#dff0']);const x=300+R(i+60)*1300;g.beginPath();g.moveTo(x,292);g.lineTo(x+70,292);g.lineTo(x+230,850);g.lineTo(x-60,850);g.fill()}g.globalAlpha=1;
 g.beginPath();g.moveTo(0,H);g.lineTo(0,270);for(let x=0;x<=W;x+=8)g.lineTo(x,x<190||x>1730?272+4*Math.sin(x*.05):fy(x));g.lineTo(W,H);g.fillStyle=lg(g,0,280,0,H,[0,'#3f7a63'],[.12,'#2a5a5b'],[.5,'#123a45'],[1,'#051820']);g.fill();
 for(let i=0;i<700;i++){const x=R(i*2+5)*W,y=(x<190||x>1730?290:fy(x)+14)+R(i*3+5)*300;g.globalAlpha=.14;g.fillStyle=R(i)>.5?'#9fe0d0':'#00121a';g.beginPath();g.ellipse(x,y,2+5*R(i*4),1+2*R(i*5),0,0,TAU);g.fill()}}
function station(g,x,y,on,s=1){g.save();g.translate(x,y);g.scale(s,s);if(on)glow(g,0,-40,130,AM,.6*on);g.fillStyle='#e6eef2';g.fillRect(-48,-58,96,58);g.fillStyle='#b9552f';g.fillRect(-56,-72,112,16);g.fillStyle=on?'#ffd27a':'#29505f';for(let i=0;i<3;i++)g.fillRect(-36+i*28,-42,16,20);g.fillStyle='#8aa4b0';g.fillRect(30,-120,6,50);g.restore()}
function curveLine(g,f,x0,x1,col,w,blur=0,step=8){g.save();g.strokeStyle=col;g.lineWidth=w;g.lineCap='round';g.lineJoin='round';if(blur){g.shadowColor=col;g.shadowBlur=blur}g.beginPath();for(let x=x0;x<=x1;x+=step)x===x0?g.moveTo(x,f(x)):g.lineTo(x,f(x));g.stroke();g.restore()}
function ship(g,x,y,s,o={}){g.save();g.translate(x,y);g.scale(s,s);
 g.fillStyle=lg(g,0,-70,0,60,[0,'#e24b35'],[1,'#8c2419']);g.beginPath();g.moveTo(-330,-70);g.lineTo(350,-70);g.quadraticCurveTo(330,20,270,60);g.lineTo(-290,60);g.quadraticCurveTo(-330,20,-330,-70);g.fill();g.fillStyle='#f3f6f8';g.fillRect(-330,-84,682,16);
 g.fillStyle=lg(g,0,-240,0,-80,[0,'#ffffff'],[1,'#c4d3dc']);g.fillRect(130,-190,150,108);g.fillRect(150,-250,110,62);g.fillStyle='#174a66';for(let i=0;i<4;i++)g.fillRect(158+i*25,-236,18,20);for(let i=0;i<5;i++)g.fillRect(142+i*27,-160,16,16);
 g.fillStyle='#f0a02e';g.fillRect(90,-180,28,98);g.fillStyle='#7b8d98';g.fillRect(202,-310,6,62);g.strokeStyle='#f0c23a';g.lineWidth=12;g.lineCap='round';if(!o.nocrane){g.beginPath();g.moveTo(-250,-84);g.lineTo(-262,-210);g.lineTo(-350,-190);g.stroke()}
 g.fillStyle='#cfd9df';g.beginPath();g.arc(-335,-84,22,0,TAU);g.fill();
 if(o.tank!=null){[[-210,0],[-60,0]].forEach(([tx],k)=>{g.fillStyle='#071a24';rr(g,tx-62,-58,124,104,10);g.fill();g.strokeStyle='#ffcf8a';g.lineWidth=4;g.stroke();const n=Math.floor(o.tank*7+.01);for(let i=0;i<n;i++){g.strokeStyle=i%2?'#2e9fc4':'#6fe3ff';g.lineWidth=9;g.beginPath();g.ellipse(tx,34-i*12,48,7,0,0,TAU);g.stroke()}})}
 g.restore()}
function surf(g,t,y,c1='#1b86a5',c2='#04202f'){g.fillStyle=lg(g,0,y,0,H,[0,c1],[.4,'#0a4a66'],[1,c2]);g.beginPath();g.moveTo(-20,H+10);for(let x=-20;x<=W+20;x+=16)g.lineTo(x,y+8*Math.sin(x*.012+t*2.2)+5*Math.sin(x*.029-t*2.8));g.lineTo(W+20,H+10);g.fill()}
function sky(g,t,h=600){g.fillStyle=lg(g,0,0,0,h,[0,'#071330'],[1,'#3a6d9c']);g.fillRect(0,0,W,h+20);stars(g,120,h*.7,.8,t)}
function repeater(g,x,y,s,lit){g.save();g.translate(x,y);g.scale(s,s);glow(g,0,0,230,CY,.25+.6*lit);g.shadowColor='#000a';g.shadowBlur=30;g.fillStyle=lg(g,0,-62,0,62,[0,'#c4d6dd'],[.35,'#7e98a4'],[1,'#26414d']);g.beginPath();g.moveTo(-250,-20);g.lineTo(-170,-60);g.lineTo(170,-60);g.lineTo(250,-20);g.lineTo(250,20);g.lineTo(170,60);g.lineTo(-170,60);g.lineTo(-250,20);g.closePath();g.fill();g.shadowBlur=0;g.fillStyle='#14303c';for(const d of [-140,-60,60,140])g.fillRect(d-7,-60,14,120);g.fillStyle=lit>.4?'#dffcff':'#3d6b7b';g.beginPath();g.arc(0,0,20,0,TAU);g.fill();g.restore()}
const key=(g,s,x,y,z,t,a,c='#fff',end=1e9)=>{const p=pop(t,a);txt(g,s,x,y,z,c,p.a*(1-P(t,end,end+.25)),'center',p.s)};
// 8 inside
function s8(g,t){bg(g,'#0d3c55');snow(g,t,40,.25,33);const zz=io(P(t,8.6,10.2));const cx=960,cy=540;
 g.save();g.translate(cx,cy);g.scale(1+.02*t+zz*1.5,1+.02*t+zz*1.5);g.translate(-cx-zz*390,-cy);
 const cyl=(x0,x1,r,stops,edge)=>{g.fillStyle=lg(g,0,cy-r,0,cy+r,...stops);g.beginPath();g.moveTo(x0,cy-r);g.lineTo(x1,cy-r);g.ellipse(x1,cy,r*.3,r,0,-Math.PI/2,Math.PI/2);g.lineTo(x0,cy+r);g.closePath();g.fill();g.fillStyle=edge;g.beginPath();g.ellipse(x1,cy,r*.3,r,0,0,TAU);g.fill()};
 const pe=(a,to)=>L(1560,to,io(P(t,a,a+1.1)));
 const fx=1650;for(let i=0;i<8;i++){const yy=cy-21+i*6;g.save();g.globalCompositeOperation='lighter';g.strokeStyle=['#7eeaff','#ffd08a','#9dffcf','#ff9fb8'][i%4];g.lineWidth=2.4;g.shadowColor=CY;g.shadowBlur=14*P(t,8.6,9.6);g.globalAlpha=.45+.55*P(t,8.4,9.4);g.beginPath();g.moveTo(900,yy);g.bezierCurveTo(1250,yy,1400,cy+(yy-cy)*2.2,fx+40*R(i),cy+(yy-cy)*(3+R(i)));g.stroke();g.restore()}
 cyl(-900,pe(7.6,1130),34,[[0,'#e8f4f8'],[.4,'#a9c7d2'],[1,'#3a5a66']],'#cfe3ea');
 cyl(-900,pe(6.1,960),72,[[0,'#ffc48a'],[.35,'#d9783a'],[1,'#5b270d']],'#f0a164');
 {const x1=pe(4.5,760);cyl(-900,x1,120,[[0,'#dfe8ec'],[.4,'#8fa3ad'],[1,'#2b3a42']],'#5f747f');g.save();g.beginPath();g.rect(-900,cy-120,x1+900,240);g.clip();g.strokeStyle='#1e2c33aa';g.lineWidth=4;for(let x=-1100;x<x1+80;x+=34){g.beginPath();g.moveTo(x,cy+120);g.bezierCurveTo(x+20,cy+30,x+60,cy-30,x+90,cy-120);g.stroke()}g.restore();for(let i=0;i<20;i++){const a=i/20*TAU;g.fillStyle='#c9d6dc';g.beginPath();g.ellipse(x1+Math.cos(a)*32,cy+Math.sin(a)*106,5,12,0,0,TAU);g.fill()}}
 cyl(-900,pe(1.4,520),170,[[0,'#4d6470'],[.3,'#23343d'],[1,'#060d12']],'#0d1a21');
 g.restore();
 key(g,'ARMOUR',960,200,190,t,2.5,'#fff',5.9);const q=P(t,9.2,9.7);if(q>0){g.fillStyle=`rgba(1,8,16,${.45*q})`;g.fillRect(0,0,W,H)}key(g,'GLASS',960,250,260,t,9.25,CY,10.6);key(g,'THIN AS A HAIR',960,250,220,t,10.9)}
// 9 laser + atlantic
const AZ=(g,t,z=2.5,cx=720,cy=430)=>{g.translate(960,540);g.scale(z,z);g.translate(-cx,-cy);g.drawImage(mapC,0,0)};
const ATL=samp(C(NY,[-50,45],UKC)).map(q=>pj(q));
function s9(g,t){const m=io(P(t,17.55,18.15));if(m<1){g.save();g.globalAlpha=1-m;bg(g,'#0a2c42');const y0=560,h=84;
  g.fillStyle=lg(g,0,y0-h,0,y0+h,[0,'#8fe6ff30'],[.5,'#bdf3ff16'],[1,'#8fe6ff30']);g.fillRect(420,y0-h,1560,2*h);g.strokeStyle='#aeeeff';g.lineWidth=5;for(const d of[-h,h]){g.beginPath();g.moveTo(420,y0+d);g.lineTo(1960,y0+d);g.stroke()}
  g.save();g.beginPath();g.rect(420,y0-h,1560,2*h);g.clip();g.globalCompositeOperation='lighter';const on=P(t,14.35,14.5);const zig=x=>{const p=((x-420)/210)%2;return y0+(p<1?L(-h,h,p):L(h,-h,p-1))*.97};
  if(on>0){curveLine(g,zig,420,L(420,1960,P(t,14.4,15.3)),'#1d7fa6',5,0,6);for(let i=0;i<9;i++){const hd=420+(t-14.4)*1350-i*230-(R(i)*90);const hh=((hd-420)%2070+2070)%2070+420;if(hd<420)continue;curveLine(g,zig,Math.max(420,hh-120),Math.min(1960,hh),i%3==2?'#ffd08a':'#e6fdff',13,26,6);glow(g,hh,zig(Math.max(420,hh)),90,i%3==2?AM:CY,.9)}}g.restore();
  g.fillStyle=lg(g,0,430,0,690,[0,'#d9e6ec'],[1,'#50707e']);rr(g,90,450,270,220,26);g.fill();g.fillStyle='#22404d';g.fillRect(360,505,60,110);const fl=on*(Math.sin(t*26)>-.2?1:.25);glow(g,420,560,260,CY,fl);g.fillStyle=fl>.5?'#fff':'#5a8b9c';g.beginPath();g.arc(225,560,46,0,TAU);g.fill();
  key(g,'LASER',960,290,210,t,14.4,'#fff',15.6);if(t>15.85)[[0,700],[1,1060],[2,1420]].forEach(([k,x],i)=>{const q=P(t,15.9+i*.16,16.35+i*.16);g.save();g.globalAlpha*=q;icon(g,k,x,290,back(q));g.restore()});g.restore()}
 if(m>0){g.save();g.globalAlpha=m;g.save();AZ(g,t,2.55+.05*(t-18));g.globalCompositeOperation='lighter';g.globalAlpha=m*.35;line(g,ATL,1,'#22b8e6',8);g.globalAlpha=m;line(g,ATL,1,'#8bf0ff',2.2);const f=io(P(t,18.4,20.5)),k=Math.floor(f*(ATL.length-1));for(let i=0;i<14;i++){const q=ATL[Math.max(0,k-i*2)];if(f>0)glow(g,q[0],q[1],20-i,i?CY:'#ffffff',1-i/14)}[ATL[0],ATL[ATL.length-1]].forEach((q,i)=>{const on=i?P(t,20.3,20.7):1;glow(g,q[0],q[1],30,AM,on);g.fillStyle='#ffd99a';g.beginPath();g.arc(q[0],q[1],5,0,TAU);g.fill();if(i&&on>0){g.strokeStyle=AM;g.lineWidth=2;g.globalAlpha=m*(1-P(t,20.4,21.3));g.beginPath();g.arc(q[0],q[1],8+50*P(t,20.4,21.3),0,TAU);g.stroke();g.globalAlpha=m}});g.restore();g.restore()}}
// 10 fade
function s10(g,t){g.fillStyle='#020a14';g.fillRect(0,0,W,H);const y=600;g.strokeStyle='#14394a';g.lineWidth=60;g.beginPath();g.moveTo(-20,y);g.lineTo(1940,y);g.stroke();g.strokeStyle='#0a2230';g.lineWidth=44;g.stroke();
 const dim=x=>Math.exp(-Math.max(0,x-120)/520);g.save();g.globalCompositeOperation='lighter';
 for(let i=0;i<8;i++){const x=((t*430+i*270)%2160)-100,a=dim(x);glow(g,x,y,60+190*a,CY,a);g.strokeStyle='#e6fdff';g.globalAlpha=a;g.lineWidth=5+17*a;g.lineCap='round';g.beginPath();g.moveTo(x-30-70*a,y);g.lineTo(x,y);g.stroke();g.globalAlpha=1}
 const k=P(t,25.2,28.2);for(let i=0;i<32;i++){const x=90+i*56,a=dim(x),q=out(P(k,i/42,i/42+.2));g.fillStyle=lg(g,0,960,0,960-230*a,[0,'#0e4a62'],[1,a>.35?'#7eeaff':'#ff8a5c']);g.globalAlpha=.9*q;const h=(18+215*a)*q*(1+.05*Math.sin(t*6+i));g.fillRect(x,960-h,34,h)}g.restore();
 key(g,'LIGHT FADES',960,300,270,t,23.85)}
// 11 repeaters
function profile(g,t,o={}){g.drawImage(PROF,0,0);curveLine(g,fy,200,1720,'#062230',13);curveLine(g,fy,200,1720,o.col||'#5fe6ff',5,16);station(g,150,274,o.st1??.4);station(g,1770,274,o.st2??.4)}
const repX=i=>300+i*(1320/23);
function s11(g,t){const z=io(P(t,36.0,36.7));if(z<1){g.save();g.globalAlpha=1-z;const pz=io(P(t,34.3,35.2));g.drawImage(PL[1],-(t-29.8)*30-100,0);snow(g,t,70,.5,12);
  const f=x=>L(640,700,pz)+26*Math.sin(x*.0026+.5);const s=L(1.35,.62,pz);
  const cen=pz>0?[960-1000*0,960]:[960];g.save();
  tube(g,f,-60,1980,L(92,44,pz),t,{n:1,sp:0,gl:.12});const X0=[960-1300,960-650,960,960+650,960+1300].map(x=>x-960);const slide=L(900,0,out(P(t,29.8,30.7)));
  // pulses: dim before a repeater, bright after
  const per=L(1700,650,pz);for(let i=0;i<9;i++){const x=((t*620+i*300)%2700)-350;const rel=(((x-960)%per)+per)%per/per;const a=.10+.95*Math.exp(-rel*3);glow(g,x,f(x),50+130*a*s,CY,a);g.save();g.globalAlpha=a;g.strokeStyle='#e9feff';g.lineWidth=(4+14*a)*s;g.lineCap='round';g.beginPath();g.moveTo(x-90*s,f(x-90*s));g.lineTo(x,f(x));g.stroke();g.restore()}
  const ps=pz>0?[-1,0,1]:[0];ps.forEach(k=>{const x=960+k*650+slide;g.save();if(k)g.globalAlpha*=pz;repeater(g,x,f(x),s,.5+.5*Math.sin(t*9+k));g.restore()});g.restore();
  key(g,'REPEATER',960,300,250,t,30.9,'#fff',34.2);g.restore()}
 if(z>0){g.save();g.globalAlpha=z;profile(g,t);let c=0;for(let i=0;i<24;i++){const q=P(t,36.8+i*.055,37.1+i*.055);if(q<=0)continue;const x=repX(i);glow(g,x,fy(x),46,CY,q);g.fillStyle='#e9feff';g.save();g.translate(x,fy(x));g.scale(back(q),back(q));rr(g,-13,-8,26,16,6);g.fill();g.restore()}
  key(g,'DOZENS',960,520,250,t,37.3,'#fff',38.7);key(g,'$200,000 EACH',960,510,195,t,39.0,AM);g.restore()}}
// 12 power
function bolt(g,x,y,s,c=AM){g.save();g.translate(x,y);g.scale(s,s);glow(g,0,0,120,c,.7);g.fillStyle=c;g.beginPath();g.moveTo(12,-70);g.lineTo(-38,12);g.lineTo(-4,12);g.lineTo(-14,70);g.lineTo(38,-14);g.lineTo(4,-14);g.closePath();g.fill();g.restore()}
function s12(g,t){const m=io(P(t,46.75,47.45));if(m<1){g.save();g.globalAlpha=1-m;g.drawImage(PL[0],-300-(t-41)*12,0);g.fillStyle='rgba(0,6,14,.55)';g.fillRect(0,0,W,H);snow(g,t,90,.6,44);const f=x=>830+20*Math.sin(x*.003);tube(g,f,-60,1980,54,t,{n:0,gl:.08});repeater(g,960,f(960),.85,.25*Math.max(0,Math.sin(t*20))*(R(Math.floor(t*9))>.5?1:0));
  const b=P(t,41.9,42.3);if(b>0){g.globalAlpha=(1-m)*b;bolt(g,960,470,1.9*back(b))}const q=back(P(t,45.2,45.7));if(q>0){g.save();g.globalAlpha=(1-m);g.fillStyle='rgba(0,6,14,.0)';g.translate(1420,440);g.scale(q*1.35,q*1.35);g.fillStyle='#eef4f6';rr(g,-90,-90,180,180,24);g.fill();g.fillStyle='#22404d';rr(g,-44,-40,18,52,6);g.fill();rr(g,26,-40,18,52,6);g.fill();g.beginPath();g.arc(0,42,14,0,TAU);g.fill();g.strokeStyle='#ff5a4a';g.lineWidth=20;g.lineCap='round';const x=P(t,45.7,46.1);g.beginPath();g.moveTo(-104,-104);g.lineTo(-104+208*x,-104+208*x);g.stroke();g.restore()}g.restore()}
 if(m>0){g.save();g.globalAlpha=m;const p1=P(t,49.8,50.4),fl=io(P(t,52.2,54)),rt=P(t,56.8,58.8),all=io(P(t,59.4,60.2));profile(g,t,{st1:L(.2,1,p1),st2:L(.2,1,P(t,53.6,54.2)),col:'#3f8fa8'});
  if(all>0){g.save();g.globalAlpha=m*all*.42;g.globalCompositeOperation='lighter';g.fillStyle=lg(g,0,290,0,880,[0,'#ffb547'],[1,'#7a4300']);g.beginPath();g.moveTo(200,290);for(let x=200;x<=1720;x+=12)g.lineTo(x,fy(x));g.lineTo(1720,290);g.fill();g.restore()}
  if(fl>0){curveLine(g,fy,200,200+1520*fl,AM,8,26);for(let i=0;i<16;i++){const u=((i/16+t*.22)%1);if(u<fl)glow(g,200+1520*u,fy(200+1520*u),44,AM,.9)}for(let i=0;i<24;i++){const x=repX(i);if((x-200)/1520<fl){g.fillStyle='#fff';g.beginPath();g.arc(x,fy(x),7,0,TAU);g.fill()}}}
  if(rt>0)for(let r=0;r<4;r++){g.save();g.globalAlpha=m*.85;g.strokeStyle='#ffd08a';g.lineWidth=6;g.lineCap='round';g.setLineDash([34,30]);g.lineDashOffset=t*190;const y=x=>345+r*(20+70*Math.min(1,Math.sin(cl((x-190)/1540)*Math.PI)*1.35))+8*Math.sin(x*.01+t*2+r);const xe=1700-1480*io(P(rt,r*.08,.7+r*.1));g.beginPath();for(let x=1700;x>=xe;x-=12)x==1700?g.moveTo(x,y(x)):g.lineTo(x,y(x));g.stroke();g.restore()}
  key(g,'10,000 VOLTS',960,520,250,t,53.0,AM,56.5);key(g,'THE OCEAN',960,560,290,t,59.75,'#fff');g.restore()}}
// 13 laying
function s13(g,t){sky(g,t,420);const S=420;const mv=io(P(t,67.6,68.6)),d=Math.max(0,t-67.7);const zo=io(P(t,67.0,67.9));
 g.save();surf(g,t,S);g.restore();const bed=x=>945+14*Math.sin((x+d*120)*.006);
 g.fillStyle=lg(g,0,900,0,H,[0,'#164c55'],[1,'#04141c']);g.beginPath();g.moveTo(0,H);for(let x=0;x<=W;x+=12)g.lineTo(x,bed(x)+6);g.lineTo(W,H);g.fill();snow(g,t,30,.3,8);
 const sx=L(960,1180,zo),sc=L(1.45,.95,zo),sy=S-40+L(20,0,zo)+6*Math.sin(t*1.7);
 if(zo>0){const ex=sx-335*sc,ey=sy-84*sc;const bot=180+0*d;g.save();g.globalAlpha=zo;const pts=[];const u=out(P(t,67.8,69.6));for(let i=0;i<=60;i++){const k=i/60;pts.push([ex-(ex-bot)*Math.pow(k,1.0),ey+(bed(bot)-ey)*(1-Math.pow(1-k,2.6))])}
  const n=Math.floor(60*u);g.strokeStyle='#8df0ff';g.lineWidth=8;g.shadowColor=CY;g.shadowBlur=22;g.lineCap='round';g.beginPath();for(let i=0;i<=n;i++)i?g.lineTo(...pts[i]):g.moveTo(...pts[i]);g.stroke();if(u>=1){curveLine(g,bed,0,bot+4,'#8df0ff',8,22)}
  for(let i=0;i<5;i++){const k=((t*.35+i/5)%1)*u;const p=pts[Math.floor(k*60)];glow(g,p[0],p[1],34,'#ffffff',.6)}g.restore()}
 ship(g,sx,sy,sc,{tank:P(t,64.3,66.6)*(1-.35*P(t,68,72))});
 // front waves
 g.save();g.globalAlpha=.55;g.fillStyle='#1b86a5';g.beginPath();g.moveTo(0,S+70);for(let x=0;x<=W;x+=16)g.lineTo(x,S+28+7*Math.sin(x*.014-t*2.6-d));g.lineTo(W,S+70);g.fill();g.restore()}
// 14 route
const CONT=mk();{const g=CONT.getContext('2d');g.fillStyle='#062a3d';g.fillRect(0,0,W,H);const h=(x,y)=>Math.sin(x*.0031+1)*Math.cos(y*.0042)+.6*Math.sin(x*.0062-y*.005+2)+.35*Math.sin(y*.011+x*.004);const im=g.getImageData(0,0,W,H),d=im.data;for(let y=0;y<H;y++)for(let x=0;x<W;x++){const v=(h(x,y)+2)/4,b=v*13,f=b-Math.floor(b);const l=f<.045||f>.972?1:0;const s=Math.floor(b)/13;const i=(y*W+x)*4;d[i]=3+s*16+l*18;d[i+1]=24+s*62+l*46;d[i+2]=40+s*74+l*52}g.putImageData(im,0,0)}
function anchor(g,x,y,s,c='#fff'){g.save();g.translate(x,y);g.scale(s,s);g.strokeStyle=c;g.lineWidth=13;g.lineCap='round';g.beginPath();g.arc(0,-62,14,0,TAU);g.moveTo(0,-46);g.lineTo(0,62);g.moveTo(-32,-24);g.lineTo(32,-24);g.moveTo(-56,14);g.quadraticCurveTo(-46,62,0,64);g.quadraticCurveTo(46,62,56,14);g.stroke();g.fillStyle=c;for(const d of[-1,1]){g.beginPath();g.moveTo(d*56,-4);g.lineTo(d*76,26);g.lineTo(d*38,24);g.fill()}g.restore()}
function fish(g,x,y,s,c='#fff'){g.save();g.translate(x,y);g.scale(s,s);g.fillStyle=c;g.beginPath();g.ellipse(-6,0,54,28,0,0,TAU);g.fill();g.beginPath();g.moveTo(38,0);g.lineTo(78,-28);g.lineTo(78,28);g.fill();g.fillStyle='#7a2318';g.beginPath();g.arc(-36,-6,6,0,TAU);g.fill();g.restore()}
function s14(g,t){g.drawImage(CONT,0,0);const Z=[[560,360,190,74.9],[960,740,200,76.6],[1380,350,195,77.9]];
 Z.forEach(([x,y,r,a],k)=>{const q=back(P(t,a,a+.45));if(q<=0)return;glow(g,x,y,r*1.5*q,'#ff5a4a',.35);g.save();g.translate(x,y);g.scale(q,q);g.fillStyle='#c5392c55';g.strokeStyle='#ff7a66';g.lineWidth=5;g.setLineDash([18,14]);g.lineDashOffset=-t*20;g.beginPath();g.arc(0,0,r,0,TAU);g.fill();g.stroke();g.setLineDash([]);if(k==0){g.strokeStyle='#fff';g.lineWidth=13;g.lineJoin='round';g.beginPath();[[-110,-40],[-50,10],[-20,-46],[30,40],[60,-10],[112,36]].forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));g.stroke()}if(k==1)fish(g,0,0,1.5);if(k==2)anchor(g,0,0,1.35);g.restore()});
 const f=x=>540+250*Math.sin((x-160)/1600*Math.PI*3)*Math.min(1,(x-60)/250,(1880-x)/250);const e=L(80,1840,P(t,72.5,79.2));g.save();curveLine(g,f,80,e,'#052030',18);curveLine(g,f,80,e,'#8df0ff',8,26);glow(g,e,f(e),80,CY);g.fillStyle='#fff';g.beginPath();g.arc(e,f(e),12,0,TAU);g.fill();g.restore()}
// 15 burial, deep
function s15b(g,t){s15(g,t,1)}
function s15(g,t,pan=0){const dx=pan*1920;
 g.save();g.translate(-dx,0);
 // near shore
 if(dx<1920){g.fillStyle=lg(g,0,0,0,H,[0,'#1e90ae'],[.6,'#0b5670'],[1,'#0a3a4b']);g.fillRect(0,0,W+4,H);for(let i=0;i<8;i++){g.save();g.globalAlpha=.1;g.fillStyle=lg(g,0,0,0,720,[0,'#dff'],[1,'#dff0']);const x=R(i+21)*W+30*Math.sin(t+i);g.beginPath();g.moveTo(x,0);g.lineTo(x+110,0);g.lineTo(x+320,720);g.lineTo(x-20,720);g.fill();g.restore()}
  const y0=640;g.fillStyle=lg(g,0,y0,0,H,[0,'#c9a56b'],[.12,'#8d7049'],[1,'#2b2419']);g.fillRect(0,y0,W+4,H);for(let i=0;i<500;i++){g.globalAlpha=.2;g.fillStyle=R(i)>.5?'#fff1cc':'#3b2c18';g.beginPath();g.arc(R(i*3+2)*W,y0+8+R(i*5+2)*430,1.5+4*R(i*7),0,TAU);g.fill()}g.globalAlpha=1;
  const px=L(250,1500,P(t,80.4,84.6)),yc=800;tube(g,x=>yc,-60,px,L(56,60,1),t,{n:5,gl:.25});
  // armour bands
  g.save();g.beginPath();g.rect(-60,yc-32,px+60,62);g.clip();g.strokeStyle='#d5dee299';g.lineWidth=7;for(let x=-60;x<px+40;x+=26){g.beginPath();g.moveTo(x,yc+34);g.lineTo(x+26,yc-34);g.stroke()}g.restore();
  g.strokeStyle='#0d2a36';g.lineWidth=52;g.lineCap='round';g.beginPath();g.moveTo(px,yc);g.bezierCurveTo(px+90,yc-10,px+110,y0-60,px+220,y0-90);g.stroke();g.strokeStyle='#5fb7cd';g.lineWidth=12;g.stroke();
  g.save();g.translate(px+150,y0);g.fillStyle='#f0a92e';rr(g,-150,-150,330,96,18);g.fill();g.fillStyle='#1c343f';rr(g,-170,-60,370,60,30);g.fill();g.fillStyle='#8aa4b0';for(let i=0;i<5;i++){g.beginPath();g.arc(-135+i*75,-30,18,0,TAU);g.fill()}g.fillStyle='#d6e2e7';g.beginPath();g.moveTo(-150,-60);g.lineTo(-90,-60);g.lineTo(-130,190);g.lineTo(-170,190);g.fill();g.fillStyle='#e9feff';g.beginPath();g.arc(150,-110,16,0,TAU);g.fill();g.restore();for(let i=0;i<26;i++){const a=(t*1.4+R(i))%1;g.globalAlpha=.4*(1-a);g.fillStyle='#d7b57c';g.beginPath();g.arc(px-20-a*180+60*R(i*3),y0-a*110*R(i*5)-6,14+40*a,0,TAU);g.fill()}g.globalAlpha=1;
  key(g,'BURIED',960,300,240,t,82.6)}
 // deep
 g.translate(1920,0);if(dx>0){g.drawImage(PL[0],-200,0);g.fillStyle='rgba(0,4,12,.45)';g.fillRect(0,0,W,H);snow(g,t,110,.7,71);const fall=io(P(t,86.3,88.5));const f=x=>L(120+260*Math.pow((x-960)/1100,2)*-1,892,fall)+16*Math.sin(x*.0042+1)*fall+34*(1-fall)*Math.sin(x*.004+t);tube(g,f,-80,2000,40,t,{n:6,sp:.16,gl:.4});const pf=P(t,88.35,89.8);if(pf>0&&pf<1)for(let i=0;i<34;i++){g.globalAlpha=.28*(1-pf);g.fillStyle='#8fb9b5';g.beginPath();g.arc(R(i)*W,905-pf*60*R(i*3),16+50*pf*R(i*5),0,TAU);g.fill()}g.globalAlpha=1;
  const dk=P(t,91.2,92.2);g.fillStyle=`rgba(0,3,9,${.5*dk})`;g.fillRect(0,0,W,H);if(dk>0)for(let i=0;i<6;i++){const u=((i/6+t*.16)%1),x=-80+2080*u;glow(g,x,f(x),130,CY,.8*dk)}
  const n=Math.round(25*out(P(t,92.6,93.8)));key(g,Math.max(1,n)+' YEARS',960,430,300,t,92.6)}g.restore()}

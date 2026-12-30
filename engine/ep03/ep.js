// ===== Episode 3 look: tropical paper cut-out, daylight =====
const INK='#17332f',CR='#fbf0d9',COR='#ef5b3c',MUS='#f2b134',TEA='#1c9c95',DEP='#0f5e66',JU='#2f7d4f',JD='#1f5c3d',EAR='#b9744a',SND='#ecd0a0',STL='#8a9a96';
const E=(t,a,d=.8)=>io(P(t,a,a+d)),B=(t,a,d=.45)=>back(P(t,a,a+d));
const sh=(g,k=1)=>{g.shadowColor='rgba(20,40,34,.30)';g.shadowBlur=16*k;g.shadowOffsetY=7*k};const ns=g=>{g.shadowColor='transparent';g.shadowBlur=0;g.shadowOffsetY=0};
function T(g,s,x,y,z,c=INK,a=1,al='center',sc=1){if(a<=0)return;g.save();g.globalAlpha*=a;g.translate(x,y);g.scale(sc,sc);g.font=z+'px Bebas';g.textAlign=al;g.textBaseline='middle';g.lineJoin='round';sh(g);g.strokeStyle=CR;g.lineWidth=z*.17;g.strokeText(s,0,0);ns(g);g.fillStyle=c;g.fillText(s,0,0);g.restore()}
const K=(g,s,x,y,z,t,a,c=INK,end=1e9,al='center')=>{const p=pop(t,a);T(g,s,x,y,z,c,p.a*(1-P(t,end,end+.22)),al,p.s)};
function pc(g,c,f,k=1){g.save();sh(g,k);g.fillStyle=c;g.beginPath();f();g.fill();g.restore()}
const box=(g,c,x,y,w,h,r=0,k=1)=>pc(g,c,()=>g.roundRect(x,y,w,h,r),k);
const ci=(g,c,x,y,r,k=1)=>pc(g,c,()=>g.arc(x,y,Math.max(0,r),0,TAU),k);
function sky(g,a='#bfe6df',b='#fdf1d6'){g.fillStyle=lg(g,0,0,0,H,[0,a],[.75,b]);g.fillRect(0,0,W,H)}
function cream(g,c='#f7e6c4'){g.fillStyle=rg(g,960,500,1300,[0,CR],[1,c]);g.fillRect(0,0,W,H);g.save();g.globalAlpha*=.05;g.fillStyle=INK;for(let y=0;y<14;y++)for(let x=0;x<25;x++){g.beginPath();g.arc(x*80+(y%2)*40,y*80+20,4,0,TAU);g.fill()}g.restore()}
const sun=(g,x,y,r,c='#ffd166')=>{ci(g,'#ffe6a3',x,y,r*1.35,.6);ci(g,c,x,y,r,.6)};
function cloud(g,x,y,s,c='#fffaf0'){pc(g,c,()=>{for(const [a,b,r] of [[-90,10,55],[-30,-25,75],[50,-10,65],[110,18,45]]){g.moveTo(x+a*s+r*s,y+b*s);g.arc(x+a*s,y+b*s,r*s,0,TAU)}g.rect(x-100*s,y+10*s,220*s,52*s)})}
function rain(g,t,x0,x1,y0,y1,n=90,a=.7){g.save();g.globalAlpha*=a;g.strokeStyle='#2c8fae';g.lineWidth=5;g.lineCap='round';g.beginPath();for(let i=0;i<n;i++){const x=L(x0,x1,R(i*3)),h=y1-y0,y=y0+((R(i*7)*h+t*900)%h);g.moveTo(x,y);g.lineTo(x-7,Math.min(y1,y+34))}g.stroke();g.restore()}
function hills(g,y,amp,c,s,k=1){pc(g,c,()=>{g.moveTo(-20,H+20);for(let x=-20;x<=W+20;x+=12)g.lineTo(x,y-amp*(.55*Math.sin(x*.0035+s)+.3*Math.sin(x*.0085+s*2.3)+.15*Math.sin(x*.021+s*4)));g.lineTo(W+20,H+20)},k)}
function water(g,x,y,w,b,t,c=TEA,a=1){if(b<=y)return;g.save();g.globalAlpha*=a;g.fillStyle=lg(g,0,y,0,b,[0,c],[1,DEP]);g.beginPath();g.moveTo(x,b);for(let q=0;q<=w;q+=Math.max(8,w/60))g.lineTo(x+q,y+4*Math.sin((x+q)*.02+t*2.4));g.lineTo(x+w,y);g.lineTo(x+w,b);g.fill();g.strokeStyle='#d9fff4aa';g.lineWidth=5;g.beginPath();for(let q=0;q<=w;q+=Math.max(8,w/60))g.lineTo(x+q,y+4*Math.sin((x+q)*.02+t*2.4));g.stroke();g.restore()}
function palm(g,x,y,s,t=0,k=0){g.save();g.translate(x,y);g.scale(s,s);g.strokeStyle='#8a5a34';g.lineWidth=16;g.lineCap='round';g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(18,-80,6,-150);g.stroke();g.translate(6,-150);for(let i=0;i<7;i++){g.save();g.rotate(-Math.PI+i/6*Math.PI+.05*Math.sin(t*1.3+i+k));pc(g,i%2?JU:JD,()=>{g.moveTo(0,0);g.quadraticCurveTo(55,-42,112,10);g.quadraticCurveTo(52,-8,0,0)},.4);g.restore()}g.restore()}
function tree(g,x,y,s,c=JU){g.save();g.translate(x,y);g.scale(s,s);box(g,'#7a5030',-7,-50,14,54,3,.3);ci(g,c,0,-85,44,.5);ci(g,c,-32,-62,32,.3);ci(g,c,32,-62,32,.3);g.restore()}
const BX=['#ef5b3c','#f2b134','#1c9c95','#fbf0d9','#3f6fa8'];
// origin: waterline centre; hull -300..300
function ship(g,x,y,s,o={}){g.save();g.translate(x,y+(o.t?3*Math.sin(o.t*1.7+x*.01):0));g.scale(s*(o.dir||1),s);const h=o.h||'#c8432b';
 if(o.old){box(g,'#fbf0d9',-90,-130,230,72,6,.5);g.fillStyle=INK;for(let i=0;i<6;i++)g.fillRect(-74+i*36,-108,20,20);for(const q of [-20,60]){box(g,COR,q-20,-226,40,98,4,.5);g.fillStyle=INK;g.fillRect(q-20,-226,40,18)}g.strokeStyle='#8a5a34';g.lineWidth=9;g.beginPath();g.moveTo(-210,-60);g.lineTo(-210,-230);g.moveTo(230,-60);g.lineTo(230,-230);g.stroke();for(let i=0;i<4;i++){const u=((o.t||0)*.35+i/4)%1;g.save();g.globalAlpha*=.45*(1-u);ci(g,'#8d9a94',-30-u*90,-240-u*70,16+u*30,0);g.restore()}}
 else if(o.gas){for(let i=0;i<4;i++)ci(g,i%2?'#fff7e6':'#ffe9c2',-195+i*108,-78,50,.5);box(g,'#fbf0d9',214,-190,62,140,6,.5);box(g,INK,220,-176,50,16,3,0);box(g,MUS,232,-232,26,44,3,.4)}
 else{const n=o.n??5;for(let c=0;c<9;c++)for(let r=0;r<n-(R(c*3+7)>.7?1:0);r++){const q=o.load!=null?(c*n+r<o.load*9*n):1;if(!q)continue;g.fillStyle=BX[Math.floor(R(c*5+r*11)*5)];g.fillRect(-268+c*52,-58-(r+1)*30,49,27);g.fillStyle='#0002';g.fillRect(-268+c*52,-58-(r+1)*30+21,49,6)}box(g,'#fffaf0',206,-230,56,176,6,.5);box(g,INK,200,-222,68,18,3,0);box(g,COR,222,-268,24,40,3,.4)}
 pc(g,h,()=>{g.moveTo(-300,-62);g.lineTo(312,-70);g.quadraticCurveTo(296,10,262,46);g.lineTo(-276,46);g.quadraticCurveTo(-304,0,-300,-62)});g.save();g.fillStyle=INK;g.beginPath();g.moveTo(-293,14);g.lineTo(285,14);g.lineTo(262,46);g.lineTo(-276,46);g.closePath();g.fill();g.fillStyle='#fff3';g.fillRect(-298,-58,600,8);g.restore();g.restore()}
const coin3=(g,x,y,s,sq=1)=>coin(g,x,y,s,sq);
function bill(g,x,y,s=1){g.save();g.translate(x,y);g.scale(s,s);box(g,'#5fae7c',-70,-36,140,72,8,.5);ci(g,'#e9f6df',0,0,24,0);g.fillStyle=JD;g.font='40px Bebas';g.textAlign='center';g.textBaseline='middle';g.fillText('$',0,3);g.restore()}
// ---- map of the Americas
const pm=geoNaturalEarth1().rotate([88,0]).center([0,-7]).scale(465).translate([960,540]);
const wmap=mk();{const g=wmap.getContext('2d');g.fillStyle='#8fd0c8';g.fillRect(0,0,W,H);const p=geoPath(pm,g);g.strokeStyle='#ffffff40';g.lineWidth=2;g.beginPath();p(geoGraticule10());g.stroke();g.save();sh(g);g.fillStyle='#f3dfae';g.beginPath();p(land);g.fill();g.restore();g.strokeStyle='#c9a765';g.lineWidth=2.5;g.beginPath();p(land);g.stroke()}
const M=a=>samp(a).map(q=>pm(q));
const NY=[-73.6,40.2],SF=[-123,37.6];
const RL=M([NY,[-60,28],[-38,8],[-33,-6],[-37,-20],[-52,-40],[-63,-54],[-68,-57],[-77,-53],[-77,-35],[-74,-18],[-84,-3],[-100,10],[-113,21],[-122,33],SF]);
const RC=M([NY,[-73.5,28],[-74.2,20],[-79.9,9.5],[-79.4,8.6],[-81,6.6],[-90,10],[-105,17],[-114,25],[-122,34],SF]);
const PAN=pm([-79.7,9.1]);
const at=(r,u)=>r[Math.max(0,Math.min(r.length-1,Math.floor(u*(r.length-1))))];
const mapin=(g,z,cx,cy)=>{g.translate(960,540);g.scale(z,z);g.translate(-cx,-cy);g.drawImage(wmap,0,0)};
const route=(g,r,f,c,w=9)=>{g.save();g.lineCap='round';g.lineJoin='round';line(g,r,f,CR,w*2);line(g,r,f,c,w);g.restore()};
const dot=(g,p,c,r=13)=>{ci(g,CR,p[0],p[1],r*1.5);ci(g,c,p[0],p[1],r,0)};
// ---- canal profile
const KF=[[0,-120,820],[.12,390,820],[.18,390,740],[.22,510,740],[.28,510,660],[.32,630,660],[.38,630,580],[.62,1290,580],[.68,1290,660],[.72,1410,660],[.78,1410,740],[.82,1530,740],[.88,1530,820],[1,2060,820]];
const kf=u=>{u=cl(u);for(let i=1;i<KF.length;i++)if(u<=KF[i][0]){const a=KF[i-1],b=KF[i],q=io((u-a[0])/(b[0]-a[0]));return[L(a[1],b[1],q),L(a[2],b[2],q)]}return[2060,820]};
function prof(g,t,u,o={}){sky(g,o.dry?'#f6d9a8':'#bfe6df');sun(g,1560,210,70);if(o.cl)for(let i=0;i<3;i++)cloud(g,((i*760+t*22)%2300)-180,150+40*(i%2),1.1-.15*i,o.cl);
 hills(g,520,70,'#8cc4a0',1.2);hills(g,585,60,'#5da57a',3.1);
 const lv=580+(o.low||0);pc(g,EAR,()=>{g.moveTo(-20,1100);g.lineTo(-20,900);g.lineTo(330,900);g.lineTo(450,900);g.lineTo(450,820);g.lineTo(570,820);g.lineTo(570,740);g.lineTo(690,740);g.lineTo(690,700);g.quadraticCurveTo(960,790,1230,700);g.lineTo(1230,740);g.lineTo(1350,740);g.lineTo(1350,820);g.lineTo(1470,820);g.lineTo(1470,900);g.lineTo(1940,900);g.lineTo(1940,1100)});
 g.fillStyle='#a26039';for(let i=0;i<40;i++){g.beginPath();g.ellipse(R(i)*1920,930+R(i*4)*140,8+R(i*2)*22,5+R(i*6)*8,0,0,TAU);g.fill()}
 const [sx,sy]=kf(u);const lev=(i)=>{const up=i<3,x=up?390+i*120:1290+(i-3)*120,hi=up?740-i*80:580+(i-3)*80,lo=hi+80;const on=Math.abs(sx-x)<4;if(on)return sy;return up?(sx<x?lo:hi):(sx<x?hi:lo)};
 const inlock=u>0&&u<1;if(u>=0&&u<=1&&o.ship!==0)ship(g,sx,sy+2,.17,{t:0,gas:o.gas});
 g.save();g.globalAlpha*=.82;water(g,-20,820,350,900,t);for(let i=0;i<6;i++){const x=(i<3?330:1230-360)+i*120,f=i<3?900-i*80:740+(i-3)*80;water(g,x,lev(i),120,f,t)}water(g,690,lv,540,740,t);water(g,1590,820,350,900,t);g.restore();
 pc(g,EAR,()=>{g.moveTo(690,760);g.lineTo(690,700);g.quadraticCurveTo(960,790,1230,700);g.lineTo(1230,760)},0);
 for(let i=0;i<4;i++)for(const s of [0,1]){const x=s?1230+i*120:330+i*120,top=s?560+Math.max(0,i-1)*80-(i==0?0:0):(800-i*80+0)-40;box(g,STL,x-8,s?(i==0?560:i==1?560:i==2?640:720):(i==0?720:i==1?640:i==2?560:560),16,s?(i==0?180:i==1?180:i==2?180:180):180,4,.4)}
 if(o.lab){T(g,'OCEAN',160,980,80,CR);T(g,'LAKE',960,870,90,CR);T(g,'OCEAN',1770,980,80,CR)}}
// ---- lock chamber cut-away. f: 0..1 fill, sx: ship x, ga/gb gate open 0..1
function lock(g,t,o){sky(g);hills(g,430,50,'#8cc4a0',2);hills(g,480,40,'#5da57a',4.4);const lo=760,hi=470,lv=L(lo,hi,o.f);
 pc(g,'#c9c2b0',()=>g.rect(-20,900,1960,220));pc(g,'#b7ae99',()=>g.rect(1360,640,600,300),.6);g.fillStyle='#a49b86';for(let i=0;i<18;i++)g.fillRect(i*112,1040,70,8);
 const flow=o.flow||0;g.fillStyle=DEP;g.fillRect(620,960,1010,56);g.fillRect(1574,640,56,376);if(flow>0){g.save();g.globalAlpha*=flow;g.strokeStyle='#9ff0e2';g.lineWidth=9;g.lineCap='round';g.setLineDash([40,46]);g.lineDashOffset=-t*300;g.beginPath();g.moveTo(1602,650);g.lineTo(1602,988);g.lineTo(640,988);g.stroke();g.restore()}
 for(let i=0;i<9;i++){const x=660+i*76;g.fillStyle=DEP;g.fillRect(x-9,896,18,70);if(flow>0){g.save();g.globalAlpha*=flow*.8;g.fillStyle='#d9fff4';for(let k=0;k<4;k++){const q=(t*.9+k/4+R(i))%1;g.beginPath();g.arc(x+8*Math.sin(q*9+i),900-q*(900-lv-20),9*(1-q)+3,0,TAU);g.fill()}g.restore()}}
 const sy=o.sx>1500?hi:o.sx<500?lo:lv;ship(g,o.sx,sy,1.05,{t:0,n:4});
 g.save();g.globalAlpha*=.72;water(g,-20,lo,580,900,t);water(g,560,lv,800,900,t);water(g,1360,hi,600,640,t);g.restore();
 const gt=(x,y,h,op)=>{g.save();g.globalAlpha*=1-.86*op;box(g,'#5b6b68',x-20,y,40,h,6);g.fillStyle='#fff3';for(let k=0;k<5;k++)g.fillRect(x-20,y+20+k*h/5,40,6);g.restore()};gt(560,420,480,o.ga);gt(1360,400,500-0,o.gb)}

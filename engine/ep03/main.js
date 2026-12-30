const X=.24,tmp=mk(),tg=tmp.getContext('2d');
const PT=SCN.map(([k,l])=>[OF[k],l]);
const SC=[];PT.forEach(([o,l])=>l.forEach(([f,a,b])=>SC.push([f,o+a,o+b,o])));const END=SC[SC.length-1][2];window.END=END;
const run=(i,g,t)=>{g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.shadowBlur=0;g.setLineDash([]);g.clearRect(0,0,W,H);SC[i][0](g,t-SC[i][3])};
window.draw=t=>{let i=SC.findIndex(s=>t<s[2]);if(i<0)i=SC.length-1;run(i,G,t);const e=SC[i][2];G.setTransform(1,0,0,1,0,0);
 if(i<SC.length-1&&t>e-X){run(i+1,tg,t);G.save();G.globalAlpha=io(P(t,e-X,e));G.drawImage(tmp,0,0);G.restore()}
 const k0=1-t/.35,k1=P(t,END-1.4,END-.2);if(k0>0){G.fillStyle=`rgba(251,240,217,${k0})`;G.fillRect(0,0,W,H)}if(k1>0){G.fillStyle=`rgba(8,26,30,${k1})`;G.fillRect(0,0,W,H)}
 G.save();G.fillStyle=rg(G,960,540,1240,[0,'rgba(60,30,0,0)'],[.66,'rgba(60,30,0,0)'],[1,'rgba(60,30,0,.22)']);G.fillRect(0,0,W,H);G.globalCompositeOperation='overlay';const f=Math.round(t*30);G.translate(-R(1)*300,-R(6)*200);G.scale(4.8,4.8);G.drawImage(noise,0,0);G.restore()};
document.fonts.load('100px Bebas').then(()=>{window.ready=1});

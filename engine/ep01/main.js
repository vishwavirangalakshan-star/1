const X=.24,tmp=mk(),tg=tmp.getContext('2d');
const PT=[[0,[[sA,0,11],[sB,11,21.65],[sC,21.65,29.4],[sD,29.4,36.35],[sE,36.35,53.15],[sF,53.15,66.2],[sG,66.2,71]]],
[71,[[s8,0,13.2],[s9,13.2,21.6],[s10,21.6,29.8],[s11,29.8,41.3],[s12,41.3,61.2],[s13,61.2,72.1],[s14,72.1,79.8],[s15,79.8,84.75],[s15b,84.75,95.5]]]];
if(typeof P3!=='undefined')PT.push([166.5,P3],[O4,P4]);
const SC=[];PT.forEach(([o,l])=>l.forEach(([f,a,b])=>SC.push([f,o+a,o+b,o])));const END=SC[SC.length-1][2];window.END=END;
const run=(i,g,t)=>{g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.shadowBlur=0;g.setLineDash([]);g.clearRect(0,0,W,H);SC[i][0](g,t-SC[i][3])};
window.draw=t=>{let i=SC.findIndex(s=>t<s[2]);if(i<0)i=SC.length-1;run(i,G,t);const e=SC[i][2];G.setTransform(1,0,0,1,0,0);
 if(i<SC.length-1&&t>e-X){run(i+1,tg,t);G.save();G.globalAlpha=io(P(t,e-X,e));G.drawImage(tmp,0,0);G.restore()}
 const k=Math.max(1-t/.4,P(t,END-1.4,END-.2));if(k>0){G.fillStyle=`rgba(0,0,0,${k})`;G.fillRect(0,0,W,H)}
 G.save();G.fillStyle=rg(G,960,540,1200,[0,'rgba(0,0,0,0)'],[.62,'rgba(0,0,0,0)'],[1,'rgba(0,4,10,.6)']);G.fillRect(0,0,W,H);G.globalCompositeOperation='overlay';const f=Math.round(t*30);G.translate(-R(f)*300,-R(f+5)*200);G.scale(4.8,4.8);G.drawImage(noise,0,0);G.restore()};
document.fonts.load('100px Bebas').then(()=>{window.ready=1});

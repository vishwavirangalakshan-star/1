const X=.24,tmp=mk(),tg=tmp.getContext('2d');
const PT=SCN.map(([k,l])=>[OF[k],l]);
const SC=[];PT.forEach(([o,l])=>l.forEach(([f,a,b])=>SC.push([f,o+a,o+b,o])));const END=SC[SC.length-1][2];window.END=END;
const run=(i,g,t)=>{g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.shadowBlur=0;g.setLineDash([]);g.clearRect(0,0,W,H);SC[i][0](g,t-SC[i][3])};
window.draw=t=>{let i=SC.findIndex(s=>t<s[2]);if(i<0)i=SC.length-1;run(i,G,t);const e=SC[i][2];G.setTransform(1,0,0,1,0,0);
 if(i<SC.length-1&&t>e-X){run(i+1,tg,t);G.save();G.globalAlpha=io(P(t,e-X,e));G.drawImage(tmp,0,0);G.restore()}
 const k=Math.max(1-t/.4,P(t,END-1.4,END-.2));if(k>0){G.fillStyle=`rgba(0,0,0,${k})`;G.fillRect(0,0,W,H)}
 G.save();G.fillStyle=rg(G,960,540,1200,[0,'rgba(0,0,0,0)'],[.62,'rgba(0,0,0,0)'],[1,'rgba(0,4,10,.6)']);G.fillRect(0,0,W,H);G.globalCompositeOperation='overlay';const f=Math.round(t*30);G.translate(-R(f)*300,-R(f+5)*200);G.scale(4.8,4.8);G.drawImage(noise,0,0);G.restore()};
document.fonts.load('100px Bebas').then(()=>{window.ready=1});

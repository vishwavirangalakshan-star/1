window.draw=()=>{const g=G;g.setTransform(1,0,0,1,0,0);dusk(g,3,800,.8);glow(g,1300,700,900,'#ffb070',.5);ocean(g,3,820);
 cship(g,1120,900,1.42,{t:0,rock:0,cols:20,rows:9,fill:(c,r)=>c>=9&&c<=13&&r>1?null:defFill(c,r)});front(g,3,960);
 g.save();g.strokeStyle='#fff';g.lineWidth=9;g.setLineDash([26,16]);g.strokeRect(1056,466,384,232);g.restore();
 g.fillStyle=lg(g,0,0,0,460,[0,'rgba(12,8,30,.75)'],[1,'rgba(12,8,30,0)']);g.fillRect(0,0,W,460);
 txt(g,'AIR',1255,590,250,'#fff',1);
 for(let i=0;i<2;i++){txt(g,'WHO PAYS',85,215,295,'#fff',1,'left');txt(g,'FOR THIS?',1010,215,295,GO,1,'left')}
 g.fillStyle=rg(g,960,540,1250,[0,'rgba(0,0,0,0)'],[.75,'rgba(0,0,0,0)'],[1,'rgba(4,0,14,.55)']);g.fillRect(0,0,W,H)};
document.fonts.load('100px Bebas').then(()=>{window.ready=1});

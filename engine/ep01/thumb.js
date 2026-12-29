window.draw=()=>{const g=G;g.setTransform(1,0,0,1,0,0);g.drawImage(PL[0],-300,0);g.fillStyle=lg(g,0,0,W,0,[0,'rgba(0,10,22,.55)'],[1,'rgba(0,10,22,0)']);g.fillRect(0,0,W,H);
 const f=x=>845-Math.pow(cl((x-700)/1300),1.6)*330+20*Math.sin(x*.004);glow(g,1500,620,900,'#1fb6e6',.6);tube(g,f,-80,2000,150,.37,{n:6,sp:.3,gl:.9});
 // price tag
 g.save();g.translate(1500,f(1500)-60);g.rotate(-.12);g.strokeStyle='#e9d6b0';g.lineWidth=9;g.beginPath();g.moveTo(0,60);g.lineTo(0,-60);g.stroke();g.translate(0,-250);g.scale(.92,.92);g.shadowColor='#000c';g.shadowBlur=60;g.fillStyle=lg(g,0,-150,0,190,[0,'#ffd072'],[1,'#f0962a']);g.beginPath();g.moveTo(-370,-170);g.lineTo(370,-170);g.lineTo(370,110);g.lineTo(80,190);g.lineTo(-80,190);g.lineTo(-370,110);g.closePath();g.fill();g.shadowBlur=0;g.fillStyle='#04182a';g.beginPath();g.arc(0,150,18,0,TAU);g.fill();g.font='270px Bebas';g.textAlign='center';g.textBaseline='middle';g.fillStyle='#1c1204';g.fillText('$250M',0,-22);g.restore();
 for(let i=0;i<2;i++){txt(g,'WHO OWNS',70,250,290,'#fff',1,'left');txt(g,'THIS?',70,570,430,AM,1,'left')}
 g.fillStyle=rg(g,960,540,1250,[0,'rgba(0,0,0,0)'],[.7,'rgba(0,0,0,0)'],[1,'rgba(0,4,10,.6)']);g.fillRect(0,0,W,H)};
document.fonts.load('100px Bebas').then(()=>{window.ready=1});

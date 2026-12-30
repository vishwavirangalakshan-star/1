window.draw=()=>{const g=G;g.setTransform(1,0,0,1,0,0);sky(g,'#9fdcd2','#fdf1d6');sun(g,1650,200,110);hills(g,700,90,'#5da57a',2);hills(g,800,60,JU,4);
 water(g,-20,860,1960,1100,1);for(let i=0;i<4;i++)ship(g,-90+i*375,890,.58,{n:4,h:'#3f6fa8'});
 ship(g,1420,640,1.35,{gas:1});g.save();g.strokeStyle=CR;g.lineWidth=22;g.setLineDash([10,44]);g.lineCap='round';g.beginPath();g.moveTo(330,740);g.quadraticCurveTo(560,470,960,560);g.stroke();g.restore();
 g.save();g.globalAlpha=.75;water(g,-20,910,1960,1100,2);g.restore();
 T(g,'$5.3 MILLION',715,200,335,COR);T(g,'TO SKIP THE LINE',560,455,185,INK)};
document.fonts.load('100px Bebas').then(()=>{window.ready=1});

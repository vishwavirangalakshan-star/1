const {execSync}=require('child_process'),fs=require('fs');
fs.writeFileSync('scene.js',['c2','props_old','ep','ep2','ep4','ep5','main'].map(f=>fs.readFileSync(f+'.js','utf8')).join('\n'));execSync('npx -y esbuild scene.js --bundle --minify --outfile=b.js --loader:.json=json',{stdio:'inherit'});
const f=fs.readFileSync('BebasNeue-Regular.ttf').toString('base64');
fs.writeFileSync('p.html',`<style>@font-face{font-family:Bebas;src:url(data:font/ttf;base64,${f})}body{margin:0;background:#000}canvas{display:block}</style><canvas id=c width=1920 height=1080></canvas><script>${fs.readFileSync('b.js','utf8').replace(/<\/script/g,'<\\/script')}</script>`);

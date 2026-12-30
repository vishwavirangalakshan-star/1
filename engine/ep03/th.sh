cat c2.js props_old.js ep.js thumb.js > th/scene.js
NODE_PATH=$PWD/node_modules npx -y esbuild th/scene.js --bundle --minify --outfile=th/b.js --loader:.json=json --log-level=error
node -e "const fs=require('fs');const h=fs.readFileSync('p.html','utf8');const i=h.indexOf('<script>');fs.writeFileSync('th/p.html',h.slice(0,i+8)+fs.readFileSync('th/b.js','utf8').replace(/<\/script/g,'<\\\\/script')+'</script>')"
cd th; NODE_PATH=../node_modules node ../r.js still 0 && ffmpeg -y -loglevel error -i s_0.jpg -vf scale=1280:720:flags=lanczos -q:v 2 thumb.jpg; ls -la thumb.jpg

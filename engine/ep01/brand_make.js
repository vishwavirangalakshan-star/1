const {execSync}=require('child_process'),fs=require('fs'),pp=require('puppeteer-core');
fs.writeFileSync('bs.js',fs.readFileSync('core.js','utf8')+'\n'+fs.readFileSync('brand.js','utf8'));
execSync('npx -y esbuild bs.js --bundle --minify --outfile=bb.js --loader:.json=json',{stdio:'ignore'});
const p=fs.readFileSync('p_video.html','utf8');
fs.writeFileSync('pb.html',p.slice(0,p.indexOf('<script>'))+'<script>'+fs.readFileSync('bb.js','utf8').replace(/<\/script/g,'<\\/script')+'</script>');
(async()=>{const b=await pp.launch({executablePath:process.env.CHROME_PATH,args:['--no-sandbox']});const g=await b.newPage();g.on('pageerror',e=>console.log(e.message));for(const [k,w,h,o] of [[1,800,800,'gears-billions-logo.png'],[2,2560,1440,'gears-billions-banner.png']]){await g.setViewport({width:w,height:h});await g.goto('file://'+process.cwd()+'/pb.html');await g.waitForFunction('window.ready===1');await g.evaluate(k=>draw(k),k);await g.screenshot({path:o})}await b.close()})();

const {chromium}=require('playwright');
const [,,mode,a,b]=process.argv; // "times t1,t2" | "frames start end"
(async()=>{
 const br=await chromium.launch({args:['--allow-file-access-from-files']});
 const pg=await br.newPage({viewport:{width:1080,height:1920}});
 await pg.goto('file://'+__dirname+'/index.html');
 await pg.evaluate(()=>window.ready);
 if(mode==='times'){
   for(const t of a.split(',')){await pg.evaluate(t=>render(+t),t);
     await pg.screenshot({path:`${__dirname}/test/t_${t}.jpg`,type:'jpeg',quality:80});}
 } else {
   for(let i=+a;i<+b;i++){await pg.evaluate(t=>render(t),i/30);
     await pg.screenshot({path:`${__dirname}/frames/f_${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:94});}
 }
 await br.close();
})();

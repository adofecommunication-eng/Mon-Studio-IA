const {chromium}=require('playwright');
// maps short-version time (s) -> v4 timeline time (Told) + extra white flash on the cuts
const CUTS=[5.84,8.45,13.9];
function map(tn){
  if(tn<5.84) return tn+5.34;
  if(tn<8.45) return tn+9.25;
  if(tn<13.9) return tn+21.33;
  return 43.95+(tn-13.9)*2.6;
}
function flash(tn){let f=0;for(const c of CUTS){const d=tn-c;if(d>-0.07&&d<0.28)f=Math.max(f,d<0?(d+.07)/.07:1-d/.28);}return f*0.9;}
const [,,a,b,mode]=process.argv;
(async()=>{
 const br=await chromium.launch({args:['--allow-file-access-from-files']});
 const pg=await br.newPage({viewport:{width:1080,height:1920}});
 await pg.goto('file://'+__dirname+'/index.html?short');
 await pg.evaluate(()=>window.ready);
 const list=mode==='times'?a.split(',').map(Number):null;
 const idx=list?list.map(x=>Math.round(x*30)):Array.from({length:+b-+a},(_,k)=>+a+k);
 for(const i of idx){const tn=i/30;
   await pg.evaluate(([T,f])=>{window.EXTRA_FLASH=f;render(T)},[map(tn),flash(tn)]);
   await pg.screenshot({path:list?`${__dirname}/test/s_${(i/30).toFixed(2)}.jpg`:`${__dirname}/frames15/f_${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:list?80:94});}
 await br.close();
})();

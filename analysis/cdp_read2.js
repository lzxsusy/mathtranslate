const http = require('http');
function get(url){return new Promise((res,rej)=>{http.get(url,r=>{let d='';r.on('data',c=>d+=c);r.on('end',()=>res(d));}).on('error',rej);});}
(async()=>{
  const list = JSON.parse(await get('http://127.0.0.1:9223/json/list'));
  const page = list.find(x=>x.type==='page' && x.url.includes('bananaspace'));
  if(!page){console.log('NO PAGE');return;}
  const ws = new WebSocket(page.webSocketDebuggerUrl);
  await new Promise(r=>ws.onopen=r);
  let id=1;
  const send=(method,params)=>new Promise(res=>{const my=id++;const h=e=>{const m=JSON.parse(e.data);if(m.id===my){ws.removeEventListener('message',h);res(m);}};ws.addEventListener('message',h);ws.send(JSON.stringify({id:my,method,params}));});
  const r = await send('Runtime.evaluate',{expression:'document.title+"\\n"+document.body.innerText',returnByValue:true,awaitPromise:true});
  console.log(r.result?.result?.value?.slice(0,4000));
  ws.close();
})().catch(e=>{console.error(e);process.exit(1)});

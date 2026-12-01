// 通过已通过 Cloudflare 的 Edge 页面调用香蕉空间 MediaWiki API。
const http = require('http');
const fs = require('fs');

function get(url) {
  return new Promise((res, rej) => {
    http.get(url, r => { let d = ''; r.on('data', c => d += c); r.on('end', () => res(d)); }).on('error', rej);
  });
}

(async () => {
  const list = JSON.parse(await get('http://127.0.0.1:9223/json/list'));
  const page = list.find(x => x.type === 'page' && x.url.includes('bananaspace.org'));
  if (!page) throw new Error('no bananaspace page');
  const ws = new WebSocket(page.webSocketDebuggerUrl);
  await new Promise(r => ws.onopen = r);
  let id = 1;
  const send = (method, params) => new Promise(res => {
    const my = id++;
    const h = e => { const m = JSON.parse(e.data); if (m.id === my) { ws.removeEventListener('message', h); res(m); } };
    ws.addEventListener('message', h);
    ws.send(JSON.stringify({ id: my, method, params }));
  });
  const evalJs = async (expr) => {
    const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true });
    if (r.result && r.result.exceptionDetails) throw new Error(JSON.stringify(r.result.exceptionDetails));
    return r.result.result.value;
  };

  const queries = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const out = [];
  for (const q of queries) {
    const url = '/legacy/w/api.php?' + q.params;
    const expr = `fetch(${JSON.stringify(url)}).then(r=>r.text())`;
    let txt;
    try { txt = await evalJs(expr); } catch (e) { out.push({ id: q.id, error: String(e) }); continue; }
    let data; try { data = JSON.parse(txt); } catch (e) { data = { raw: txt.slice(0, 500) }; }
    out.push({ id: q.id, params: q.params, data });
    process.stderr.write(`.${q.id}`);
    await new Promise(r => setTimeout(r, 250));
  }
  fs.writeFileSync(process.argv[3], JSON.stringify(out, null, 1));
  console.log('\nDONE', out.length);
  ws.close();
})().catch(e => { console.error(e); process.exit(1); });

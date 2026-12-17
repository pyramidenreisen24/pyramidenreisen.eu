import { spawn } from 'node:child_process';
import fs from 'node:fs';

const listFile = process.argv[2];
const width = parseInt(process.argv[3] || '390');
const base = process.argv[4] || 'http://127.0.0.1:8099/';
const urls = fs.readFileSync(listFile, 'utf8').split('\n').map(s => s.trim()).filter(Boolean);
const port = 9333 + Math.floor(Math.random() * 300);
const chrome = spawn('google-chrome', ['--headless=new', '--no-sandbox', '--disable-gpu',
  '--disable-dev-shm-usage', '--hide-scrollbars', `--remote-debugging-port=${port}`, 'about:blank'],
  { stdio: ['ignore', 'ignore', 'ignore'] });
const sleep = ms => new Promise(r => setTimeout(r, ms));
async function getJson(path) {
  for (let i = 0; i < 80; i++) {
    try { const r = await fetch(`http://127.0.0.1:${port}${path}`); if (r.ok) return await r.json(); } catch (e) { }
    await sleep(200);
  }
  throw new Error('no chrome');
}
const targets = await getJson('/json/list');
const ws = new WebSocket(targets[0].webSocketDebuggerUrl);
let id = 0; const pending = new Map(); let loadFired = false;
ws.addEventListener('message', ev => {
  const m = JSON.parse(ev.data);
  if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); }
  else if (m.method === 'Page.loadEventFired') loadFired = true;
});
await new Promise(r => ws.addEventListener('open', r));
const send = (method, params = {}) => { const i = ++id; ws.send(JSON.stringify({ id: i, method, params })); return new Promise(res => pending.set(i, res)); };
await send('Page.enable');
await send('Emulation.setDeviceMetricsOverride', { width, height: 800, deviceScaleFactor: 1, mobile: width < 500 });
const rows = [];
for (const u of urls) {
  loadFired = false;
  await send('Page.navigate', { url: base + u.replace(/^\//, '') });
  for (let i = 0; i < 120 && !loadFired; i++) await sleep(50);
  await sleep(250);
  const r = await send('Runtime.evaluate', {
    expression: `(() => { const de = document.documentElement;
      const wide = [...document.querySelectorAll('body *')].filter(el => { const b = el.getBoundingClientRect(); return b.width > 0 && b.right > de.clientWidth + 1; }).slice(0,4).map(el => el.tagName + '.' + (el.className||'').toString().split(' ')[0] + '@' + Math.round(el.getBoundingClientRect().right));
      return JSON.stringify({sw: de.scrollWidth, cw: de.clientWidth, cards: document.querySelectorAll('.xsell-card').length, badges: document.querySelectorAll('.tcard-badge').length, wide}); })()`,
    returnByValue: true
  });
  const val = JSON.parse(r.result.result.value);
  if (val.sw !== val.cw || val.wide.length) rows.push('OVERFLOW ' + u + ' ' + JSON.stringify(val));
}
console.log(rows.length ? rows.join('\n') : 'no overflow on ' + urls.length + ' pages at ' + width + 'px');
ws.close(); chrome.kill('SIGKILL'); process.exit(0);

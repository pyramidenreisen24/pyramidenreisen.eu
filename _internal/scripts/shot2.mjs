import { spawn } from 'node:child_process';
import fs from 'node:fs';

const [url, width, height, out, selector] = process.argv.slice(2);
const W = parseInt(width), H = parseInt(height);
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
await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: W < 500 });
await send('Page.navigate', { url });
for (let i = 0; i < 120 && !loadFired; i++) await sleep(50);
await sleep(400);
if (selector) {
  await send('Runtime.evaluate', { expression: `(() => { const el = document.querySelector(${JSON.stringify(selector)}); if (el) window.scrollTo(0, el.getBoundingClientRect().top + window.scrollY - 40); return !!el; })()`, returnByValue: true });
  await sleep(400);
}
const shot = await send('Page.captureScreenshot', { format: 'png' });
fs.writeFileSync(out, Buffer.from(shot.result.data, 'base64'));
ws.close(); chrome.kill('SIGKILL'); process.exit(0);

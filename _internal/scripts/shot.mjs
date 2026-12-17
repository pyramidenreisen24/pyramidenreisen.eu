import { spawn } from 'node:child_process';
import fs from 'node:fs';

const [url, width, height, out, full] = process.argv.slice(2);
const W = parseInt(width), H = parseInt(height);
const port = 9333 + Math.floor(Math.random() * 300);

const chrome = spawn('google-chrome', [
  '--headless=new', '--no-sandbox', '--disable-gpu', '--disable-dev-shm-usage',
  '--hide-scrollbars', '--force-device-scale-factor=1',
  `--remote-debugging-port=${port}`, 'about:blank'
], { stdio: ['ignore', 'ignore', 'ignore'] });

const sleep = ms => new Promise(r => setTimeout(r, ms));

async function getJson(path) {
  for (let i = 0; i < 60; i++) {
    try {
      const r = await fetch(`http://127.0.0.1:${port}${path}`);
      if (r.ok) return await r.json();
    } catch (e) { }
    await sleep(200);
  }
  throw new Error('chrome did not start');
}

const targets = await getJson('/json/list');
const wsUrl = targets[0].webSocketDebuggerUrl;
const ws = new WebSocket(wsUrl);
let id = 0;
const pending = new Map();
const events = [];
ws.addEventListener('message', ev => {
  const msg = JSON.parse(ev.data);
  if (msg.id && pending.has(msg.id)) { pending.get(msg.id)(msg); pending.delete(msg.id); }
  else events.push(msg);
});
await new Promise(r => ws.addEventListener('open', r));
function send(method, params = {}) {
  const myId = ++id;
  ws.send(JSON.stringify({ id: myId, method, params }));
  return new Promise(res => pending.set(myId, res));
}

await send('Page.enable');
await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: W < 500 });
await send('Page.navigate', { url });
for (let i = 0; i < 100; i++) {
  if (events.some(e => e.method === 'Page.loadEventFired')) break;
  await sleep(100);
}
await sleep(700);
const res = await send('Runtime.evaluate', {
  expression: `(() => {
    const de = document.documentElement;
    const wide = [...document.querySelectorAll('body *')].filter(el => {
      const r = el.getBoundingClientRect();
      return r.width > 0 && r.right > de.clientWidth + 1;
    }).slice(0, 6).map(el => el.tagName + '.' + (el.className || '').toString().split(' ')[0] + ' right=' + Math.round(el.getBoundingClientRect().right));
    return JSON.stringify({
      scrollWidth: de.scrollWidth, clientWidth: de.clientWidth,
      bodyScroll: document.body.scrollWidth,
      cards: document.querySelectorAll('.xsell-card').length,
      badges: document.querySelectorAll('.tcard-badge').length,
      wide
    });
  })()`, returnByValue: true
});
console.log(res.result.result.value);

const shotParams = { format: 'png' };
if (full === 'full') {
  const m = await send('Page.getLayoutMetrics');
  shotParams.captureBeyondViewport = true;
  shotParams.clip = { x: 0, y: 0, width: W, height: Math.min(m.result.cssContentSize.height, 6000), scale: 1 };
}
const shot = await send('Page.captureScreenshot', shotParams);
if (out) fs.writeFileSync(out, Buffer.from(shot.result.data, 'base64'));
ws.close();
chrome.kill('SIGKILL');
process.exit(0);

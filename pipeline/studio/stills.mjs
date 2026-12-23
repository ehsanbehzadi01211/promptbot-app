// frame-accurate recorder: page.render(t) -> jpeg -> ffmpeg
import { chromium } from 'playwright'; import http from 'http'; import fs from 'fs'; import path from 'path'; import { spawn } from 'child_process';
const [,, page, out, w = '1920', h = '1080', fps = '30', from = '0', to = ''] = process.argv; const root = process.cwd();
const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); } const ty = { '.js': 'text/javascript', '.html': 'text/html', '.woff2': 'font/woff2', '.jpg': 'image/jpeg', '.json': 'application/json' }[path.extname(f)] || 'application/octet-stream'; r.writeHead(200, { 'content-type': ty }); fs.createReadStream(f).pipe(r); }).listen(8766 + Math.floor(Math.random() * 500));
const port = srv.address().port;
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }); const p = await b.newPage({ viewport: { width: +w, height: +h } });
p.on('pageerror', e => console.log('PAGEERR', e.message));
await p.goto(`http://localhost:${port}/${page}${page.includes('?') ? '&' : '?'}w=${w}&h=${h}`); await p.waitForFunction('window.READY === true', null, { timeout: 120000 });
for (const t of to.split(',')) { await p.evaluate(t => window.render(t), +t); await p.screenshot({ path: `${out}_${t}.jpg`, type: 'jpeg', quality: 80 }); }
await b.close(); srv.close();
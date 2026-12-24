// Studio AI — original voxel ("blocky") characters. Pixel-art textures on boxes, no third-party characters or logos.
import * as THREE from 'three';

const NEAREST = t => { t.magFilter = THREE.NearestFilter; t.minFilter = THREE.NearestFilter; t.colorSpace = THREE.SRGBColorSpace; return t; };
// pixel texture from a painter fn on an N×N grid
export function pix(n, paint) { const c = document.createElement('canvas'); c.width = c.height = n; const x = c.getContext('2d'); paint(x, n); return NEAREST(new THREE.CanvasTexture(c)); }
const noise = (x, n, base, amt = 18, seed = 1) => { let s = seed; const r = () => (s = (s * 16807) % 2147483647) / 2147483647; x.fillStyle = base; x.fillRect(0, 0, n, n);
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { const v = (r() - .5) * amt; x.fillStyle = `rgba(${v > 0 ? '255,255,255' : '0,0,0'},${Math.abs(v) / 100})`; x.fillRect(i, j, 1, 1); } };
export const solid = (col, seed = 3, amt = 16) => pix(16, (x, n) => noise(x, n, col, amt, seed));

// face states: mouth 0 closed, 1 half, 2 open; blink
export function faceTex(spec, mouth = 0, blink = false) {
  return pix(16, (x, n) => {
    noise(x, n, spec.skin, 12, 7);
    if (spec.facePaint) spec.facePaint(x, n);
    const ey = spec.eyeY ?? 7;
    if (blink) { x.fillStyle = spec.eye || '#1a1a1a'; x.fillRect(3, ey + 1, 3, 1); x.fillRect(10, ey + 1, 3, 1); }
    else { x.fillStyle = '#ffffff'; x.fillRect(3, ey, 3, 2); x.fillRect(10, ey, 3, 2); x.fillStyle = spec.eye || '#1a1a1a'; x.fillRect(4, ey, 2, 2); x.fillRect(10, ey, 2, 2); }
    if (spec.brow) { x.fillStyle = spec.brow; x.fillRect(3, ey - 2, 3, 1); x.fillRect(10, ey - 2, 3, 1); }
    const my = spec.mouthY ?? 11; x.fillStyle = spec.mouth || '#5a2a1a';
    if (mouth === 0) x.fillRect(6, my, 4, 1);
    else if (mouth === 1) { x.fillRect(6, my, 4, 2); x.fillStyle = '#2a0a0a'; x.fillRect(7, my, 2, 1); }
    else { x.fillRect(5, my - 1, 6, 3); x.fillStyle = '#2a0a0a'; x.fillRect(6, my, 4, 2); x.fillStyle = '#e05a6a'; x.fillRect(7, my + 1, 2, 1); }
  });
}

const mat = t => new THREE.MeshStandardMaterial({ map: t, roughness: .85, metalness: 0 });
function box(w, h, d, mats) { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), Array.isArray(mats) ? mats : mat(mats)); m.castShadow = true; m.receiveShadow = true; return m; }
// box with a special front face (+z is index 4)
function boxFront(w, h, d, side, front) { const s = mat(side); return box(w, h, d, [s, s, s, s, mat(front), s]); }

// Character: units in "pixels" /16 like the classic blocky proportions (head 8, body 12, arms/legs 4 wide)
export function makeChar(spec) {
  const g = new THREE.Group(); const U = 1 / 16;
  const skin = solid(spec.skin, 5), shirt = spec.shirtTex || solid(spec.shirt, 9), pants = solid(spec.pants, 11), shoe = solid(spec.shoe || '#2a2a2a', 13);
  const faces = [0, 1, 2].map(m => faceTex(spec, m)), blink = faceTex(spec, 0, true);
  // legs
  const legL = new THREE.Group(), legR = new THREE.Group();
  [legL, legR].forEach((L, i) => { const p = box(4 * U, 10 * U, 4 * U, pants); p.position.y = -5 * U; const s = box(4.2 * U, 2 * U, 4.6 * U, shoe); s.position.set(0, -11 * U, .2 * U); L.add(p, s); L.position.set((i ? 2 : -2) * U, 12 * U, 0); g.add(L); });
  // body
  const body = boxFront(8 * U, 12 * U, 4 * U, shirt, spec.chestTex || shirt); body.position.y = 18 * U; g.add(body);
  // arms (pivot at shoulder)
  const arms = [0, 1].map(i => { const A = new THREE.Group(); const sl = box(4 * U, 6 * U, 4 * U, spec.sleeve ? solid(spec.sleeve, 21) : shirt); sl.position.y = -3 * U; const hd = box(4 * U, 6 * U, 4 * U, skin); hd.position.y = -9 * U; A.add(sl, hd); A.position.set((i ? 6 : -6) * U, 23.5 * U, 0); g.add(A); return A; });
  // head
  const head = new THREE.Group(); const sideHead = spec.headSide ? spec.headSide : solid(spec.hair || spec.skin, 17);
  const topHead = spec.headTop || solid(spec.hair || spec.skin, 19);
  const hm = [mat(sideHead), mat(sideHead), mat(topHead), mat(skin), mat(faces[0]), mat(spec.headBack || sideHead)];
  const hb = box(8 * U, 8 * U, 8 * U, hm); hb.position.y = 4 * U; head.add(hb); head.position.y = 24 * U; g.add(head);
  if (spec.hairFringe) { const f = box(8.4 * U, 2 * U, 8.4 * U, solid(spec.hair, 23)); f.position.y = 7.4 * U; head.add(f); }
  // accessories
  (spec.extras || []).forEach(fn => fn({ g, head, body, arms, legs: [legL, legR], U, box, solid, pix, mat, THREE }));
  g.userData = { head, body, arms, legs: [legL, legR], faceMat: hm[4], faces, blink, spec };
  return g;
}

// animate: talk (0..1 loudness), t seconds, gesture
export function pose(ch, t, talk = 0, opt = {}) {
  const u = ch.userData, ph = (opt.phase || 0);
  u.head.rotation.y = Math.sin(t * .7 + ph) * .12 + (opt.look || 0); u.head.rotation.x = Math.sin(t * 1.3 + ph) * .04 - talk * .05; u.head.rotation.z = Math.sin(t * .9 + ph) * .03;
  u.body.rotation.y = Math.sin(t * .5 + ph) * .05;
  const wave = opt.wave ? Math.sin(t * 9) * .35 - 2.6 : 0;
  u.arms[0].rotation.x = opt.wave ? 0 : Math.sin(t * 1.1 + ph) * .06 - talk * .25 * Math.sin(t * 6); u.arms[0].rotation.z = opt.wave ? -wave : -.06;
  u.arms[1].rotation.x = Math.sin(t * 1.2 + ph + 1) * .06 + (opt.hold ? -1.1 : 0); u.arms[1].rotation.z = .06;
  const walk = opt.walk || 0; u.legs[0].rotation.x = Math.sin(t * 8) * .6 * walk; u.legs[1].rotation.x = -Math.sin(t * 8) * .6 * walk; if (walk) { u.arms[0].rotation.x = -Math.sin(t * 8) * .5 * walk; }
  const m = talk > .55 ? 2 : talk > .18 ? 1 : 0, bl = ((t + ph * 3) % 3.7) < .12;
  u.faceMat.map = bl && m === 0 ? u.blink : u.faces[m]; u.faceMat.needsUpdate = true;
  ch.position.y = (opt.y || 0) + Math.abs(Math.sin(t * 8)) * .03 * walk;
}

// ---------- the cast ----------
const chest = (bg, paint) => pix(16, (x, n) => { noise(x, n, bg, 14, 31); paint(x, n); });
export const CAST = {
  claude: { name: 'کلاد', role: 'مجری', skin: '#e8a27c', hair: '#c4572f', hairFringe: true, eye: '#2b1a12', brow: '#8a3418', shirt: '#24324a', sleeve: '#24324a', pants: '#1b2333', shoe: '#3a2a20',
    chestTex: chest('#24324a', (x) => { x.fillStyle = '#f3ead8'; x.fillRect(5, 0, 6, 9); x.fillStyle = '#d9643a'; x.fillRect(6, 1, 4, 2); x.fillRect(7, 3, 2, 1); x.fillStyle = '#e8c35a'; x.fillRect(2, 4, 2, 1); }),
    extras: [({ arms, U, box, solid }) => { const mic = box(1.6 * U, 5 * U, 1.6 * U, solid('#222', 41)); mic.position.set(0, -12.5 * U, 2.2 * U); mic.rotation.x = -.9; const ball = box(2.6 * U, 2.6 * U, 2.6 * U, solid('#9aa3ad', 43)); ball.position.set(0, -11 * U, 4.4 * U); arms[1].add(mic, ball); }] },
  hyperframes: { name: 'فریم', role: 'HyperFrames', skin: '#9fe3d6', eye: '#0d2b2b', shirt: '#127a73', pants: '#0f3a44', mouth: '#0d4a44',
    headSide: pix(16, (x, n) => { noise(x, n, '#1b1f27', 10, 51); x.fillStyle = '#e9edf2'; for (let i = 1; i < 16; i += 4) { x.fillRect(1, i, 2, 2); x.fillRect(13, i, 2, 2); } }),
    facePaint: (x) => { x.fillStyle = '#1b1f27'; x.fillRect(0, 0, 16, 2); x.fillRect(0, 14, 16, 2); x.fillStyle = '#e9edf2'; for (let i = 1; i < 16; i += 4) { x.fillRect(i, 0, 2, 1); x.fillRect(i, 15, 2, 1); } },
    chestTex: chest('#127a73', (x) => { x.fillStyle = '#e9edf2'; x.fillRect(3, 3, 10, 7); x.fillStyle = '#ff5a5f'; x.fillRect(4, 4, 3, 5); x.fillStyle = '#ffd34d'; x.fillRect(7, 4, 3, 5); x.fillStyle = '#4dc3ff'; x.fillRect(10, 4, 2, 5); }),
    extras: [({ arms, U, box, pix }) => { const cl = box(6 * U, 4 * U, 1 * U, pix(16, (x) => { x.fillStyle = '#111'; x.fillRect(0, 0, 16, 16); x.fillStyle = '#fff'; for (let i = 0; i < 16; i += 4) x.fillRect(i, 0, 2, 4); x.fillRect(2, 8, 12, 1); x.fillRect(2, 11, 8, 1); })); cl.position.set(0, -12.5 * U, 2.6 * U); arms[1].add(cl); }] },
  remotion: { name: 'ری‌موشن', role: 'Remotion Skills', skin: '#c9c3ff', eye: '#1c1450', shirt: '#4a3aff', pants: '#22195e', hair: '#2a1f7a', hairFringe: true, mouth: '#3a2a8a',
    chestTex: chest('#4a3aff', (x) => { x.fillStyle = '#fff'; for (let i = 0; i < 7; i++) x.fillRect(5 + Math.floor(i / 2), 3 + i, 7 - i, 1); x.fillStyle = 'rgba(255,255,255,.35)'; x.fillRect(1, 5, 3, 1); x.fillRect(1, 8, 4, 1); }),
    extras: [({ head, U, box, solid }) => { const band = box(9 * U, 1.2 * U, 2 * U, solid('#111', 61)); band.position.set(0, 8.6 * U, 0); const e1 = box(1.6 * U, 3.4 * U, 3.4 * U, solid('#ff4fa3', 63)); e1.position.set(-4.6 * U, 4 * U, 0); const e2 = e1.clone(); e2.position.x = 4.6 * U; head.add(band, e1, e2); }] },
  htmlvideo: { name: 'تگ', role: 'html-video', skin: '#d8f5c8', eye: '#123012', shirt: '#2f9e44', pants: '#1d4d27', mouth: '#1d4d27',
    headTop: pix(16, (x, n) => { noise(x, n, '#2f9e44', 10, 71); }),
    headSide: pix(16, (x, n) => { noise(x, n, '#d8f5c8', 10, 73); x.fillStyle = '#2f9e44'; x.fillRect(0, 0, 16, 3); }),
    facePaint: (x) => { x.fillStyle = '#2f9e44'; x.fillRect(0, 0, 16, 3); x.fillStyle = '#ffffff'; x.fillRect(1, 1, 1, 1); x.fillRect(2, 0, 1, 1); x.fillRect(2, 2, 1, 1); x.fillRect(14, 1, 1, 1); x.fillRect(13, 0, 1, 1); x.fillRect(13, 2, 1, 1); x.fillRect(8, 0, 1, 3); },
    chestTex: chest('#2f9e44', (x) => { x.fillStyle = '#fff'; [[3, 6], [4, 5], [4, 7], [5, 4], [5, 8], [10, 4], [10, 8], [11, 5], [11, 7], [12, 6], [7, 9], [8, 6], [8, 7], [7, 8], [9, 4], [8, 5]].forEach(([a, b]) => x.fillRect(a, b, 1, 1)); }),
    extras: [({ arms, U, box, solid, pix }) => { const lp = box(7 * U, .8 * U, 5 * U, solid('#c9ced6', 81)); lp.position.set(0, -12.5 * U, 3 * U); const sc = box(7 * U, 5 * U, .6 * U, pix(16, (x) => { x.fillStyle = '#14202b'; x.fillRect(0, 0, 16, 16); x.fillStyle = '#7ee787'; x.fillRect(2, 3, 6, 1); x.fillRect(4, 6, 8, 1); x.fillStyle = '#79c0ff'; x.fillRect(4, 9, 5, 1); x.fillRect(2, 12, 4, 1); })); sc.position.set(0, -10 * U, 5.4 * U); sc.rotation.x = -.35; arms[1].add(lp, sc); }] },
  manim: { name: 'مانی', role: 'Manim Skill', skin: '#f1d9b5', eye: '#1b2a4a', brow: '#555', shirt: '#3b4a5a', pants: '#25303b', hair: '#d9d9d9', hairFringe: true,
    shirtTex: pix(16, (x, n) => { noise(x, n, '#3b4a5a', 10, 91); x.fillStyle = 'rgba(255,255,255,.18)'; for (let i = 0; i < 16; i += 4) { x.fillRect(i, 0, 1, 16); x.fillRect(0, i, 16, 1); } }),
    chestTex: chest('#3b4a5a', (x) => { x.fillStyle = 'rgba(255,255,255,.18)'; for (let i = 0; i < 16; i += 4) { x.fillRect(i, 0, 1, 16); x.fillRect(0, i, 16, 1); } x.fillStyle = '#ffd34d'; for (let i = 0; i < 12; i++) x.fillRect(2 + i, 11 - Math.round(Math.sin(i / 2) * 3 + 3), 1, 1); }),
    extras: [({ head, U, box, solid, arms }) => { const cap = box(10 * U, 1 * U, 10 * U, solid('#111', 101)); cap.position.y = 9 * U; cap.rotation.y = .785; const top = box(5 * U, 2 * U, 5 * U, solid('#111', 103)); top.position.y = 8.2 * U; const tas = box(.6 * U, 4 * U, .6 * U, solid('#ffd34d', 105)); tas.position.set(4 * U, 7 * U, 0); head.add(cap, top, tas);
      const ch = box(1 * U, 4 * U, 1 * U, solid('#ffffff', 107)); ch.position.set(0, -12.5 * U, 1.5 * U); ch.rotation.x = -.6; arms[1].add(ch); }] },
  lemo: { name: 'لِمو', role: 'lemo-opuscar', skin: '#ffe27a', eye: '#3a2a00', shirt: '#f3efe6', pants: '#3a4a7a', mouth: '#9a5a00', brow: '#9a6a00',
    shirtTex: pix(16, (x, n) => { noise(x, n, '#f3efe6', 10, 111); [['#ff5a5f', 3, 4], ['#4dc3ff', 10, 9], ['#7ee787', 6, 13], ['#ffd34d', 12, 2]].forEach(([c, a, b]) => { x.fillStyle = c; x.fillRect(a, b, 2, 2); x.fillRect(a + 1, b + 2, 1, 1); }); }),
    extras: [({ head, U, box, solid, arms, pix }) => { const b1 = box(9 * U, 1.6 * U, 9 * U, solid('#c0392b', 121)); b1.position.set(.6 * U, 8.6 * U, 0); b1.rotation.z = -.12; const b2 = box(1.4 * U, 1.4 * U, 1.4 * U, solid('#c0392b', 123)); b2.position.set(1 * U, 10 * U, 0); head.add(b1, b2);
      const pal = box(6 * U, .8 * U, 5 * U, pix(16, (x) => { x.fillStyle = '#c8955a'; x.fillRect(0, 0, 16, 16); [['#ff5a5f', 3, 3], ['#4dc3ff', 9, 3], ['#7ee787', 3, 9], ['#ffd34d', 9, 10], ['#b07cff', 12, 6]].forEach(([c, a, b]) => { x.fillStyle = c; x.fillRect(a, b, 3, 3); }); })); pal.position.set(0, -12.5 * U, 3 * U); pal.rotation.x = .9; arms[1].add(pal);
      const br = box(.7 * U, 7 * U, .7 * U, solid('#7a4a20', 125)); br.position.set(0, -11 * U, 1 * U); br.rotation.x = -.8; arms[0].add(br); }] },
  onetake: { name: 'وان‌تیک', role: 'onetake', skin: '#c99772', eye: '#1a1a1a', brow: '#222', shirt: '#1b1b1f', pants: '#2b2b33', hair: '#2a1d14',
    chestTex: chest('#1b1b1f', (x) => { x.fillStyle = '#ff3b3b'; x.fillRect(3, 3, 3, 3); x.fillStyle = '#fff'; x.fillRect(7, 4, 6, 1); x.fillRect(7, 6, 4, 1); }),
    extras: [({ head, U, box, solid, pix, arms }) => { const cap = box(8.6 * U, 2.4 * U, 8.6 * U, solid('#ff3b3b', 131)); cap.position.y = 8.6 * U; const bill = box(6 * U, .8 * U, 4 * U, solid('#ff3b3b', 133)); bill.position.set(0, 7.6 * U, -5.6 * U); head.add(cap, bill);
      const cam = box(5 * U, 5 * U, 9 * U, solid('#2d2d33', 135)); cam.position.set(-7.6 * U, 6 * U, 1 * U); const lens = box(3.4 * U, 3.4 * U, 3 * U, pix(16, (x) => { x.fillStyle = '#111'; x.fillRect(0, 0, 16, 16); x.fillStyle = '#3a5a8a'; x.fillRect(4, 4, 8, 8); x.fillStyle = '#9ad'; x.fillRect(5, 5, 3, 3); })); lens.position.set(-7.6 * U, 6 * U, 6.6 * U);
      const rec = box(1 * U, 1 * U, 1 * U, solid('#ff2020', 137)); rec.position.set(-7.6 * U, 9 * U, 4 * U); head.add(cam, lens, rec); }] },
  ghalam: { name: 'قلم', role: 'huashu-art-motion', skin: '#e6b48c', eye: '#2a4a6a', brow: '#d8d2c4', hair: '#cfc8b8', shirt: '#2f4f9a', pants: '#4a3a2c', mouth: '#8a4a3a',
    facePaint: (x) => { x.fillStyle = '#d8d2c4'; x.fillRect(1, 12, 14, 4); x.fillRect(4, 10, 8, 1); x.fillRect(0, 9, 2, 6); x.fillRect(14, 9, 2, 6); },
    shirtTex: pix(16, (x, n) => { noise(x, n, '#2f4f9a', 12, 141); x.fillStyle = '#7fa6e6'; for (let i = 0; i < 16; i++) { x.fillRect(i, 4 + Math.round(Math.sin(i / 2) * 2), 1, 1); x.fillRect(i, 11 + Math.round(Math.cos(i / 2) * 2), 1, 1); } }),
    chestTex: chest('#2f4f9a', (x) => { x.fillStyle = '#7fa6e6'; for (let a = 0; a < 26; a++) { const r = a / 5; x.fillRect(Math.round(8 + Math.cos(a / 2.4) * r), Math.round(8 + Math.sin(a / 2.4) * r), 1, 1); } x.fillStyle = '#ffd84a'; [[2, 2], [13, 3], [3, 13], [12, 13]].forEach(([a, b]) => x.fillRect(a, b, 2, 2)); }),
    extras: [({ head, U, box, solid, arms }) => { const st = solid('#e2b84a', 143); const brim = box(12 * U, .9 * U, 11 * U, st); brim.position.y = 7.6 * U; const top = box(8.4 * U, 3 * U, 8.4 * U, st); top.position.y = 9.4 * U; const band = box(8.7 * U, 1 * U, 8.7 * U, solid('#b8402a', 145)); band.position.y = 8.6 * U; head.add(brim, top, band);
      const h = box(1.1 * U, 12 * U, 1.1 * U, solid('#8a5a2a', 147)); h.position.set(0, -12 * U, 2.6 * U); h.rotation.x = -.5; const fe = box(1.7 * U, 1.6 * U, 1.7 * U, solid('#c9ced6', 149)); fe.position.set(0, -6.2 * U, -.7 * U); fe.rotation.x = -.5; const br = box(2 * U, 3 * U, 2 * U, solid('#ffd84a', 151)); br.position.set(0, -4.2 * U, -1.8 * U); br.rotation.x = -.5; h.position.set(0, -3.5 * U, 0); fe.position.set(0, 3 * U, 0); br.position.set(0, 5.1 * U, 0); [h, fe, br].forEach(m => m.rotation.x = 0); const G = new THREE.Group(); G.add(h, fe, br); G.rotation.x = 1.5; G.position.set(0, -12.6 * U, 2 * U); arms[1].add(G); [brim, top, band].forEach(m => m.castShadow = false); }] },
  toon: { name: 'تون', role: 'ClaudeAnimationBase', skin: '#ffc9a8', eye: '#141018', shirt: '#18a0a8', pants: '#ffcf3a', shoe: '#e0453a', hair: '#ff6fa8', hairFringe: true, mouth: '#141018',
    facePaint: (x) => { x.fillStyle = '#141018'; x.fillRect(0, 0, 1, 16); x.fillRect(15, 0, 1, 16); x.fillRect(0, 15, 16, 1); x.fillStyle = '#ff8f8f'; x.fillRect(2, 10, 2, 1); x.fillRect(12, 10, 2, 1); },
    chestTex: chest('#18a0a8', (x) => { x.fillStyle = '#141018'; x.fillRect(0, 0, 1, 16); x.fillRect(15, 0, 1, 16); x.fillStyle = '#ffcf3a'; x.fillRect(3, 8, 10, 8); x.fillRect(3, 3, 2, 5); x.fillRect(11, 3, 2, 5); x.fillStyle = '#ffffff'; [[8, 9], [7, 11], [8, 11], [9, 11], [6, 10], [10, 10], [7, 12], [9, 12]].forEach(([a, b]) => x.fillRect(a, b, 1, 1)); x.fillStyle = '#e0453a'; x.fillRect(5, 1, 2, 3); x.fillRect(9, 1, 2, 3); x.fillRect(7, 2, 2, 1); }),
    extras: [({ head, U, box, solid, arms }) => { const pk = solid('#ff6fa8', 161); [[-2.4, 10, .35, 4], [.2, 10.8, 0, 5], [2.6, 9.9, -.4, 3.8]].forEach(([a, b, r, l]) => { const f = box(2 * U, l * U, 2 * U, pk); f.position.set(a * U, b * U, 0); f.rotation.z = r; head.add(f); });
      const p = box(1.5 * U, 11 * U, 1.5 * U, solid('#ffcf3a', 163)), w = box(1.5 * U, 1.6 * U, 1.5 * U, solid('#f3dcb8', 165)), l = box(.7 * U, 1.2 * U, .7 * U, solid('#141018', 167)), r = box(1.6 * U, 1.6 * U, 1.6 * U, solid('#ff8f8f', 169)); w.position.y = 6.2 * U; l.position.y = 7.4 * U; r.position.y = -6 * U; const G = new THREE.Group(); G.add(p, w, l, r); G.rotation.x = 1.5; G.position.set(0, -12.6 * U, 2 * U); arms[1].add(G); }] },
  ritm: { name: 'ریتم', role: 'motion-skills', skin: '#a86c4c', eye: '#0f8f88', brow: '#1a1010', shirt: '#6a3fd0', pants: '#33406e', shoe: '#ff3f8a', hair: '#3a2438', hairFringe: true, mouth: '#4a1f1a',
    chestTex: chest('#6a3fd0', (x) => { const H = [3, 6, 9, 5, 8, 4]; H.forEach((h, i) => { for (let k = 0; k < h; k++) { x.fillStyle = k > 6 ? '#ff3f8a' : k > 3 ? '#ffcf3a' : '#22f0e0'; x.fillRect(2 + i * 2, 13 - k, 1, 1); } }); }),
    extras: [({ head, body, U, box, solid, pix, arms }) => { const tr = solid('#3a2438', 171); [[0, 9.2, 0, 7], [0, 11, 0, 5]].forEach(([a, b, c, w]) => { const f = box(w * U, 2 * U, w * U, tr); f.position.set(a, b * U, c); head.add(f); });
      const nk = solid('#22f0e0', 173); [-1, 1].forEach(s => { const e = box(1.6 * U, 3.2 * U, 3.2 * U, nk); e.position.set(s * 4.7 * U, .4 * U, 1.6 * U); head.add(e); }); const bd = box(9 * U, .9 * U, 1.4 * U, solid('#111', 175)); bd.position.set(0, -.4 * U, 3.9 * U); head.add(bd);
      const bb = box(9 * U, 5 * U, 3 * U, pix(16, (x) => { x.fillStyle = '#ff3f8a'; x.fillRect(0, 0, 16, 16); x.fillStyle = '#141018'; x.fillRect(1, 5, 5, 8); x.fillRect(10, 5, 5, 8); x.fillStyle = '#c9ced6'; x.fillRect(2, 7, 3, 4); x.fillRect(11, 7, 3, 4); x.fillStyle = '#22f0e0'; x.fillRect(6, 2, 4, 2); x.fillStyle = '#ffcf3a'; x.fillRect(7, 8, 2, 2); })); bb.position.set(0, -13.6 * U, 2.4 * U); bb.rotation.x = 1.1; arms[1].add(bb); }] },
  medad: { name: 'مداد', role: 'anidoodle', skin: '#ffd9b0', eye: '#3a2a1a', shirt: '#ffc62e', pants: '#3f7fd0', shoe: '#ff8fa8', hair: '#7a4a24', hairFringe: true, mouth: '#8a3a2a',
    facePaint: (x) => { x.fillStyle = '#ff9a8a'; x.fillRect(2, 10, 2, 1); x.fillRect(12, 10, 2, 1); x.fillStyle = '#4aa6e0'; x.fillRect(12, 12, 2, 2); x.fillStyle = '#e8604a'; x.fillRect(2, 13, 1, 2); },
    chestTex: chest('#ffc62e', (x) => { x.fillStyle = '#e8a010'; for (let i = 1; i < 16; i += 4) x.fillRect(i, 0, 1, 16); x.fillStyle = '#3f7fd0'; x.fillRect(3, 9, 10, 7); x.fillRect(3, 0, 2, 9); x.fillRect(11, 0, 2, 9); [['#e8604a', 5, 10], ['#ffffff', 8, 12], ['#58b85a', 10, 10], ['#ff8fd0', 6, 13]].forEach(([c, a, b]) => { x.fillStyle = c; x.fillRect(a, b, 2, 2); }); }),
    extras: [({ head, U, box, solid, pix, arms }) => { const wd = solid('#f0cfa0', 181), ye = solid('#ffc62e', 183), gr = solid('#2c2a30', 185); const L = [[9.4, 2.2, 7.8, ye], [8.2, 1.4, 9.5, wd], [6.4, 1.4, 10.8, wd], [4.6, 1.4, 12.1, wd], [2.8, 1.4, 13.4, gr], [1.3, 1.3, 14.6, gr]]; L.forEach(([w, h, y, m]) => { const b = box(w * U, h * U, w * U, m); b.position.y = y * U; b.castShadow = false; head.add(b); });
      const pg = pix(16, (x) => { x.fillStyle = '#fffaf0'; x.fillRect(0, 0, 16, 16); x.fillStyle = '#5a5a66'; for (let i = 1; i < 16; i += 3) x.fillRect(i, 0, 1, 1); x.fillStyle = '#e8893a'; x.fillRect(4, 6, 8, 7); x.fillRect(4, 4, 2, 2); x.fillRect(10, 4, 2, 2); x.fillStyle = '#141018'; x.fillRect(6, 8, 1, 2); x.fillRect(9, 8, 1, 2); x.fillRect(7, 11, 2, 1); }); const sk = box(8 * U, 9.6 * U, .9 * U, pg); sk.position.set(-.5 * U, -13 * U, 3.4 * U); sk.rotation.x = 1.5; arms[1].add(sk); }] },
  vibe: { name: 'وایب', role: 'vibe-motion skills', skin: '#c98a5e', eye: '#141018', shirt: '#ff7a59', pants: '#e8d9b4', shoe: '#c98a5e', hair: '#e9c46a', hairFringe: true, mouth: '#2a0c08',
    shirtTex: pix(16, (x, n) => { noise(x, n, '#ff7a59', 10, 191); [[2, 2], [10, 1], [6, 7], [13, 9], [1, 11], [9, 13]].forEach(([a, b], i) => { x.fillStyle = i % 2 ? '#ffe08a' : '#2ec4b6'; x.fillRect(a, b, 3, 1); x.fillRect(a + 1, b - 1, 1, 3); }); }),
    chestTex: chest('#ff7a59', (x) => { [[2, 3], [12, 2], [2, 10], [12, 11], [4, 14], [11, 7]].forEach(([a, b], i) => { x.fillStyle = i % 2 ? '#ffe08a' : '#2ec4b6'; x.fillRect(a - 1, b, 3, 1); x.fillRect(a, b - 1, 1, 3); }); x.fillStyle = '#c98a5e'; x.fillRect(6, 0, 4, 3); x.fillRect(7, 3, 2, 2); x.fillStyle = '#fff4e2'; x.fillRect(6, 3, 1, 2); x.fillRect(9, 3, 1, 2); x.fillRect(7, 5, 2, 1); }),
    extras: [({ head, U, box, solid, pix, arms }) => { const bl = solid('#17151c', 193), h = solid('#e9c46a', 195); const gl = box(8.7 * U, 1.1 * U, .9 * U, bl); gl.position.set(0, 4.7 * U, 4.3 * U); head.add(gl); [-1, 1].forEach(s => { const l = box(3.3 * U, 2 * U, .9 * U, pix(16, (x) => { x.fillStyle = '#17151c'; x.fillRect(0, 0, 16, 16); x.fillStyle = '#ff5fa2'; x.fillRect(2, 8, 12, 6); x.fillStyle = '#ffb347'; x.fillRect(2, 3, 12, 5); x.fillStyle = '#fff'; x.fillRect(3, 4, 4, 1); })); l.position.set(s * 2.1 * U, 4.4 * U, 4.6 * U); head.add(l); const k = box(1.4 * U, 7.4 * U, 6 * U, h); k.position.set(s * 4.7 * U, -.6 * U, -1.4 * U); head.add(k); }); const bk = box(9 * U, 9 * U, 1.5 * U, h); bk.position.set(0, -.8 * U, -4.6 * U); head.add(bk);
      const bd = pix(16, (x) => { x.fillStyle = '#2ec4b6'; x.fillRect(0, 0, 16, 16); x.fillStyle = '#fff4e2'; x.fillRect(6, 0, 4, 16); x.fillStyle = '#ff7a59'; x.fillRect(7, 0, 2, 16); }); const G = new THREE.Group(); [[4.2, 15, 0], [3, 2, 8.4], [1.6, 1.4, 10], [3.2, 2, -8.4]].forEach(([w, l, y]) => { const b = box(w * U, l * U, .9 * U, bd); b.position.y = y * U; G.add(b); }); G.scale.setScalar(.6); G.rotation.set(1.5, 0, -.5); G.position.set(1.6 * U, -12.8 * U, 1.2 * U); arms[1].add(G); head.traverse(m => { if (m !== head) m.castShadow = false; }); }] },
  max: { name: 'مکس', role: 'motionmaxxing', skin: '#8f5a3c', eye: '#141018', brow: '#1a1010', shirt: '#e02f3a', pants: '#20242e', shoe: '#ffffff', hair: '#1a1010', mouth: '#3a1410',
    facePaint: (x) => { x.fillStyle = '#1a1010'; x.fillRect(4, 13, 8, 1); x.fillRect(3, 11, 1, 3); x.fillRect(12, 11, 1, 3); x.fillRect(6, 14, 4, 1); },
    chestTex: chest('#e02f3a', (x) => { x.fillStyle = '#8f5a3c'; x.fillRect(0, 0, 2, 7); x.fillRect(14, 0, 2, 7); x.fillRect(5, 0, 6, 3); x.fillStyle = '#ffffff'; [[3, 6], [4, 7], [5, 8], [6, 7], [7, 6], [8, 7], [9, 8], [10, 7], [11, 6]].forEach(([a, b]) => x.fillRect(a, b, 1, 6)); x.fillStyle = '#ffcf3a'; x.fillRect(7, 3, 2, 2); }),
    extras: [({ head, body, U, box, solid, arms }) => { const bn = solid('#ffcf3a', 201); const b = box(8.8 * U, 1.7 * U, 8.8 * U, bn); b.position.y = 5.3 * U; head.add(b); const sk = solid('#8f5a3c', 203); arms.forEach((a, i) => { const m = box(5.1 * U, 4.6 * U, 5.1 * U, sk); m.position.set((i ? 1 : -1) * .3 * U, -2 * U, 0); a.add(m); const w = box(4.6 * U, 1.4 * U, 4.6 * U, bn); w.position.set(0, -8 * U, 0); a.add(w); });
      const ir = solid('#2b2f3a', 205), st = solid('#c9ced6', 207), G = new THREE.Group(), bar = box(11 * U, 1.1 * U, 1.1 * U, st); G.add(bar); [-1, 1].forEach(s => { [[4.6, 5, 1.6], [6.2, 3.8, 1.4]].forEach(([x, r, w]) => { const p = box(w * U, r * U, r * U, ir); p.position.x = s * x * U; G.add(p); }); }); G.position.set(.4 * U, -12.6 * U, 1 * U); arms[1].add(G); }] },
  ghaychi: { name: 'قیچی', role: 'video-use', skin: '#f0c4a0', eye: '#2a6a4a', brow: '#17131a', shirt: '#20202a', pants: '#8a2f4a', shoe: '#17131a', hair: '#17131a', hairFringe: true, mouth: '#b02a3a',
    facePaint: (x) => { x.fillStyle = '#e8a58c'; x.fillRect(2, 10, 2, 1); x.fillRect(12, 10, 2, 1); },
    chestTex: chest('#20202a', (x) => { x.fillStyle = '#f2efe8'; x.fillRect(0, 2, 16, 3); x.fillRect(0, 11, 16, 3); x.fillStyle = '#20202a'; for (let i = 1; i < 16; i += 3) { x.fillRect(i, 3, 1, 1); x.fillRect(i, 12, 1, 1); } x.fillStyle = '#e8384a'; x.fillRect(7, 6, 2, 4); }),
    extras: [({ head, U, box, solid, arms }) => { const h = solid('#17131a', 211), rd = solid('#e8384a', 213); [-1, 1].forEach(s => { const k = box(1.5 * U, 7.6 * U, 7 * U, h); k.position.set(s * 4.7 * U, 1.6 * U, -.9 * U); k.castShadow = false; head.add(k); }); const bk = box(10.6 * U, 7.6 * U, 1.6 * U, h); bk.position.set(0, 1.6 * U, -4.6 * U); head.add(bk); const st = box(1.8 * U, 1.9 * U, 9 * U, rd); st.position.set(2.4 * U, 7.7 * U, 0); st.castShadow = false; head.add(st);
      const m = solid('#d5dbe4', 215), G = new THREE.Group(); [-1, 1].forEach(s => { const b = box(1.3 * U, 11 * U, .8 * U, m); b.position.set(s * 1.9 * U, 5.4 * U, s * .3 * U); b.rotation.z = -s * .3; G.add(b); const L = new THREE.Group(); [[0, 1.8, 4.6, 1.1], [0, -1.8, 4.6, 1.1], [1.8, 0, 1.1, 4.6], [-1.8, 0, 1.1, 4.6]].forEach(([a, c, w, l]) => { const q = box(w * U, l * U, 1 * U, rd); q.position.set(a * U, c * U, 0); L.add(q); }); L.position.set(s * 2.3 * U, -2.6 * U, 0); G.add(L); }); G.scale.setScalar(.8); G.rotation.set(1.5, 0, -.35); G.position.set(1.2 * U, -12.6 * U, 1.8 * U); arms[1].add(G); }] },
  davin: { name: 'داوین', role: 'DaVinci Resolve MCP', skin: '#e2b08a', eye: '#3a4a6a', brow: '#cfd2d8', shirt: '#5a1f3a', pants: '#23202e', shoe: '#17131a', hair: '#cfd2d8', mouth: '#6a3428',
    facePaint: (x) => { x.fillStyle = '#cfd2d8'; x.fillRect(4, 10, 8, 1); x.fillRect(3, 11, 2, 3); x.fillRect(11, 11, 2, 3); x.fillRect(4, 13, 8, 3); },
    chestTex: chest('#5a1f3a', (x) => { x.fillStyle = '#f2efe8'; x.fillRect(6, 0, 4, 9); x.fillStyle = '#17131a'; x.fillRect(5, 1, 2, 2); x.fillRect(9, 1, 2, 2); x.fillRect(7, 1, 2, 1); x.fillStyle = '#7a2f50'; for (let i = 0; i < 8; i++) { x.fillRect(5 - (i >> 2), i, 1, 1); x.fillRect(10 + (i >> 2), i, 1, 1); } ['#ff5a4a', '#ffb43a', '#ffe85a', '#5ad08a', '#4aa8ff', '#a06aff'].forEach((c, i) => { x.fillStyle = c; x.fillRect(2 + i * 2, 12, 2, 2); }); }),
    extras: [({ head, U, box, solid, pix, arms }) => { const g = solid('#e0b45a', 221); const mo = box(3 * U, 3 * U, .7 * U, pix(16, (x) => { x.fillStyle = '#e0b45a'; x.fillRect(0, 0, 16, 16); x.fillStyle = '#bfe0ff'; x.fillRect(3, 3, 10, 10); x.fillStyle = '#3a4a6a'; x.fillRect(6, 6, 4, 5); x.fillStyle = '#ffffff'; x.fillRect(4, 4, 3, 2); })); mo.position.set(2 * U, 4.3 * U, 4.4 * U); mo.castShadow = false; head.add(mo); const ch = box(.4 * U, 5 * U, .4 * U, g); ch.position.set(3.7 * U, 1 * U, 4.3 * U); ch.castShadow = false; head.add(ch);
      const C = ['#7a4a3a', '#d89a7a', '#5a7aa8', '#4a6a3a', '#8a80c0', '#5ac0b0', '#e08a2a', '#4a58b0', '#d0485a', '#5a3a70', '#a0c03a', '#f0a82a', '#2a3aa0', '#3a9a4a', '#c0302a', '#f0d02a']; const cd = box(10 * U, 8 * U, .8 * U, pix(16, (x) => { x.fillStyle = '#141216'; x.fillRect(0, 0, 16, 16); C.forEach((c, i) => { x.fillStyle = c; x.fillRect((i % 4) * 4 + 1, (i >> 2) * 4 + 1, 3, 3); }); })); cd.position.set(0, -13 * U, 3 * U); cd.rotation.x = 1.5; arms[1].add(cd); }] },
  barista: { name: 'x', role: 'x', skin: '#c98a62', eye: '#2a1a10', brow: '#2a1810', shirt: '#e8dcc6', pants: '#33406e', shoe: '#3a2a1a', hair: '#2a1810', hairFringe: true, mouth: '#7a2f28',
    chestTex: chest('#e8dcc6', (x) => { x.fillStyle = '#2f6a50'; x.fillRect(3, 4, 10, 12); x.fillRect(4, 0, 1, 4); x.fillRect(11, 0, 1, 4); x.fillStyle = '#fff1da'; x.fillRect(6, 8, 4, 4); x.fillRect(10, 9, 1, 2); }) },
  achar: { name: 'آچار', role: 'herk-edit-kit', skin: '#d9a078', eye: '#3a5a3a', brow: '#5a3a24', shirt: '#e07a2a', pants: '#2f5f9a', shoe: '#5a3a24', hair: '#5a3a24', mouth: '#7a3426',
    facePaint: (x) => { x.fillStyle = '#5a3a24'; x.fillRect(4, 10, 8, 1); x.fillRect(4, 9, 1, 1); x.fillRect(11, 9, 1, 1); x.fillStyle = '#6a5a4a'; x.fillRect(12, 12, 2, 1); },
    chestTex: chest('#e07a2a', (x) => { x.fillStyle = '#2f5f9a'; x.fillRect(3, 7, 10, 9); x.fillRect(3, 0, 2, 7); x.fillRect(11, 0, 2, 7); x.fillStyle = '#ffd34d'; x.fillRect(3, 7, 2, 1); x.fillRect(11, 7, 2, 1); x.fillStyle = '#23466f'; x.fillRect(5, 9, 6, 4); x.fillStyle = '#d5dbe4'; x.fillRect(6, 7, 1, 4); x.fillStyle = '#e8384a'; x.fillRect(9, 7, 1, 4); }),
    extras: [({ head, body, U, box, solid, arms }) => { const y = solid('#ffcf2e', 231); [[9.6, 2.4, 9.6, 7.4, 0], [7.8, 1.6, 7.8, 9.3, 0], [2, 1, 9.8, 10.2, 0], [9.8, .9, 3.4, 6.5, 5.6]].forEach(([w, h, d, b, z]) => { const m = box(w * U, h * U, d * U, y); m.position.set(0, b * U, z * U); m.castShadow = false; head.add(m); });
      const m = solid('#c9d0da', 233), G = new THREE.Group(), r = box(1.8 * U, 11 * U, 1.1 * U, m); G.add(r); [[-1.7, 6.6, 1.5, 3.2], [1.7, 6.6, 1.5, 3.2], [0, 5.2, 4.6, 1.6]].forEach(([a, b, w, h]) => { const q = box(w * U, h * U, 1.1 * U, m); q.position.set(a * U, b * U, 0); G.add(q); }); const e = box(3.4 * U, 2.4 * U, 1.1 * U, m); e.position.y = -5.8 * U; G.add(e); G.rotation.set(1.5, 0, -.35); G.position.set(1 * U, -12.6 * U, 1.8 * U); G.scale.setScalar(.9); arms[1].add(G); }] },
  action: { name: 'اکشن', role: 'agent-video-toolkit', skin: '#f0bf98', eye: '#2a2a3a', brow: '#2a1a14', shirt: '#f2efe8', pants: '#3a3f4e', shoe: '#8a4a2a', hair: '#2a1a14', mouth: '#7a2f28',
    facePaint: (x) => { x.fillStyle = '#2a1a14'; x.fillRect(5, 10, 6, 1); x.fillRect(4, 9, 2, 1); x.fillRect(10, 9, 2, 1); x.fillRect(7, 14, 2, 2); },
    chestTex: chest('#f2efe8', (x) => { x.fillStyle = '#2f8f7a'; x.fillRect(0, 0, 4, 16); x.fillRect(12, 0, 4, 16); x.fillStyle = '#247060'; x.fillRect(1, 8, 3, 1); x.fillRect(12, 8, 3, 1); x.fillStyle = '#ff5a4a'; x.fillRect(5, 0, 6, 2); x.fillRect(6, 2, 4, 2); x.fillRect(7, 4, 2, 3); }),
    extras: [({ head, U, box, solid, pix, arms }) => { const c = solid('#2f8f7a', 241), w = solid('#f2efe8', 243); [[8.9, 3, 8.9, 7.6, 0, c], [7.4, 1.2, 7.4, 9.6, 0, c], [7, .8, 4.2, 6.5, 6, w]].forEach(([a, h, d, y, z, m]) => { const b = box(a * U, h * U, d * U, m); b.position.set(0, y * U, z * U); b.castShadow = false; head.add(b); });
      const rd = solid('#ff5a4a', 245), G = new THREE.Group(); [[2.2, -3.4, rd], [3.4, -1.4, rd], [4.8, .6, w], [6.4, 2.6, rd], [7.6, 4.2, w]].forEach(([s, y, m]) => { const b = box(s * U, 2.1 * U, s * U, m); b.position.y = y * U; G.add(b); }); G.rotation.set(1.2, 0, -.5); G.position.set(1.4 * U, -12.8 * U, 3 * U); G.scale.setScalar(.85); arms[1].add(G); }] },
  pari: { name: 'پری', role: 'Pireel', skin: '#ffd9c4', eye: '#7a3fc0', shirt: '#c78bff', pants: '#f3d9ff', shoe: '#ff8fd0', hair: '#ff9ed8', hairFringe: true, mouth: '#c03a6a',
    facePaint: (x) => { x.fillStyle = '#ff9ab8'; x.fillRect(2, 10, 2, 1); x.fillRect(12, 10, 2, 1); x.fillStyle = '#ffe85a'; x.fillRect(13, 12, 1, 1); },
    chestTex: chest('#c78bff', (x) => { x.fillStyle = '#f3d9ff'; x.fillRect(4, 0, 8, 3); x.fillStyle = '#ffe85a'; [[8, 5], [7, 6], [8, 6], [9, 6], [6, 7], [7, 7], [8, 7], [9, 7], [10, 7], [7, 8], [8, 8], [9, 8], [6, 9], [10, 9]].forEach(([a, b]) => x.fillRect(a, b, 1, 1)); x.fillStyle = '#fff'; [[2, 5], [13, 6], [3, 12], [12, 13], [8, 13]].forEach(([a, b]) => x.fillRect(a, b, 1, 1)); }),
    extras: [({ head, body, U, box, solid, arms }) => { const g = solid('#ffd84a', 251), h = solid('#ff9ed8', 253), pk = solid('#ff5fa2', 255); const bd = box(8.8 * U, 1.2 * U, 8.8 * U, g); bd.position.y = 6.6 * U; bd.castShadow = false; head.add(bd); [-3, 0, 3].forEach((a, i) => { const s = box(1.5 * U, (i === 1 ? 3.4 : 2.2) * U, 1.2 * U, g); s.position.set(a * U, (i === 1 ? 8.6 : 8) * U, 3.8 * U); s.castShadow = false; head.add(s); }); const j = box(1 * U, 1 * U, .8 * U, pk); j.position.set(0, 7.9 * U, 4.6 * U); head.add(j);
      [-1, 1].forEach(s => { const k = box(1.5 * U, 10 * U, 6.4 * U, h); k.position.set(s * 4.7 * U, .2 * U, -1.2 * U); k.castShadow = false; head.add(k); }); const bk = box(9.4 * U, 12 * U, 1.6 * U, h); bk.position.set(0, -.8 * U, -4.6 * U); head.add(bk);
      const wg = new THREE.MeshStandardMaterial({ color: '#e9f4ff', transparent: true, opacity: .72, roughness: .3, emissive: '#8fb8ff', emissiveIntensity: .35 }); [-1, 1].forEach(s => { [[6, 9, 4.2, 3.4, .35], [4.4, 6, 3.6, -3, -.3]].forEach(([w, l, a, b, r]) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w * U, l * U, .4 * U), wg); m.position.set(s * (a + 1.4) * U, b * U, -3.4 * U); m.rotation.z = -s * r; m.rotation.y = s * .35; body.add(m); }); });
      const G = new THREE.Group(), st = box(1 * U, 11 * U, 1 * U, solid('#ffffff', 257)); G.add(st); const gl = new THREE.MeshStandardMaterial({ color: '#ffe85a', emissive: '#ffcf2e', emissiveIntensity: 1.3 }); [[4.6, 1.5, 0], [1.5, 4.6, 0], [3, 3, .785]].forEach(([w, l, r]) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w * U, l * U, 1.1 * U), gl); m.position.y = 7.4 * U; m.rotation.z = r; G.add(m); }); G.rotation.set(1.3, 0, -.45); G.position.set(1.2 * U, -12.4 * U, 2 * U); arms[1].add(G); }] },
};

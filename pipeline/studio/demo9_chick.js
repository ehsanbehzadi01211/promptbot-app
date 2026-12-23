// "The chick and the star": original character, drawn with the kit's brushes.
(() => {
  const line = (P, ...a) => inkLine(P.length === 2 ? [P[0], [(P[0][0] + P[1][0]) / 2, (P[0][1] + P[1][1]) / 2], P[1]] : P, ...a);
  const GY = 880, CX = 960, U = 33;
  function sky(t) {
    boilSeed('sky'); paint(rectPts(-300, -300, W + 600, H + 600), { wash: '#2b3a78', ink: null });
    [['#35488c', 700], ['#4a5aa0', 830], ['#7a6aa8', 940]].forEach(([c, y], i) => { boilSeed('band' + i); paint(ellPts(W / 2, y + 420, 1500, 460, 34, 8), { wash: c, ink: null }); });
    for (let i = 0; i < 34; i++) { boilSeed('s' + i); const x = hash(i) * (W + 200) - 100, y = hash(i + 100) * 560 - 20, tw = .55 + .45 * Math.sin(t * (2 + 2 * hash(i + 300)) + i); paint(starPts(x, y, (3 + 5 * hash(i + 200)) * tw, .35, 4), { wash: PAL.cream, washOp: 140 + 100 * tw, ink: null }); }
    boilSeed('moon'); paint(ellPts(330, 210, 78, 78, 26, 1.5), { wash: '#f7e7b8', ink: PAL.ink, sw: .9 }); paint(ellPts(305, 190, 16, 12, 12), { wash: '#e8d090', ink: null }); paint(ellPts(352, 236, 11, 9, 12), { wash: '#e8d090', ink: null });
    [[-60, 780, 620, 250, '#3f7a6a'], [1980, 800, 760, 270, '#3a6f66']].forEach(([x, y, a, b, c], i) => { boilSeed('far' + i); paint(ellPts(x, y + 60, a, b, 34, 2), { wash: c, ink: PAL.ink, sw: .8 }); });
    boilSeed('hill'); paint(ellPts(CX, GY + 330, 1350, 350, 48, 2), { wash: '#6fa85a', ink: PAL.ink, sw: 1.2 });
    for (let i = 0; i < 22; i++) { boilSeed('g' + i); const x = hash(i + 40) * 1900, dy = Math.abs(x - CX) ** 2 / 5200, y = GY + 10 + dy * .5 + hash(i) * 120, sw = wob(t, .5, hash(i) * 3) * 6; for (const k of [-1, 0, 1]) line([[x + k * 7, y], [x + k * 12 + sw, y - 24 - 9 * hash(i + k)]], .8, '#a9d07a', 'inkfine', .4); }
    [[430, 960, '#f2a0b0'], [1480, 950, '#f7d060'], [1250, 1010, '#f2a0b0'], [660, 1015, '#f7d060']].forEach(([x, y, c], i) => { boilSeed('f' + i); const s = wob(t, .5, i * .3) * 5; line([[x, y + 34], [x + s, y]], .9, '#3f6a3a', 'inkfine', .4); for (let k = 0; k < 5; k++) paint(ellPts(x + s + Math.cos(k * TAU / 5) * 10, y + Math.sin(k * TAU / 5) * 10, 8, 8, 9), { wash: c, ink: PAL.ink, sw: .4 }); paint(ellPts(x + s, y, 6, 6, 9), { wash: '#fff2c0', ink: null }); });
  }
  function star(x, y, r, t, happy) {
    glow(x, y, r * 2.8 * (1 + .06 * Math.sin(t * 8)), '#FFD96A', .8); push(); translate(x, y); rotate(wob(t, .7) * .14); boilSeed('star!');
    paint(starPts(0, 0, r, .54, 5), { wash: '#ffe27a', ink: PAL.ink, sw: 1.1 }); const e = r * .16;
    for (const s of [-1, 1]) paint(ellPts(s * e * 1.8, -e * .2, e * .5, e * .72, 10), { wash: PAL.ink, ink: null });
    line([[-e, e * 1.1], [0, e * (happy ? 1.9 : 1.6)], [e, e * 1.1]], .9, PAL.ink, 'ink', .6); for (const s of [-1, 1]) paint(ellPts(s * e * 3, e * 1.1, e * .6, e * .34, 10), { wash: '#f7a08a', ink: null }); pop();
  }
  // chick: x,y feet; o: dy, sq, look[2], wing 0..1, mood, blink
  function chick(x, y, u, t, o) {
    const sq = o.sq || 0, sx = 1 + sq * .5, sy = 1 - sq * .5; boilSeed('shadow'); paint(ellPts(x, y + 6, u * 3.6 * (1 - clamp(-(o.dy || 0) / 16) * .5), u * .55, 22), { wash: '#4c7f45', ink: null });
    push(); translate(x, y - u * .55 + (o.dy || 0) * u); rotate(o.rot || 0); scale(sx, sy);
    const air = (o.dy || 0) < -.4; for (const s of [-1, 1]) { boilSeed('leg' + s); line([[s * u * 1.1, -u * 1], [s * u * (air ? 1.5 : 1.1), u * (air ? .9 : .5)]], 1.7, '#e07a2a', 'ink', .2); for (const k of [-1, 0, 1]) line([[s * u * (air ? 1.5 : 1.1), u * (air ? .9 : .5)], [s * u * (air ? 1.5 : 1.1) + k * u * .55, u * (air ? 1.2 : .68)]], 1.5, '#e07a2a', 'ink', .2); }
    boilSeed('tail'); paint(through([[-u * 2.8, -u * 3.2], [-u * 4.6, -u * 4.6], [-u * 4.0, -u * 3.2], [-u * 4.7, -u * 2.8], [-u * 2.8, -u * 2]]), { wash: '#f3b93a', ink: PAL.ink, sw: 1 });
    boilSeed('body'); paint(ellPts(0, -u * 3.9, u * 3.4, u * 3.2, 34, 1.2), { wash: '#ffd84f', ink: PAL.ink, sw: 1.3 }); paint(ellPts(u * .3, -u * 2.7, u * 2.1, u * 1.6, 24, 1), { wash: '#fff0a8', ink: null });
    boilSeed('tuft'); for (const k of [-1, 0, 1]) line([[k * u * .25, -u * 7], [k * u * .75 + wob(t, 1, k * .2) * 5 - (o.dy || 0) * k, -u * (8.3 - Math.abs(k) * .35)]], 1.4, '#e08a1a', 'ink', .5);
    const w = o.wing || 0; for (const s of [-1, 1]) { boilSeed('w' + s); const a = s * (.25 + w * 1.5 + (s > 0 ? .1 : 0)); const bx = s * u * 3.0, by = -u * 4.4, L = u * 2.4; const tip = [bx + Math.sin(a) * L, by + Math.cos(a) * L]; paint(ellPts((bx + tip[0]) / 2, (by + tip[1]) / 2, u * .95, L * .62, 20, .8, -a), { wash: '#f7c23a', ink: PAL.ink, sw: 1.1 }); }
    const [lx, ly] = o.look || [0, 0], ex = u * (.35 + lx * .5), ey = -u * (4.9 + -ly * .45), bl = o.blink || (t % 3.1 < .12);
    for (const s of [-1, 1]) { boilSeed('e' + s); const X = ex + s * u * 1.15; if (o.mood === 'joy') line([[X - u * .45, ey + u * .15], [X, ey - u * .4], [X + u * .45, ey + u * .15]], 1.7, PAL.ink, 'ink', .7); else if (bl) line([[X - u * .42, ey], [X + u * .42, ey]], 1.5, PAL.ink, 'ink', .2); else { const big = o.mood === 'wow' ? 1.3 : 1; paint(ellPts(X, ey, u * .5 * big, u * .66 * big, 16), { wash: PAL.ink, ink: null }); paint(ellPts(X + u * (.14 + lx * .1), ey - u * .22, u * .18 * big, u * .2 * big, 10), { wash: PAL.cream, ink: null }); }
      if (o.mood === 'sad') line([[X - s * u * .55, ey - u * .75], [X + s * u * .45, ey - u * 1.15 + u * .7]], 1.2, PAL.ink, 'ink', .2);
      paint(ellPts(ex + s * u * 2, ey + u * 1.05, u * .5, u * .3, 12), { wash: '#ff9d7a', ink: null }); }
    boilSeed('beak'); const op = o.mood === 'joy' || o.mood === 'wow' ? .55 : .12, bx = ex + lx * u * .2; paint(through([[bx - u * .55, ey + u * .8], [bx, ey + u * .45], [bx + u * .55, ey + u * .8], [bx, ey + u * 1.15]]), { wash: '#f28a2a', ink: PAL.ink, sw: 1 }); if (op > .3) paint(through([[bx - u * .4, ey + u * .95], [bx + u * .4, ey + u * .95], [bx, ey + u * (1.1 + op)]]), { wash: '#b8402a', ink: PAL.ink, sw: .8 });
    if (o.mood === 'sad') { boilSeed('sw'); paint(ellPts(ex + u * 2.6, ey - u * .9 + ((t * 40) % 24), u * .2, u * .34, 10), { wash: '#9fd6f5', ink: PAL.ink, sw: .5 }); } pop();
  }
  function scene(t) {
    const J1 = jump(t, 1.55, 2.2, 5), J2 = jump(t, 2.75, 3.6, 9), H = [7.3, 7.85, 8.4].map((a, i) => jump(t, a, a + .5, 2.6 - i * .4)); const add = [J1, J2, ...H];
    const dy = add.reduce((s, j) => s + (j.dy || 0), 0), sq = add.reduce((s, j) => s + (j.sq || 0), 0) + .03 * Math.sin(t * 5) + spring(t, 6.55, 6, 16) * .25;
    const land = t > 6.5, sy0 = GY - U * 15.2, k = ease(seg(t, 5.1, 6.5)), sway = Math.sin(seg(t, 5.1, 6.5) * Math.PI * 3) * 90 * (1 - k * .9); const up = t < 5.1 ? wob(t, .45) * 10 - (t > 1.9 && t < 2.3 ? 16 : 0) - (t > 3.05 && t < 3.6 ? 22 : 0) : 0;
    const headY = GY + dy * U - U * 9.1 * (1 - sq * .5) ; const sx = CX + 150 * (1 - k) + sway, sy = land ? headY : lerp(sy0 + up, GY - U * 9.1, k);
    const mood = t < 3.7 ? (dy < -2 ? 'wow' : '') : t < 5.2 ? 'sad' : t < 7.1 ? 'wow' : 'joy'; const look = t < 3.7 ? [.6, 1] : t < 5.2 ? [-.3, -.5] : t < 6.5 ? [.4 * (1 - k), 1] : t < 7.1 ? [0, 1] : [0, .2];
    camBegin(CX, kf(t, [[0, 560], [4, 560], [6.8, 590], [9, 590]]), kf(t, [[0, 1], [3.6, 1.06], [5, 1.1], [7, 1.22], [9.6, 1.26]]));
    sky(t); if (!land) star(sx, sy, 62, t, t > 5); const wing = clamp((dy < -.4 ? .75 + .25 * Math.sin(t * 40) : 0) + (t > 7 ? .55 + .35 * Math.sin(t * 16) : 0));
    chick(CX, GY, U, t, { dy, sq, look, mood, wing, rot: t > 7 ? wob(t, 1.8) * .05 : 0 }); if (land) star(CX, sy, 62, t, true);
    if (t > 6.5) for (let i = 0; i < 9; i++) { const q = seg(t, 6.5 + i * .03, 7.3 + i * .03), a = -Math.PI / 2 + (i - 4) * .42; if (q > 0 && q < 1) { boilSeed('p' + i); paint(starPts(CX + Math.cos(a) * 270 * easeOut(q), GY - U * 8 + Math.sin(a) * 210 * easeOut(q), 24 * (1 - q), .3, 4, q * 3), { wash: PAL.cream, ink: null }); } }
    const c = toScreen(CX, GY - U * 5); camEnd(); if (t < .5) iris(...c, lerp(0, 1500, easeIn(t / .5))); if (t > 9.1) iris(...c, lerp(1500, 0, easeOut((t - 9.1) / .5)));
  }
  shots([[0, scene]]);
})();

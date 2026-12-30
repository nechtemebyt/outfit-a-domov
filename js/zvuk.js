// Jednoduché zvuky bez souborů
let ctx, zap = true;
export const nastavZvuk = z => { zap = z; };
function ton(f, t, d = .14, typ = 'sine', h = .12, f2) {
  const o = ctx.createOscillator(), g = ctx.createGain(), n = ctx.currentTime + t; o.type = typ; o.frequency.setValueAtTime(f, n); if (f2) o.frequency.exponentialRampToValueAtTime(f2, n + d);
  g.gain.setValueAtTime(.0001, n); g.gain.exponentialRampToValueAtTime(h, n + .012); g.gain.exponentialRampToValueAtTime(.0001, n + d); o.connect(g).connect(ctx.destination); o.start(n); o.stop(n + d + .03);
}
function sum(t, d, h, f) { const b = ctx.createBuffer(1, ctx.sampleRate * d, ctx.sampleRate), a = b.getChannelData(0); for (let i = 0; i < a.length; i++) a[i] = (Math.random() * 2 - 1) * (1 - i / a.length); const s = ctx.createBufferSource(), g = ctx.createGain(), q = ctx.createBiquadFilter(); q.type = 'bandpass'; q.frequency.value = f; g.gain.value = h; s.buffer = b; s.connect(q).connect(g).connect(ctx.destination); s.start(ctx.currentTime + t); }
const Z = {
  klik: () => ton(620, 0, .07, 'sine', .07, 820), oblec: () => { sum(0, .16, .22, 2600); ton(520, .02, .10, 'sine', .06, 700); }, svlec: () => sum(0, .14, .18, 1500),
  nakup: () => { ton(880, 0, .1, 'triangle', .1); ton(1320, .08, .2, 'triangle', .1); }, ne: () => ton(240, 0, .16, 'triangle', .1, 180), foto: () => { sum(0, .05, .4, 4200); sum(.07, .07, .3, 3000); },
  hvezda: i => ton([784, 988, 1175][i || 0], 0, .35, 'triangle', .13), vyhra: () => [523, 659, 784, 1047].forEach((f, i) => { ton(f, i * .12, .32, 'triangle', .13); ton(f / 2, i * .12, .3, 'sine', .08); }),
  konec: () => [523, 587, 698].forEach((f, i) => ton(f, i * .14, .3, 'triangle', .1)), potlesk: () => { for (let i = 0; i < 26; i++) sum(Math.random() * 1.5, .045, .16 + Math.random() * .12, 1300 + Math.random() * 1200); },
  postav: () => { ton(196, 0, .12, 'triangle', .16); ton(392, .1, .12, 'triangle', .12); [784, 988, 1319].forEach((f, i) => ton(f, .22 + i * .07, .25, 'sine', .09)); },
};
export function zvuk(k, a) { if (!zap) return; try { ctx ??= new (window.AudioContext || window.webkitAudioContext)(); if (ctx.state === 'suspended') ctx.resume(); Z[k]?.(a); } catch { /* bez zvuku */ } }

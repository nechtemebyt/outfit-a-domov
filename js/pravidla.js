// Bodování outfitů a soupeřky
import { VECI, TEMATA, ZAKAZNICE } from './veci.js';

const VAHA = { saty: 3, vrch: 1.5, spodek: 1.5, bunda: 1.4, boty: 1, taska: .7, hlava: .7, krk: .6, oci: .5, usi: .4 };
const omez = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
function hsl(hex) {
  const n = parseInt(hex.slice(1), 16), r = (n >> 16) / 255, g = (n >> 8 & 255) / 255, b = (n & 255) / 255, M = Math.max(r, g, b), m = Math.min(r, g, b), l = (M + m) / 2, d = M - m;
  if (!d) return [0, 0, l]; const s = d / (1 - Math.abs(2 * l - 1)), h = M === r ? (g - b) / d % 6 : M === g ? (b - r) / d + 2 : (r - g) / d + 4; return [(h * 60 + 360) % 360, s, l];
}
export function barvaVeci(v) { const b = v.barvy.main; return hsl(Array.isArray(b) ? b[0] : b); }
const neutralni = ([h, s, l]) => l > .90 || l < .26 || s < .22 || (h > 18 && h < 48 && s < .75 && l > .8) || (h > 14 && h < 40 && l < .5);
const rodina = ([h]) => h < 18 || h >= 340 ? 'cervena' : h < 45 ? 'oranzova' : h < 70 ? 'zluta' : h < 170 ? 'zelena' : h < 200 ? 'tyrkys' : h < 245 ? 'modra' : h < 290 ? 'fialova' : 'ruzova';
const NALADA = {
  pastel: ([, s, l]) => l > .68 ? 1 : l > .55 ? .55 : .15,
  tmave: ([, , l]) => l < .36 ? 1 : l < .5 ? .6 : l > .85 ? .35 : .2,
  teple: ([h, s, l]) => (h < 50 || h > 335) && s > .25 ? 1 : l > .85 || l < .28 ? .6 : .2,
  vyrazne: ([, s, l]) => s > .5 && l > .28 && l < .72 ? 1 : l < .28 || l > .9 ? .5 : .4,
  neutral: c => neutralni(c) ? 1 : c[1] < .45 || (c[0] > 195 && c[0] < 235) ? .85 : .3,
};
export function ohodnot(sady, tema, historie = [], nahoda = null) {
  const V = Object.values(sady).filter(Boolean).map(id => VECI[id]);
  let a = 0, w = 0, n = 0; const B = [];
  for (const v of V) {
    const q = VAHA[v.slot]; let s = .30; for (const k of v.styl) s += (tema.chce[k] || 0) - (tema.nechce.includes(k) ? .45 : 0);
    a += omez(s) * q; w += q; const c = barvaVeci(v); B.push(c); n += NALADA[tema.barvy](c) * q;
  }
  const zakl = (sady.saty ? 1 : (sady.vrch ? .5 : 0) + (sady.spodek ? .5 : 0)) * (sady.boty ? 1 : .8);
  const fam = new Set(B.filter(c => !neutralni(c)).map(rodina)).size, lad = [1, 1, .95, .7, .45][Math.min(4, fam)];
  const dopl = ['taska', 'hlava', 'krk', 'oci', 'usi'].filter(k => sady[k]).length;
  const nove = V.length ? V.filter(v => !historie.includes(v.id)).length / V.length : 0;
  const r = {
    tema: w ? 5 * (a / w) * zakl : 0, barvy: w ? 5 * (.5 * lad + .5 * n / w) * zakl : 0,
    doplnky: [1, 2.6, 4, 5, 4.8, 4.2][dopl], original: nahoda === null ? 2.4 + 2.6 * nove : nahoda,
  };
  r.celkem = r.tema * .46 + r.barvy * .24 + r.doplnky * .15 + r.original * .15;
  for (const k in r) r[k] = Math.round(omez(r[k], 0, 5) * 10) / 10;
  return r;
}
const vyber = a => a[Math.floor(Math.random() * a.length)];
function nahodny() {
  const po = {}; for (const v of Object.values(VECI)) (po[v.slot] ??= []).push(v.id); const s = {};
  if (Math.random() < .4) s.saty = vyber(po.saty); else { s.vrch = vyber(po.vrch); s.spodek = vyber(po.spodek); }
  if (Math.random() < .35) s.bunda = vyber(po.bunda); s.boty = vyber(po.boty);
  for (const k of ['taska', 'hlava', 'krk', 'oci', 'usi']) if (Math.random() < .4) s[k] = vyber(po[k]);
  return s;
}
export function soupelky(tema, kolo, krome, moje = {}) {
  const lide = ZAKAZNICE.filter(z => z.jmeno !== krome).sort(() => Math.random() - .5).slice(0, 2), z = 2.75 + Math.min(1.45, kolo * .085);
  const pouzite = new Set([moje.saty, moje.vrch, moje.bunda]); // ať nemají dvě totéž
  return lide.map((o, i) => {
    const cil = omez(z + (i ? -.45 : .25) + (Math.random() - .5) * .6, 1.8, 4.6); let nej = null;
    for (let k = 0; k < 90; k++) { const s = nahodny(); if ([s.saty, s.vrch, s.bunda].some(x => x && pouzite.has(x))) continue; const b = ohodnot(s, tema, [], 2.6 + Math.random() * 2), d = Math.abs(b.celkem - cil); if (!nej || d < nej.d) nej = { s, b, d }; }
    pouzite.add(nej.s.saty).add(nej.s.vrch).add(nej.s.bunda);
    return { osoba: o, sady: nej.s, body: nej.b };
  });
}
export function zakazky(kolo, posledni = []) {
  if (kolo === 0) return [{ tema: 'skola', kdo: 'Klára' }, { tema: 'pohovor', kdo: 'Nela' }, { tema: 'gauc', kdo: 'Bára' }];
  const t = TEMATA.filter(x => !posledni.includes(x.id)).sort(() => Math.random() - .5).slice(0, 3), l = [...ZAKAZNICE].sort(() => Math.random() - .5);
  return t.map((x, i) => ({ tema: x.id, kdo: l[i].jmeno }));
}

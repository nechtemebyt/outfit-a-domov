// Přání zákaznic, bodování outfitů, soupeřky, zakázky a cíle
import { VECI, KOLEKCE, TEMATA, ZAKAZNICE, STYLY, RODINY, VZORY_CO } from './veci.js';
import { STRIHY } from './strihy.js';

const omez = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), vyber = a => a[Math.floor(Math.random() * a.length)], michej = a => a.map(x => [Math.random(), x]).sort((p, q) => p[0] - q[0]).map(x => x[1]);
const HLAVNI = ['saty', 'vrch', 'spodek', 'bunda'], DOPLNKY = ['taska', 'hlava', 'krk', 'oci', 'usi', 'ruce', 'nohy'];
export const sady2veci = sady => Object.values(sady).filter(i => i && VECI[i]).map(i => VECI[i]);
export const oblecena = sady => !!(sady.saty || (sady.vrch && sady.spodek));

// ---------------------------------------------------------------- přání
// Každé přání je {d: druh, h: hodnota}. Ukládá se do zakázky, proto jen prostá data.
const KUSY = {
  saty: ['Chci šaty nebo overal', s => !!s.saty], sukne: ['Určitě sukni', s => !!s.spodek && SUKNE.test(VECI[s.spodek].model)], kalhoty: ['Radši kalhoty než sukni', s => !!s.spodek && !SUKNE.test(VECI[s.spodek].model)],
  bunda: ['Něco přes ramena, ať mi není zima', s => !!s.bunda], hlava: ['Něco na hlavu', s => !!s.hlava], oci: ['K tomu brýle', s => !!s.oci], krk: ['Něco kolem krku', s => !!s.krk], taska: ['Něco do ruky', s => !!s.taska],
  nohy: ['Punčochy nebo ponožky', s => !!s.nohy], ruce: ['Něco na ruce', s => !!s.ruce], usi: ['Náušnice', s => !!s.usi],
};
export const SUKNE = { test: m => /^sukne[kd]/.test(STRIHY[m]?.druh || '') };
const DRUH_CO = { tricka: 'tričko', topy: 'top nebo tílko', halenky: 'halenku', kosile: 'košili nebo vestu', svetry: 'svetr nebo rolák', mikiny: 'mikinu', kratke: 'krátké šaty', midi: 'šaty po kolena', dlouhe: 'dlouhé šaty', overaly: 'overal', kalhoty: 'kalhoty', dziny: 'džíny', kratasy: 'kraťasy', suknek: 'krátkou sukni', sukned: 'delší sukni', saka: 'sako', bundy: 'bundu', svetriky: 'svetřík', kabaty: 'kabát', prehozy: 'vestu nebo přehoz', tenisky: 'tenisky', lodicky: 'balerínky nebo lodičky', kozacky: 'kozačky', sandalky: 'sandály nebo pantofle', klobouky: 'klobouk', cepice: 'čepici', celenky: 'čelenku nebo šátek', satky: 'šálu nebo mašli', kabelky: 'kabelku' };
const hlavni = s => HLAVNI.filter(k => s[k]).map(k => VECI[s[k]]);
export const PRANI = {
  barva: { text: h => `Hlavně něco ${RODINY[h]}`, ok: (h, s) => hlavni(s).some(v => v.rodina === h || v.rodina2 === h && v.vzor) },
  nechci: { text: h => `Jen prosím nic ${RODINY[h]}`, ok: (h, s) => oblecena(s) && !sady2veci(s).some(v => v.rodina === h) },
  vzor: { text: h => `Miluju ${VZORY_CO[h]}`, ok: (h, s) => sady2veci(s).some(v => v.vzor === h) },
  styl: { text: h => `Ať je to ${STYLY[h]}, aspoň tři kousky`, ok: (h, s) => sady2veci(s).filter(v => v.styl.includes(h)).length >= 3 },
  kus: { text: h => KUSY[h][0], ok: (h, s) => KUSY[h][1](s) },
  druh: { text: h => `Chci ${DRUH_CO[h]}`, ok: (h, s) => sady2veci(s).some(v => v.druh === h) },
  doplnky: { text: h => `Aspoň ${h === 3 ? 'tři' : 'čtyři'} doplňky`, ok: (h, s) => DOPLNKY.filter(k => s[k]).length >= h },
};
export const splneno = (p, s) => PRANI[p.d].ok(p.h, s), textPrani = p => PRANI[p.d].text(p.h);
/** Vymyslí tři přání, která jdou splnit z toho, co hráč v šatníku opravdu má (a dohromady). */
export function prani(tema, mam, kolo) {
  const V = mam.map(i => VECI[i]), H = V.filter(v => HLAVNI.includes(v.slot)), poc = (a, f) => { const m = {}; for (const x of a) for (const k of f(x)) if (k) m[k] = (m[k] || 0) + 1; return m; };
  const bar = Object.entries(poc(H, v => [v.rodina])).filter(x => x[1] >= 3).map(x => x[0]), vz = Object.keys(poc(V, v => [v.vzor])), st = Object.entries(poc(V, v => [...v.styl])).filter(x => x[1] >= 8 && x[1] < V.length * .5).map(x => x[0]);
  const dr = Object.entries(poc(V, v => [v.druh])).filter(x => x[1] >= 5 && DRUH_CO[x[0]]).map(x => x[0]), ma = k => V.some(v => v.slot === k), kusy = Object.keys(KUSY).filter(k => ['sukne', 'kalhoty'].includes(k) ? V.some(v => v.slot === 'spodek' && SUKNE.test(v.model) === (k === 'sukne')) : ma(k)).filter(k => k !== 'kalhoty' || H.filter(v => v.slot === 'spodek').length > 3);
  for (let i = 0; i < 60; i++) {
    const A = michej([bar.length && { d: 'barva', h: vyber(bar) }, vz.length && Math.random() < .55 && { d: 'vzor', h: vyber(vz) }, st.length && { d: 'styl', h: vyber(st) }].filter(Boolean)).slice(0, 1);
    const B = michej([kusy.length && { d: 'kus', h: vyber(kusy) }, dr.length && { d: 'druh', h: vyber(dr) }, dr.length && { d: 'druh', h: vyber(dr) }, { d: 'doplnky', h: kolo > 4 && Math.random() < .5 ? 4 : 3 }, bar.length > 2 && { d: 'nechci', h: vyber(bar) }, st.length && { d: 'styl', h: vyber(st) }].filter(Boolean)).slice(0, 2), P = [...A, ...B];
    if (new Set(P.map(p => p.d + p.h)).size < 3 || (P.some(p => p.d === 'nechci') && P.some(p => p.d === 'barva' && P.some(q => q.d === 'nechci' && q.h === p.h)))) continue;
    if (P.filter(p => p.d === 'kus' && ['saty', 'sukne', 'kalhoty'].includes(p.h)).length > 1 || P.filter(p => p.d === 'styl').length > 1) continue;
    if (P.some(p => p.d === 'druh') && P.some(p => p.d === 'kus' && ['saty', 'sukne', 'kalhoty', 'bunda'].includes(p.h)) || P.filter(p => p.d === 'druh').length > 1) continue;
    if (P.some(p => p.d === 'kus' && p.h === 'nohy') && P.some(p => p.d === 'kus' && ['kalhoty'].includes(p.h))) continue;
    for (let k = 0; k < 400; k++) { const s = nahodny(tema, mam, true); if (P.every(p => splneno(p, s))) return P; }
  }
  return [{ d: 'doplnky', h: 3 }, { d: 'kus', h: ma('hlava') ? 'hlava' : 'taska' }, { d: 'barva', h: bar[0] || 'svetla' }];
}

// ---------------------------------------------------------------- hodnocení
function hsl(hex) {
  const n = parseInt(hex.slice(1), 16), r = (n >> 16) / 255, g = (n >> 8 & 255) / 255, b = (n & 255) / 255, M = Math.max(r, g, b), m = Math.min(r, g, b), l = (M + m) / 2, d = M - m;
  if (!d) return [0, 0, l]; const s = d / (1 - Math.abs(2 * l - 1)), h = M === r ? (g - b) / d % 6 : M === g ? (b - r) / d + 2 : (r - g) / d + 4; return [(h * 60 + 360) % 360, s, l];
}
const NEUTRAL = new Set(['svetla', 'hneda', 'cerna', 'leskla', 'seda']), VAHA = { saty: 3, vrch: 1.5, spodek: 1.5, bunda: 1.5, boty: 1, nohy: .6 };
/** Jak spolu barvy ladí: jedna až dvě výrazné rodiny jsou nejlepší, blízké odstíny nevadí. */
function ladeni(V) {
  const W = {}; for (const v of V) if (!NEUTRAL.has(v.rodina)) W[v.rodina] = (W[v.rodina] || 0) + (VAHA[v.slot] || .5);
  const R = Object.entries(W).filter(x => x[1] >= .6).map(x => x[0]), n = R.length; if (n < 2) return n ? 5 : 4.4; if (n > 3) return 2.4;
  const B = V.filter(v => R.includes(v.rodina) && HLAVNI.includes(v.slot)).map(v => hsl(Array.isArray(v.barvy.main) ? v.barvy.main[0] : v.barvy.main)); let sp = 0;
  for (const a of B) for (const b of B) { const d = Math.abs(a[0] - b[0]), h = Math.min(d, 360 - d); if (h > 65 && h < 140 && a[1] > .5 && b[1] > .5) sp = 1; }
  return (n === 2 ? 5 : 3.8) - sp * .7;
}
export function ohodnot(sady, zak, historie = [], nahoda = null) {
  const V = sady2veci(sady), P = zak.prani || [], spl = P.map(p => splneno(p, sady)), hot = oblecena(sady), nd = DOPLNKY.filter(k => sady[k]).length, nove = V.length ? V.filter(v => !historie.includes(v.id)).length / V.length : 0, lux = V.filter(v => v.darek).length;
  const r = { prani: P.length ? 1.4 + 3.6 * spl.filter(Boolean).length / P.length : 4, barvy: ladeni(V), doplnky: [1, 2.4, 3.6, 4.6, 5, 5, 4.6, 4.2][nd], original: nahoda ?? 2.2 + 2.2 * nove + Math.min(.6, lux * .3) };
  if (!sady.boty) { r.barvy -= .9; r.doplnky -= .6; } if (!hot) for (const k in r) r[k] *= .45;
  r.celkem = r.prani * .48 + r.barvy * .2 + r.doplnky * .16 + r.original * .16;
  for (const k in r) r[k] = Math.round(omez(r[k], 0, 5) * 10) / 10; r.spl = spl; r.lux = lux; return r;
}
export function nahodny(tema, z = KOLEKCE[tema], plny = false) {
  const po = {}; for (const i of z) (po[VECI[i].slot] ??= []).push(i); const s = {}, q = plny ? .72 : .5;
  if (po.saty && Math.random() < (po.saty.length > 9 ? .75 : .4) || !po.vrch) s.saty = vyber(po.saty); else { s.vrch = vyber(po.vrch); s.spodek = vyber(po.spodek); }
  if (po.bunda && Math.random() < .4) s.bunda = vyber(po.bunda); s.boty = vyber(po.boty);
  for (const k of DOPLNKY) if (po[k] && Math.random() < q * (k === 'nohy' ? .5 : 1)) s[k] = vyber(po[k]); return s;
}
export function soupelky(zak, kolo, uroven, moje = {}) {
  const lide = michej(ZAKAZNICE.filter(z => z.jmeno !== zak.kdo)).slice(0, 2), z = 2.9 + Math.min(.55, kolo * .05) + uroven * .22, pouzite = new Set([moje.saty, moje.vrch, moje.bunda]);
  return lide.map((o, i) => {
    const cil = omez(z + (i ? -.5 : .2) + (Math.random() - .5) * .6, 2, 4.65); let nej = null;
    for (let k = 0; k < 140; k++) { const s = nahodny(zak.tema, undefined, true); if ([s.saty, s.vrch, s.bunda].some(x => x && pouzite.has(x))) continue; const b = ohodnot(s, zak, [], 2.6 + Math.random() * 2), d = Math.abs(b.celkem - cil); if (!nej || d < nej.d) nej = { s, b, d }; }
    pouzite.add(nej.s.saty).add(nej.s.vrch).add(nej.s.bunda); return { osoba: o, sady: nej.s, body: nej.b };
  });
}

// ---------------------------------------------------------------- zakázky a dárky
export const moje = (tema, darky) => KOLEKCE[tema].filter(i => !VECI[i].darek || darky[i]);
/** Jedna zakázka pro každou otevřenou příležitost; dvě jsou „hvězdné“ (vyšší odměna). */
export function zakazky(S) {
  const T = TEMATA.filter(t => t.uroven <= S.uroven), lide = michej(ZAKAZNICE), hv = michej(T.filter(t => t.id !== S.posledni[0])).slice(0, T.length > 7 ? 3 : 2).map(t => t.id);
  return T.map((t, i) => ({ tema: t.id, kdo: lide[i % lide.length].jmeno, prosba: Math.floor(Math.random() * t.prosby.length), prani: prani(t.id, moje(t.id, S.darky), S.kolo), hvezdna: hv.includes(t.id) }));
}
export function darky(tema, mamDarky) {
  const z = michej(KOLEKCE[tema].filter(i => VECI[i].darek && !mamDarky[i])), r = []; while (z.length && r.length < 3) { const a = z.shift(), j = z.findIndex(x => VECI[x].slot !== VECI[a].slot); r.push(j >= 0 && z.length >= (3 - r.length) ? [a, z.splice(j, 1)[0]] : [a]); } return r;
}

// ---------------------------------------------------------------- cíle (tři najednou, po splnění přijde další)
const tvarS = (n, a, b) => n === 1 ? a : b;
export const CILE = {
  prehlidka: { text: n => `Předveď ${n} ${n < 5 ? 'outfity' : 'outfitů'}`, n: [2, 3, 5] }, vyhra: { text: n => `Vyhraj ${n === 1 ? 'přehlídku' : n + ' ' + (n < 5 ? 'přehlídky' : 'přehlídek')}`, n: [1, 2, 4] }, prani: { text: n => `Splň všechna přání ${n}×`, n: [1, 2, 4] },
  ruzne: { text: n => `Obleč ${n} různé příležitosti`, n: [2, 3, 4] }, hodnoceni: { text: n => `Získej hodnocení ${String(n).replace('.', ',')} nebo víc`, n: [4, 4.4, 4.7], max: 1 }, vzor: { text: n => `Předveď ${n} ${tvarS(n, 'kousek se vzorem', 'kousky se vzorem')}`, n: [2, 4, 4] },
  fanousci: { text: n => `Získej ${n} nových fanoušků`, n: [60, 200, 600] }, domov: { text: n => `Kup ${n === 1 ? 'jednu věc' : n + ' věci'} do domova`, n: [1, 2, 3] }, doplnky: { text: n => `Dej jí ${n} doplňků najednou`, n: [5, 5, 6], max: 1 }, darek: { text: () => 'Použij kousek z dárku', n: [1, 1, 1] },
};
export function novyCil(maji, uroven) { const k = vyber(Object.keys(CILE).filter(x => !maji.includes(x))), i = Math.min(2, Math.floor((uroven + Math.random() * 1.2) / 1.6)); return { d: k, n: CILE[k].n[i], mam: 0, odmena: Math.round([60, 110, 200][i] * (1 + uroven * .35) / 10) * 10 }; }

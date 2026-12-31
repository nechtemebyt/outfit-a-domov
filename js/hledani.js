// Hledání a filtry v šatníku
import { VECI, STYLY, DRUHY, VZORY_CO, KATEGORIE } from './veci.js';

const bez = s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''), kmen = w => w.length > 3 ? w.replace(/[aeiouy]+$/, '') : w;
export const BARVY_F = [['svetla', 'Bílá a krémová', '#fff6ea'], ['cerna', 'Černá', '#2e2a35'], ['seda', 'Šedá', '#a9a6b3'], ['hneda', 'Hnědá a béžová', '#b07a4c'], ['ruzova', 'Růžová', '#f27aa0'], ['cervena', 'Červená a vínová', '#d63c50'], ['oranzova', 'Oranžová a korálová', '#f58a55'], ['zluta', 'Žlutá', '#ffce4f'], ['zelena', 'Zelená', '#57a86b'], ['modra', 'Modrá', '#4f8bd0'], ['fialova', 'Fialová', '#9270cf'], ['leskla', 'Zlatá a stříbrná', 'linear-gradient(135deg,#f3d68a,#d9a441 48%,#eef1f6 52%,#aeb6c6)']];
const SYN = { saty: 'šaty', vrch: 'svršek top', spodek: 'spodek', bunda: 'bunda přes ramena', boty: 'boty obuv', nohy: 'ponožky punčochy', hlava: 'na hlavu', oci: 'brýle', krk: 'na krk šperky', usi: 'náušnice šperky', ruce: 'na ruce šperky', taska: 'taška do ruky' }, BARVA_S = { svetla: 'bílá světlá', cerna: 'černá tmavá', seda: 'šedá', hneda: 'hnědá béžová', ruzova: 'růžová', cervena: 'červená', oranzova: 'oranžová', zluta: 'žlutá', zelena: 'zelená', modra: 'modrá', fialova: 'fialová', leskla: 'lesklá třpytivá' };
const index = new Map();
function slova(v) { let w = index.get(v.id); if (!w) { w = [...new Set(bez([v.nazev, DRUHY[v.druh], v.vzor ? VZORY_CO[v.vzor] : '', [...v.styl].map(k => STYLY[k]).join(' '), SYN[v.slot], BARVA_S[v.rodina]].join(' ')).split(/[^a-z]+/).filter(x => x.length > 1))]; index.set(v.id, w); } return w; }
function lev1(a, b) { // nejvýš jeden překlep
  if (Math.abs(a.length - b.length) > 1) return false; let i = 0, j = 0, e = 0; while (i < a.length && j < b.length) { if (a[i] === b[j]) { i++; j++; continue; } if (++e > 1) return false; if (a.length > b.length) i++; else if (a.length < b.length) j++; else { i++; j++; } } return e + (a.length - i) + (b.length - j) <= 1;
}
const VYNECH = new Set(['a', 'na', 'do', 's', 'se', 'v', 've', 'nebo', 'neco', 'nejake', 'pro']);
export function hledej(ids, dotaz) {
  const t = bez(dotaz).split(/[^a-z0-9]+/).filter(x => x && !VYNECH.has(x)); if (!t.length) return ids;
  const f = m => ids.filter(i => { const w = slova(VECI[i]); return t.every(x => w.some(y => m(y, x))); });
  const zn = t.filter(x => ids.some(i => slova(VECI[i]).some(w => w.startsWith(x) || kmen(w) === kmen(x)))); let r = f((w, x) => w.startsWith(x) || kmen(w) === kmen(x)); if (r.length) return r; r = f((w, x) => w.startsWith(x) || (x.length > 3 && (lev1(w, x) || lev1(kmen(w), kmen(x)) || lev1(w.slice(0, x.length), x)))); if (r.length || !zn.length || zn.length === t.length) return r;
  return ids.filter(i => zn.every(x => slova(VECI[i]).some(w => w.startsWith(x) || kmen(w) === kmen(x)))); // neznámé slovo se přeskočí
}
export const prazdny = () => ({ q: '', druh: null, barvy: [], vzor: null, styl: null, bez: null, jen: null });
export const pocetFiltru = F => F.barvy.length + ['druh', 'vzor', 'styl', 'bez', 'jen'].filter(k => F[k]).length;
/** `mimo` = který filtr vynechat (pro počty u voleb) */
export function filtruj(ids, F, S, mimo) {
  let r = ids; if (F.druh && mimo !== 'druh') r = r.filter(i => VECI[i].druh === F.druh);
  if (F.barvy.length && mimo !== 'barvy') r = r.filter(i => F.barvy.includes(VECI[i].rodina) || VECI[i].vzor && F.barvy.includes(VECI[i].rodina2)); if (F.bez && mimo !== 'bez') r = r.filter(i => VECI[i].rodina !== F.bez);
  if (F.vzor && mimo !== 'vzor') r = r.filter(i => F.vzor === 'hladke' ? !VECI[i].vzor : VECI[i].vzor === F.vzor); if (F.styl && mimo !== 'styl') r = r.filter(i => VECI[i].styl.includes(F.styl));
  if (F.jen === 'darek') r = r.filter(i => VECI[i].darek); return F.q ? hledej(r, F.q) : r;
}
/** Seskupí kousky podle druhu, v rámci druhu podle střihu (stejný střih v různých barvách je vedle sebe). */
export function skupiny(ids, nove) {
  const G = new Map(); for (const i of ids) { const k = nove[i] ? 'nove' : VECI[i].druh; (G.get(k) || G.set(k, []).get(k)).push(i); } const poradi = ['nove', ...Object.keys(DRUHY)], sl = KATEGORIE.flatMap(k => k[2]);
  return [...G].sort((a, b) => a[0] === 'nove' ? -1 : b[0] === 'nove' ? 1 : sl.indexOf(VECI[a[1][0]].slot) - sl.indexOf(VECI[b[1][0]].slot) || poradi.indexOf(a[0]) - poradi.indexOf(b[0])).map(([k, l]) => { const M = [...new Set(l.map(i => VECI[i].model))]; return [k, l.sort((a, b) => M.indexOf(VECI[a].model) - M.indexOf(VECI[b].model))]; });
}

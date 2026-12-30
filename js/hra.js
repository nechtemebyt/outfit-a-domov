// Hlavní řízení hry: stav, obrazovky a ovládání
import { nacti } from './modely.js';
import * as Svet from './svet.js';
import { Postava } from './postava.js';
import { VECI, START, STYLY, KATEGORIE, TEMATA, NALADY, ZAKAZNICE, JA, PLETE, VLASY, BARVY_VLASU, POKOJE } from './veci.js';
import { ohodnot, soupelky, zakazky } from './pravidla.js';
import { zvuk, nastavZvuk } from './zvuk.js';

const $ = (s, k = document) => k.querySelector(s), ui = $('#ui');
const IK = {
  mince: '<circle cx="12" cy="12" r="8.500"/><path d="M12 8v8M9.500 10h5M9.500 14h5"/>', hvezda: '<path d="M12 3l2.700 5.700 6.300.8-4.600 4.300 1.200 6.200L12 17l-5.600 3 1.200-6.200L3 9.500l6.300-.8z"/>',
  zpet: '<path d="M15 5l-7 7 7 7"/>', sipka: '<path d="M5 12h14M13 6l6 6-6 6"/>', zamek: '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>', ok: '<path d="M5 12.500l4.500 4.500L19 7.500"/>',
  plus: '<path d="M12 5v14M5 12h14"/>', stetec: '<path d="M4 20c3 0 5-1 5-4a3 3 0 0 0-5-1c-1 1 0 3-1 4zM9 14L19 4l1.500 1.500L11 16"/>', nastav: '<path d="M4 7h10M18 7h2M4 17h2M10 17h10"/><circle cx="16" cy="7" r="2.200"/><circle cx="8" cy="17" r="2.200"/>', x: '<path d="M6 6l12 12M18 6L6 18"/>',
  saty: '<path d="M9 3l1 3h4l1-3M10 6l-1 5-4 9h14l-4-9-1-5"/>', seznam: '<path d="M8 4h8v3H8zM6 5H5v16h14V5h-1M9 12h6M9 16h4"/>', dvere: '<path d="M6 21V4h12v17M4 21h16M14.500 12.500v.1"/>', svlec: '<path d="M4 12a8 8 0 1 0 2.500-5.800M4 4v4h4"/>',
};
const ik = (k, pl = '') => `<svg class="i ${pl}" viewBox="0 0 24 24" aria-hidden="true">${IK[k]}</svg>`;
const hvezdy = n => Array.from({ length: 5 }, (_, i) => ik('hvezda', i < Math.round(n) ? 'pl' : '')).join('');
const desetina = n => n.toFixed(1).replace('.', ',');
const sklon = (n, a, b, c) => `${n} ${n === 1 ? a : n > 1 && n < 5 ? b : c}`;
const tema = id => TEMATA.find(t => t.id === id), osoba = j => ZAKAZNICE.find(z => z.jmeno === j);

// ---------------------------------------------------------------- stav a ukládání
const KLIC = 'outfit-a-domov-1';
const novy = () => ({ v: 1, mince: 250, hvezdy: 0, celkem: 0, kolo: 0, vyhry: 0, vlastni: Object.fromEntries(START.map(i => [i, 1])), pokoje: { obyvak: {}, loznice: {} }, pokoj: 'obyvak', ja: { ...JA }, jaSady: { vrch: 'svetr_vanilka', spodek: 'dzinsy', boty: 'tenisky_bile' }, historie: [], posledni: [], nabidka: null, rozdelano: null, zvuk: true, kvalita: 'auto' });
let S = novy();
try { const u = JSON.parse(localStorage.getItem(KLIC)); if (u?.v === 1) { S = { ...S, ...u }; for (const i of START) S.vlastni[i] = 1; for (const k in S.vlastni) if (!VECI[k]) delete S.vlastni[k]; const cist = o => Object.fromEntries(Object.entries(o || {}).filter(([, i]) => VECI[i])); S.jaSady = cist(S.jaSady); if (S.rozdelano) S.rozdelano.sady = cist(S.rozdelano.sady); } } catch { /* první spuštění */ }
const uloz = () => { try { localStorage.setItem(KLIC, JSON.stringify(S)); } catch { /* bez ukládání */ } };
nastavZvuk(S.zvuk);

// ---------------------------------------------------------------- pomůcky
let kus = []; // konfety
let obr = {}, postavy = [], casovace = [];
const portretni = () => innerHeight > innerWidth;
const po = (ms, f) => { const t = setTimeout(f, ms); casovace.push(t); return t; };
function prepni(jm, def) { obr.konec?.(); kus = []; casovace.forEach(clearTimeout); casovace = []; postavy.forEach(p => p.zrus()); postavy = []; ui.innerHTML = ''; ui.className = jm; obr = { jm, ...def }; }
function pridej(p, x, y, z, ry = 0) { p.g.position.set(x, y, z); p.g.rotation.y = ry; Svet.aktivni.add(p.g); postavy.push(p); for (let i = 0; i < 25; i++) p.tik(.05); return p; }
function hlaska(t) { $('.hlaska')?.remove(); const e = document.createElement('div'); e.className = 'hlaska'; e.setAttribute('role', 'status'); e.textContent = t; ui.append(e); setTimeout(() => e.remove(), 2600); }
const penize = () => `<div class="penize"><div class="chip" id="cM" title="Mince na oblečení">${ik('mince')}<span>${S.mince}</span></div><div class="chip" id="cH" title="Hvězdy na zařizování">${ik('hvezda')}<span>${S.hvezdy}</span></div></div>`;
function obnovPenize() { for (const [i, v] of [['#cM', S.mince], ['#cH', S.hvezdy]]) { const e = $(i); if (!e) continue; const s = $('span', e); if (s.textContent !== String(v)) { s.textContent = v; e.classList.remove('poskoc'); void e.offsetWidth; e.classList.add('poskoc'); } } }
function okno(html, trida = '') { const c = document.createElement('div'); c.className = 'clona'; c.innerHTML = `<div class="okno karta ${trida}" role="dialog" aria-modal="true">${html}</div>`; c.addEventListener('pointerdown', e => { if (e.target === c) c.zavri(); }); c.zavri = () => { c.remove(); }; ui.append(c); $('button', c)?.focus({ preventScroll: true }); return c; }
/** Kamera tak, aby se na šířku vešlo `sirka` metrů do volného místa */
function naSirku(sirka, volno, d) { const [W, H] = Svet.rozmer(); return 2 * Math.atan(sirka * (W / volno) * H / W / 2 / d) * 180 / Math.PI; }

// ---------------------------------------------------------------- domov
let uhel = 0, posun = 0;
function kameraDomov(hned) {
  if (portretni()) { const x = Math.max(-1.45, Math.min(1.45, posun)), v = $('.vyber'); return Svet.kam([x * .72 + .15, 1.5, 4.3], [x, 1.02, -1], 58, 0, v ? v.offsetHeight * .42 : 10, hned); }
  const P = false, a = uhel, c = P ? [.35, 1.62, 5.2] : [2.35, 1.5, 3.7], l = P ? [-.05, 1.02, -1] : [-.55, .86, -1], dx = c[0] - l[0], dz = c[2] - l[2], as = innerWidth / innerHeight;
  const fov = P ? Math.min(66, 2 * Math.atan(.40 / as) * 180 / Math.PI) : 2 * Math.atan(Math.tan(37 * Math.PI / 180) / Math.max(1.35, as)) * 180 / Math.PI;
  const v = $('.vyber'), dy = v ? v.offsetHeight * .42 : 0;
  Svet.kam([l[0] + dx * Math.cos(a) + dz * Math.sin(a), c[1], l[2] - dx * Math.sin(a) + dz * Math.cos(a)], l, fov, 0, dy, hned);
}
function domov() {
  const P = POKOJE.find(p => p.id === S.pokoj), st = S.pokoje[P.id], hot = P.sloty.filter(s => st[s.id] !== undefined).length, vse = hot === P.sloty.length;
  prepni('domov', { vel: () => kameraDomov(), konec: () => { uhel = 0; } });
  const jiny = POKOJE.find(p => p.id !== S.pokoj), otevreno = S.pokoj === 'loznice' || POKOJE[0].sloty.every(s => S.pokoje.obyvak[s.id] !== undefined);
  ui.innerHTML = `<div class="hore"><button class="kul" id="nast" aria-label="Nastavení">${ik('nastav')}</button><div class="karta stitek"><h1>${P.nazev}</h1><div class="prouzek"><i style="width:${hot / P.sloty.length * 100}%"></i></div><span>${vse ? 'Hotovo!' : `${hot} z ${P.sloty.length}<em> kousků hotovo</em>`}</span></div>
    <button class="kul" id="jinam" aria-label="${otevreno ? 'Přejít: ' + jiny.nazev : jiny.nazev + ' je zatím zamčená'}" title="${jiny.nazev}">${ik(otevreno ? 'dvere' : 'zamek')}</button>${penize()}</div>
    <div id="body"></div><div class="dole"><button class="btn sv" id="ja">${ik('saty')}Moje postava</button><button class="btn" id="zak">${ik('seznam')}${S.kolo ? 'Další zakázka' : 'První zakázka'}</button></div>`;
  Svet.scena('domov'); Svet.postavPokoj(P.id, st);
  const ja = pridej(new Postava(S.ja, S.jaSady), P.ja[0], 0, P.ja[1], .35); ja.poza = 'mava'; obr.ja = ja;
  const zivot = () => { ja.poza = ['stoj', 'bok', 'stoj', 'mava', 'stydi'][Math.floor(Math.random() * 5)]; po(3500 + Math.random() * 3500, zivot); }; po(2600, zivot);
  const body = $('#body');
  for (const q of P.sloty) {
    const ma = st[q.id] !== undefined, b = document.createElement('button'); b.className = 'plus' + (ma ? ' hot' : ''); b.innerHTML = ik(ma ? 'stetec' : 'plus') + `<span>${q.nazev}</span>`; b.setAttribute('aria-label', (ma ? 'Změnit: ' : 'Zařídit: ') + q.nazev); b.onclick = () => { zvuk('klik'); vyberVarianty(P, q); }; b.bod = q.bod; body.append(b);
  }
  obr.tik = () => { for (const b of body.children) { const [x, y, z] = Svet.naObrazovku(b.bod), m = 26; b.style.transform = `translate(${portretni() ? x : Math.min(innerWidth - m, Math.max(m, x))}px,${Math.min(innerHeight - 110, Math.max(100, y))}px)`; b.style.display = z && (!portretni() || (x > 14 && x < innerWidth - 14)) ? '' : 'none'; } };
  obr.tah = dx => { posun = Math.max(-1.45, Math.min(1.45, posun - dx * .0075)); uhel = Math.max(-.30, Math.min(.42, uhel - dx * .0022)); kameraDomov(); };
  obr.tuk = (x, y) => { const j = Svet.naObrazovku([P.ja[0], .85, P.ja[1]]); if (Math.hypot(j[0] - x, (j[1] - y) * .45) < 60) { ja.poskoc(); ja.poza = 'hura'; zvuk('klik'); return; } const s = Svet.trefa(x, y, Object.values(Svet.aktivni.userData.slotG)); if (s) { zvuk('klik'); vyberVarianty(P, P.sloty.find(q => q.id === s)); } };
  $('#nast').onclick = () => { zvuk('klik'); nastaveni(); };
  $('#zak').onclick = () => { zvuk('klik'); vyberZakazky(); }; $('#ja').onclick = () => { zvuk('klik'); satna(null); };
  $('#jinam').onclick = () => { if (!otevreno) { zvuk('ne'); hlaska('Ložnice se odemkne, až bude hotový celý obývák.'); return; } zvuk('klik'); S.pokoj = jiny.id; uloz(); domov(); kameraDomov(true); };
  kameraDomov(true); if (portretni() && S.kolo === 1 && !hot && P.id === 'obyvak') hlaska('Táhni prstem do stran a prohlédni si celý pokoj.');
}
function vyberVarianty(P, q) {
  const st = S.pokoje[P.id], ma = st[q.id] !== undefined; let v = ma ? st[q.id] : 0; $('.vyber')?.remove(); $('#body').style.display = 'none'; $('.dole').style.display = 'none';
  const e = document.createElement('section'); e.className = 'vyber karta'; ui.append(e);
  const ukaz = () => { Svet.postavPokoj(P.id, st, { slot: q.id, varianta: v }); };
  const zavri = () => { e.remove(); $('#body').style.display = ''; $('.dole').style.display = ''; Svet.postavPokoj(P.id, st); obr.zpet = null; kameraDomov(); };
  const chybi = q.cena - S.hvezdy;
  const slovo = ma ? 'Použít' : chybi > 0 ? `Chybí ${sklon(chybi, 'hvězda', 'hvězdy', 'hvězd')}` : `Zařídit za ${q.cena}`;
  e.innerHTML = `<div class="popis"><h2>${q.nazev}</h2><button class="btn" id="koupit" ${!ma && chybi > 0 ? 'disabled' : ''}>${slovo}${!ma && chybi <= 0 ? ik('hvezda', 'pl') : ''}</button><button class="btn sv" id="zrus">Zpět</button></div><div class="karty"></div>`;
  const k = $('.karty', e);
  q.varianty.forEach((w, i) => {
    const b = document.createElement('button'); b.className = 'vec'; b.setAttribute('aria-pressed', i === v);
    if (w.model) { b.innerHTML = `<img alt=""><b>${w.nazev}</b>`; const [d] = [q.id === 'koberec' ? 'podlaha' : ['obrazy', 'zavesy', 'svetlo'].includes(q.id) ? 'stena' : 'dum']; k.append(b); Svet.nahled($('img', b), P.id + q.id + i, w.model, w.barvy, d); }
    else { b.innerHTML = `<div class="vzorek">${(w.steny || [w.podlaha]).map(c => `<i style="background:${c}"></i>`).join('')}</div><b>${w.nazev}</b>`; k.append(b); }
    b.onclick = () => { v = i; zvuk('klik'); for (const x of k.children) x.setAttribute('aria-pressed', x === b); ukaz(); };
  });
  $('#zrus', e).onclick = () => { zvuk('klik'); zavri(); }; obr.zpet = zavri;
  $('#koupit', e).onclick = () => {
    if (!ma) { if (S.hvezdy < q.cena) return; S.hvezdy -= q.cena; } st[q.id] = v; uloz(); zvuk(ma ? 'klik' : 'postav'); const u = uhel; if (!ma) konfety(50); zavri();
    if (!ma) { const vse = P.sloty.every(s => st[s.id] !== undefined); domov(); uhel = u; kameraDomov(true); obr.ja.poza = 'hura'; obr.ja.poskoc(); if (vse) { konfety(220); zvuk('vyhra'); hlaska(P.id === 'obyvak' ? 'Obývák je hotový! Odemkla se ložnice.' : 'Ložnice je hotová! Celý byt je zařízený.'); } }
  };
  posun = q.bod[0]; ukaz(); kameraDomov();
}
function vyberZakazky() {
  if (!S.nabidka) { S.nabidka = zakazky(S.kolo, S.posledni); uloz(); }
  const c = okno(`<div style="display:flex;justify-content:space-between;align-items:center;gap:12px"><h1>Koho dnes oblékneš?</h1><button class="kul" id="zx" aria-label="Zavřít">${ik('x')}</button></div><div class="zaklist"></div>`);
  const l = $('.zaklist', c); $('#zx', c).onclick = () => { zvuk('klik'); c.zavri(); };
  for (const z of S.nabidka) {
    const t = tema(z.tema), o = osoba(z.kdo), b = document.createElement('button'); b.className = 'zak';
    b.innerHTML = `<img alt="${o.jmeno}"><small>${o.jmeno}</small><h2>${t.nazev}</h2><p>${t.prosba}</p>`; l.append(b);
    b.onclick = () => { zvuk('klik'); satna(z); };
    const p = new Postava(o, { vrch: 'tee_bila' }); for (let i = 0; i < 20; i++) p.tik(.05); $('img', b).src = Svet.portret('p' + o.jmeno, p); p.zrus();
  }
}

// ---------------------------------------------------------------- šatna
let priblizeni = 1;
function kameraSatna(hned) {
  // postava se vejde mezi zadání nahoře a panel (na výšku) nebo okraj obrazovky (na šířku)
  const p = $('.panel').getBoundingClientRect(), P = portretni(), H = innerHeight, nad = $('.zadani').getBoundingClientRect().bottom, pod = P ? p.top : H - 34, misto = Math.max(120, pod - nad - 12);
  Svet.kam([0, 1.08, 6], [0, .87, 0], 2 * Math.atan(1.66 * H / misto / 12) * 180 / Math.PI / priblizeni, P ? 0 : (p.width + 22) / 2, H / 2 - (nad + pod) / 2, hned);
}
function satna(zak) {
  const ja = !zak, t = zak && tema(zak.tema), o = ja ? S.ja : osoba(zak.kdo);
  let sady = ja ? { ...S.jaSady } : S.rozdelano?.tema === zak.tema && S.rozdelano?.kdo === zak.kdo ? { ...S.rozdelano.sady } : {}, kat = ja ? 'vzhled' : 'vrch';
  priblizeni = 1; prepni('satna', { vel: () => kameraSatna(), zpet: () => domov() });
  ui.innerHTML = `<div class="hore"><button class="kul" id="zpet" aria-label="Zpět domů">${ik('zpet')}</button><div class="karta zadani">${ja ? '<h1>Moje postava</h1><p>Takhle budeš bydlet ve svém domově.</p>' : `<h1>${o.jmeno}: ${t.nazev}</h1><p>${t.prosba}</p><div class="tagy">${Object.keys(t.chce).map(k => `<span class="tag">${STYLY[k]}</span>`).join('')}<span class="tag">${NALADY[t.barvy].toLowerCase()}</span>${[...t.nechce].map(k => `<span class="tag ne" title="Tomuhle se vyhni">${STYLY[k]}</span>`).join('')}</div>`}</div>${penize()}</div>
    <section class="panel karta"><div class="zalozky" role="tablist"></div><div class="mrizka"></div><div class="pata">${ja ? '' : `<div class="shoda"><span>Jak to sedí k tématu</span><span class="hv" id="hv"></span></div>`}<button class="btn" id="dal"></button></div></section>
    <div class="toc"><button class="kul" id="svlec" aria-label="Svléknout všechno" title="Svléknout všechno">${ik('svlec')}</button></div>`;
  Svet.scena('satna'); const p = pridej(new Postava(o, sady), 0, .13, 0, 0); p.poza = 'mava'; po(1500, () => { p.poza = 'stoj'; });
  const zal = $('.zalozky'), mr = $('.mrizka'), dal = $('#dal');
  const kosik = () => Object.values(sady).filter(i => i && !S.vlastni[i]), cena = () => kosik().reduce((a, i) => a + VECI[i].cena, 0);
  const pata = () => {
    if (!ja) $('#hv').innerHTML = hvezdy(ohodnot(sady, t, S.historie.flat()).tema);
    const c = cena(), k = kosik().length, oblecena = sady.saty || (sady.vrch && sady.spodek); dal.disabled = c > S.mince || (!ja && !oblecena);
    dal.innerHTML = !ja && !oblecena ? 'Vyber svršek a spodek, nebo šaty' : c > S.mince ? `Chybí ${c - S.mince} mincí` : c ? `Koupit ${sklon(k, 'kousek', 'kousky', 'kousků')} za ${c}${ja ? '' : ' a jít'}${ik('mince')}` : ja ? `Hotovo${ik('ok')}` : `Jít na přehlídku${ik('sipka')}`;
  };
  const nasad = () => { p.oblec(o, sady); p.tik(0); if (ja) { if (!kosik().length) S.jaSady = { ...sady }; } else S.rozdelano = { ...zak, sady: { ...sady } }; uloz(); pata(); };
  const stavKarty = b => {
    const v = VECI[b.dataset.id], na = sady[v.slot] === v.id, zam = S.celkem < v.od && !S.vlastni[v.id]; b.setAttribute('aria-pressed', na); b.classList.toggle('zamek', zam);
    $('small', b).innerHTML = zam ? `${ik('zamek')}${S.celkem} z ${v.od} hvězd` : S.vlastni[v.id] ? `<span class="mam">${na ? 'Oblečeno' : 'Máš'}</span>` : `${ik('mince')}${v.cena}`; b.setAttribute('aria-label', `${v.nazev}, styl ${[...v.styl].map(k => STYLY[k]).join(', ')}`);
  };
  const ukaz = () => {
    zal.innerHTML = ''; for (const [k, n] of [...(ja ? [['vzhled', 'Vzhled']] : []), ...KATEGORIE]) { const b = document.createElement('button'); b.textContent = n; b.setAttribute('role', 'tab'); b.setAttribute('aria-selected', k === kat); b.onclick = () => { kat = k; zvuk('klik'); ukaz(); }; zal.append(b); if (k === kat) requestAnimationFrame(() => { zal.scrollLeft = b.offsetLeft - zal.clientWidth / 2 + b.offsetWidth / 2; }); }
    mr.innerHTML = ''; mr.scrollTop = 0; if (kat === 'vzhled') return vzhled();
    const sl = KATEGORIE.find(k => k[0] === kat)[2], por = v => S.vlastni[v.id] ? 0 : S.celkem >= v.od ? 1 : 2;
    for (const v of Object.values(VECI).filter(v => sl.includes(v.slot)).sort((a, b) => por(a) - por(b) || (por(a) === 2 ? a.od - b.od : sl.indexOf(a.slot) - sl.indexOf(b.slot)))) {
      const b = document.createElement('button'); b.className = 'vec'; b.dataset.id = v.id; b.innerHTML = `<img alt=""><b>${v.nazev}</b><em>${[...v.styl].slice(0, 2).map(k => STYLY[k]).join(', ')}</em><small></small>`; b.title = [...v.styl].map(k => STYLY[k]).join(', '); mr.append(b); stavKarty(b); Svet.nahled($('img', b), v.id, v.model, v.barvy);
      b.onclick = () => {
        if (S.celkem < v.od && !S.vlastni[v.id]) { zvuk('ne'); hlaska(`Odemkne se, až celkem získáš ${v.od} hvězd na přehlídkách.`); return; }
        if (sady[v.slot] === v.id) { delete sady[v.slot]; zvuk('svlec'); } else { sady[v.slot] = v.id; if (v.slot === 'saty') { delete sady.vrch; delete sady.spodek; } if (v.slot === 'vrch' || v.slot === 'spodek') delete sady.saty; zvuk('oblec'); p.poskoc(); p.poza = ['bok', 'stoj', 'mava', 'stydi'][Math.floor(Math.random() * 4)]; clearTimeout(obr.t); obr.t = po(1700, () => { p.poza = 'stoj'; }); }
        nasad(); for (const x of mr.children) stavKarty(x);
      };
    }
  };
  const vzhled = () => {
    const d = document.createElement('div'); d.className = 'vzhled'; const zm = (k, h) => { S.ja[k] = h; zvuk('oblec'); nasad(); ukaz(); };
    const rada = (nad, kusy) => { const h = document.createElement('h2'); h.textContent = nad; const r = document.createElement('div'); r.className = 'rada'; r.append(...kusy); d.append(h, r); };
    const bar = (k, l) => l.map((c, i) => { const b = document.createElement('button'); b.className = 'barva'; b.style.background = c; b.setAttribute('aria-label', 'Odstín ' + (i + 1)); b.setAttribute('aria-pressed', S.ja[k] === c); b.onclick = () => zm(k, c); return b; });
    const vol = (k, l) => l.map(([h, n]) => { const b = document.createElement('button'); b.className = 'volba'; b.textContent = n; b.setAttribute('aria-pressed', S.ja[k] === h); b.onclick = () => zm(k, h); return b; });
    rada('Obličej', vol('oblicej', [['usmev', 'Úsměv'], ['knoflik', 'Knoflík']])); rada('Pleť', bar('plet', PLETE)); rada('Účes', vol('vlasy', VLASY)); rada('Barva vlasů', bar('barvaVlasu', BARVY_VLASU)); mr.append(d);
  };
  $('#zpet').onclick = () => { zvuk('klik'); domov(); };
  $('#svlec').onclick = () => { sady = {}; zvuk('svlec'); nasad(); if (kat !== 'vzhled') for (const x of mr.children) stavKarty(x); };
  dal.onclick = () => { const c = cena(); if (c > S.mince) return; if (c) { S.mince -= c; for (const i of kosik()) S.vlastni[i] = 1; zvuk('nakup'); obnovPenize(); } if (ja) { S.jaSady = { ...sady }; uloz(); domov(); } else { uloz(); prehlidka(zak, sady); } };
  obr.tah = dx => { p.g.rotation.y += dx * .011; obr.setr = dx * .011; };
  obr.kolo = d => { priblizeni = Math.max(1, Math.min(2.1, priblizeni * (1 - d * .0012))); kameraSatna(); };
  obr.tik = () => { if (obr.setr && !drzi) { p.g.rotation.y += obr.setr; obr.setr *= .92; } };
  ukaz(); pata(); kameraSatna(true);
}

// ---------------------------------------------------------------- přehlídka
function prehlidka(zak, sady) {
  const t = tema(zak.tema), ja = { osoba: osoba(zak.kdo), sady, body: ohodnot(sady, t, S.historie.flat()), ja: true }, souper = soupelky(t, S.kolo, zak.kdo, sady), poradi = [souper[1], souper[0], ja];
  prepni('prehlidka', { vel: () => kameraMolo() });
  const sc = Svet.scena('prehlidka'), U = sc.userData; U.podium.visible = false; U.molo.visible = U.lem.visible = true;
  ui.innerHTML = `<div class="blesk"></div><div class="hore"><button class="btn sv" id="preskoc" style="margin-left:auto">Přeskočit${ik('sipka')}</button></div><div class="ohlas karta" aria-live="polite"></div>`;
  let z = 0; const kameraMolo = h => { const P = portretni(); Svet.kam([.55, 1.25, 8.4], [0, .92 + (P ? .1 : -.05), z * .5], P ? 27 : 19.5, 0, P ? 0 : 20, h); }; kameraMolo(true);
  let akt = null, i = -1, faze = 0, cas = 0; const bl = $('.blesk'), ohlas = $('.ohlas');
  const dalsi = () => {
    if (akt) { akt.zrus(); postavy = []; } i++; if (i >= 3) return vysledky(zak, t, ja, souper);
    const q = poradi[i]; akt = pridej(new Postava(q.osoba, q.sady), 0, .05, -1.3); akt.chuze = 1; faze = 0; cas = 0; ohlas.innerHTML = `${q.osoba.jmeno}${q.ja ? '<small>Tvůj outfit!</small>' : '<small>Soupeřka</small>'}`;
  };
  obr.tik = dt => {
    if (!akt) return; cas += dt;
    if (faze === 0) { akt.g.position.z = Math.min(2.7, -1.3 + cas * 1.75); z = akt.g.position.z; if (akt.g.position.z >= 2.7) { faze = 1; cas = 0; akt.chuze = 0; akt.poza = poradi[i].ja ? 'mava' : ['bok', 'stydi'][i]; akt.radost = 1; } }
    else if (faze === 1 && cas > .75) { faze = 2; cas = 0; bl.classList.remove('ted'); void bl.offsetWidth; bl.classList.add('ted'); zvuk('foto'); }
    else if (faze === 2 && cas > .85) { bl.classList.remove('ted'); void bl.offsetWidth; bl.classList.add('ted'); zvuk('foto'); faze = 3; dalsi(); }
    akt && (akt.g.rotation.y = faze === 0 ? 0 : Math.sin(cas * 2.4) * .22);
  };
  $('#preskoc').onclick = () => { zvuk('klik'); akt?.zrus(); postavy = []; akt = null; vysledky(zak, t, ja, souper); };
  dalsi();
}
function rada(b, t, s) {
  const k = Object.entries({ tema: b.tema, barvy: b.barvy, doplnky: b.doplnky, original: b.original }).sort((a, c) => a[1] - c[1])[0][0];
  if (b.celkem >= 4.6) return 'Porota je nadšená, na tomhle není co zlepšovat!';
  return { tema: `Příště hledej kousky, které jsou ${Object.keys(t.chce).map(x => STYLY[x]).join(' a ')}.`, barvy: `K tématu ladí ${NALADY[t.barvy].toLowerCase()}. Nejlépe vypadají dvě až tři barvy.`, doplnky: 'Přidej doplňky: taška, něco na hlavu a brýle nebo šperk udělají hodně.', original: 'Porota tyhle kousky už viděla. Zkus příště něco nového.' }[k];
}
function vysledky(zak, t, ja, souper) {
  const vse = [ja, ...souper].sort((a, b) => b.body.celkem - a.body.celkem || (a.ja ? -1 : 1)), misto = vse.indexOf(ja), odH = [3, 2, 1][misto], odM = [130, 90, 60][misto] + Math.round(ja.body.celkem * 18), pred = S.celkem;
  S.hvezdy += odH; S.mince += odM; S.celkem += odH; S.kolo++; if (!misto) S.vyhry++; S.historie = [Object.values(ja.sady).filter(Boolean), ...S.historie].slice(0, 3); S.posledni = [zak.tema, ...S.posledni].slice(0, 5); S.nabidka = null; S.rozdelano = null; uloz();
  const nove = Object.values(VECI).filter(v => v.od > pred && v.od <= S.celkem && !S.vlastni[v.id]);
  prepni('vysledky', { vel: () => kam(), zpet: () => domov() });
  const sc = Svet.scena('prehlidka'), U = sc.userData; U.podium.visible = true; U.molo.visible = U.lem.visible = false;
  const b = ja.body;
  ui.innerHTML = `<div class="hore">${penize()}</div><section class="vysl karta"><div><span class="tip" style="display:block">${t.nazev}</span><h1>${misto + 1}. místo${misto ? '' : '!'}</h1></div>${[['Téma', b.tema], ['Barvy', b.barvy], ['Doplňky', b.doplnky], ['Originalita', b.original]].map(([n, h]) => `<div><div class="r"><span>${n}</span><span>${desetina(h)}</span></div><div class="prouzek"><i data-s="${h * 20}" style="width:0"></i></div></div>`).join('')}<p class="tip">${rada(b, t)}</p></section>
    <section class="odm karta"><h2>Tvoje odměna</h2><div class="od" style="display:flex;gap:20px;flex-wrap:wrap"><div class="o">${ik('hvezda', 'pl')}+${odH}</div><div class="o">${ik('mince')}+${odM}</div></div>${nove.length ? `<b>Nově v šatníku</b><div class="novinky">${nove.slice(0, portretni() ? 4 : 6).map(v => `<div><img alt="" data-id="${v.id}">${v.nazev}</div>`).join('')}</div>` : ''}<div class="akce" style="display:flex;flex-direction:column;gap:12px"><button class="btn" id="domu">Zařizovat domov</button><button class="btn sv" id="dalsi">Další zakázka</button></div></section><div id="jm"></div>`;
  for (const im of ui.querySelectorAll('img[data-id]')) { const v = VECI[im.dataset.id]; Svet.nahled(im, v.id, v.model, v.barvy); }
  vse.forEach((q, i) => { const [x, y, z] = U.mista[i], p = pridej(new Postava(q.osoba, q.sady), x, y + .012, z, x * -.12); p.poza = i === 0 ? 'hura' : ['', 'tleska', 'bok'][i]; p.radost = i === 0 || q.ja ? 1 : 0; if (!i) po(300, () => p.poskoc()); q.p = p; const e = document.createElement('div'); e.className = 'jmenovka' + (q.ja ? ' ja' : ''); e.innerHTML = `${i + 1}. ${q.osoba.jmeno}<span>${ik('hvezda', 'pl')}${desetina(q.body.celkem)}</span>`; e.bod = [x, 0, z + .55]; $('#jm').append(e); });
  po(2600, () => { vse[0].p.poza = 'mava'; });
  const kam = h => { const P = portretni(), W = innerWidth, H = innerHeight, vl = P ? W : Math.max(W * .4, W - 2 * $('.vysl').offsetWidth - 90), nad = P ? $('.odm').getBoundingClientRect().bottom + 8 : 70, pod = P ? $('.vysl').getBoundingClientRect().top - 46 : H - 78;
    Svet.kam([0, 1.5, 9], [0, .98, 0], Math.max(naSirku(P ? 3.25 : 3.35, vl, 9), 2 * Math.atan(2.12 * H / Math.max(90, pod - nad) / 18) * 180 / Math.PI), 0, H / 2 - (nad + pod) / 2, h); }; kam(true);
  obr.tik = () => { for (const e of $('#jm').children) { const [x, y] = Svet.naObrazovku(e.bod); e.style.transform = `translate(${x}px,${y + 6}px) translateX(-50%)`; } U.balonky.forEach((o, i) => { o.position.y = 2.2 + i % 3 * .3 + Math.sin(performance.now() / 900 + i) * .06; }); };
  po(250, () => { for (const i of ui.querySelectorAll('[data-s]')) i.style.width = i.dataset.s + '%'; }); for (let i = 0; i < odH; i++) po(700 + i * 260, () => zvuk('hvezda', i));
  zvuk('potlesk'); zvuk(misto ? 'konec' : 'vyhra'); if (!misto) { konfety(200); po(900, () => konfety(120)); }
  $('#domu').onclick = () => { zvuk('klik'); domov(); }; $('#dalsi').onclick = () => { zvuk('klik'); domov(); vyberZakazky(); };
}

// ---------------------------------------------------------------- nastavení
function nastaveni() {
  const c = okno(`<div style="display:flex;justify-content:space-between;align-items:center"><h1>Nastavení</h1><button class="kul" id="zx" aria-label="Zavřít">${ik('x')}</button></div>
    <div class="nast"><div class="r"><span>Zvuky</span><button class="volba" id="nz" aria-pressed="${S.zvuk}">${S.zvuk ? 'Zapnuté' : 'Vypnuté'}</button></div><div class="r"><span>Kvalita obrazu</span><button class="volba" id="nk">${{ auto: 'Vysoká', nizka: 'Úsporná' }[S.kvalita]}</button></div>
    <p>Na přehlídkách získáš hvězdy a mince. Za mince kupuješ oblečení, za hvězdy zařizuješ domov. Pod názvem každého kousku je jeho styl, hledej ten, který ladí se zadáním.</p><p style="color:var(--mut)">Přehlídek: ${S.kolo}, z toho vyhraných: ${S.vyhry}. Hra se ukládá sama v tomto prohlížeči.</p><div class="r"><span>Začít úplně znovu</span><button class="volba" id="nr">Smazat postup</button></div></div>`, 'male');
  $('#zx', c).onclick = () => { zvuk('klik'); c.zavri(); };
  $('#nz', c).onclick = e => { S.zvuk = !S.zvuk; nastavZvuk(S.zvuk); uloz(); e.currentTarget.textContent = S.zvuk ? 'Zapnuté' : 'Vypnuté'; e.currentTarget.setAttribute('aria-pressed', S.zvuk); zvuk('klik'); };
  $('#nk', c).onclick = e => { S.kvalita = S.kvalita === 'nizka' ? 'auto' : 'nizka'; Svet.nastavKvalitu(S.kvalita); mereno = true; uloz(); e.currentTarget.textContent = S.kvalita === 'nizka' ? 'Úsporná' : 'Vysoká'; };
  let jiste = false; $('#nr', c).onclick = e => { if (!jiste) { jiste = true; e.currentTarget.textContent = 'Opravdu smazat?'; e.currentTarget.setAttribute('aria-pressed', true); return; } const { zvuk: z, kvalita: k } = S; S = { ...novy(), zvuk: z, kvalita: k }; uloz(); domov(); hlaska('Začínáš od začátku.'); };
}

// ---------------------------------------------------------------- konfety
const kc = $('#konfety'), kx = kc.getContext('2d');
function konfety(n) { if (matchMedia('(prefers-reduced-motion: reduce)').matches) return; for (let i = 0; i < n; i++) kus.push({ x: innerWidth * (.2 + Math.random() * .6), y: -20 - Math.random() * innerHeight * .4, vx: (Math.random() - .5) * 120, vy: 140 + Math.random() * 190, r: Math.random() * 6, vr: (Math.random() - .5) * 9, w: 7 + Math.random() * 8, c: ['#f59bb0', '#ffd27a', '#8fd0c4', '#b9a5e8', '#c43a66'][i % 5] }); }
function kresliKonfety(dt) {
  if (!kus.length) { if (kc.width > 1) kc.width = 1; return; } if (kc.width !== innerWidth || kc.height !== innerHeight) { kc.width = innerWidth; kc.height = innerHeight; } kx.clearRect(0, 0, kc.width, kc.height);
  kus = kus.filter(k => k.y < innerHeight + 30); for (const k of kus) { k.x += (k.vx + Math.sin(k.y / 45) * 40) * dt; k.y += k.vy * dt; k.r += k.vr * dt; kx.save(); kx.translate(k.x, k.y); kx.rotate(k.r); kx.scale(1, Math.abs(Math.cos(k.r * 1.7)) + .15); kx.fillStyle = k.c; kx.fillRect(-k.w / 2, -k.w / 3, k.w, k.w * .66); kx.restore(); }
}

// ---------------------------------------------------------------- vstup
const pl = $('#svet'); let drzi = null; const prsty = new Map(); let roztec = 0;
pl.addEventListener('pointerdown', e => { prsty.set(e.pointerId, e); drzi = { x: e.clientX, y: e.clientY, d: 0 }; obr.setr = 0; try { pl.setPointerCapture(e.pointerId); } catch { /* */ } });
pl.addEventListener('pointermove', e => {
  if (!prsty.has(e.pointerId)) return; prsty.set(e.pointerId, e);
  if (prsty.size === 2) { const [a, b] = [...prsty.values()], r = Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY); if (roztec) obr.kolo?.((roztec - r) * 4); roztec = r; if (drzi) drzi.d = 99; return; }
  if (!drzi) return; const dx = e.clientX - drzi.x; drzi.d += Math.abs(dx) + Math.abs(e.clientY - drzi.y); drzi.x = e.clientX; drzi.y = e.clientY; if (drzi.d > 6) obr.tah?.(dx);
});
const pust = e => { prsty.delete(e.pointerId); roztec = 0; if (drzi && drzi.d <= 6 && e.type === 'pointerup' && !$('.vyber')) obr.tuk?.(e.clientX, e.clientY); if (!prsty.size) drzi = null; };
pl.addEventListener('pointerup', pust); pl.addEventListener('pointercancel', pust);
pl.addEventListener('wheel', e => { e.preventDefault(); obr.kolo?.(e.deltaY); }, { passive: false });
addEventListener('keydown', e => { if (e.key === 'Escape') { const c = $('.clona'); if (c) c.zavri(); else obr.zpet?.(); } if (obr.jm === 'satna' && (e.key === 'ArrowLeft' || e.key === 'ArrowRight') && !e.target.closest?.('.zalozky')) obr.tah?.(e.key === 'ArrowLeft' ? -18 : 18); });
addEventListener('resize', () => { obr.vel?.(); });

// ---------------------------------------------------------------- smyčka a start
let minule = 0, snimku = 0, soucet = 0, mereno = false;
function smycka(n) {
  requestAnimationFrame(smycka); const skut = (n - minule) / 1000, dt = Math.min(.05, skut || .016); minule = n;
  if (!mereno && obr.jm && document.visibilityState === 'visible' && skut < 1) { snimku++; if (snimku > 90) soucet += skut; if (snimku === 210) { mereno = true; if (soucet / 120 > .036 && S.kvalita === 'auto') { Svet.nastavKvalitu('nizka'); } } }
  for (const p of postavy) p.tik(dt); obr.tik?.(dt); Svet.kresli(dt); Svet.tikNahledu(); kresliKonfety(dt);
}
async function spust() {
  const pr = $('#pruh'), st = $('#start');
  try {
    await nacti('../data/postava.js', h => { pr.style.width = 10 + h * 60 + '%'; }); await nacti('../data/dum.js', h => { pr.style.width = 70 + h * 30 + '%'; });
    Svet.start(pl); if (S.kvalita === 'nizka') Svet.nastavKvalitu('nizka'); domov(); ui.style.visibility = 'hidden'; requestAnimationFrame(smycka);
    st.innerHTML = `<button class="btn" id="hrat">${S.kolo ? 'Pokračovat' : 'Hrát'}${ik('sipka')}</button>`; const h = $('#hrat'); h.focus({ preventScroll: true });
    h.onclick = () => { zvuk('klik'); $('#uvod').classList.add('pryc'); $('#uvod').inert = true; ui.style.visibility = ''; if (!S.kolo && !S.rozdelano) vyberZakazky(); };
  } catch (e) {
    console.error(e); st.innerHTML = `<p><b>Hru se nepodařilo spustit.</b> Zkus stránku načíst znovu. Prohlížeč musí mít zapnutou 3D grafiku (WebGL).</p>`;
  }
}
window.__hra = { get S() { return S; }, domov, satna, prehlidka, uloz, get obr() { return obr; } };
spust();

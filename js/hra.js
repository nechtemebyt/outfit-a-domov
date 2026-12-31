// Hlavní řízení hry: stav, obrazovky a ovládání
import { nacti, chtej } from './modely.js';
import { BARVY_F, filtruj, prazdny, pocetFiltru, skupiny } from './hledani.js';
import * as Svet from './svet.js';
import { Postava } from './postava.js';
import { VECI, KOLEKCE, STYLY, KATEGORIE, DRUHY, VZORY_CO, TEMATA, STUDIO, ZAKAZNICE, JA, PLETE, VLASY, BARVY_VLASU, POKOJE } from './veci.js';
import { ohodnot, soupelky, zakazky, prani, splneno, textPrani, moje, darky, nahodny, oblecena, CILE, novyCil, sady2veci } from './pravidla.js';
import { zvuk, nastavZvuk } from './zvuk.js';

const $ = (s, k = document) => k.querySelector(s), ui = $('#ui');
const IK = {
  mince: '<circle cx="12" cy="12" r="8.500"/><path d="M12 8v8M9.500 10h5M9.500 14h5"/>', hvezda: '<path d="M12 3l2.700 5.700 6.300.8-4.600 4.300 1.200 6.200L12 17l-5.600 3 1.200-6.200L3 9.500l6.300-.8z"/>', srdce: '<path d="M12 20S4 15 4 9.500A4.300 4.300 0 0 1 12 7a4.300 4.300 0 0 1 8 2.500C20 15 12 20 12 20z"/>',
  lupa: '<circle cx="11" cy="11" r="6.500"/><path d="M16 16l4.500 4.500"/>', filtr: '<path d="M4 7h16M7 12h10M10 17h4"/>',
  zpet: '<path d="M15 5l-7 7 7 7"/>', sipka: '<path d="M5 12h14M13 6l6 6-6 6"/>', ok: '<path d="M5 12.500l4.500 4.500L19 7.500"/>', plus: '<path d="M12 5v14M5 12h14"/>', stetec: '<path d="M4 20c3 0 5-1 5-4a3 3 0 0 0-5-1c-1 1 0 3-1 4zM9 14L19 4l1.500 1.500L11 16"/>',
  nastav: '<path d="M4 7h10M18 7h2M4 17h2M10 17h10"/><circle cx="16" cy="7" r="2.200"/><circle cx="8" cy="17" r="2.200"/>', x: '<path d="M6 6l12 12M18 6L6 18"/>', saty: '<path d="M9 3l1 3h4l1-3M10 6l-1 5-4 9h14l-4-9-1-5"/>', seznam: '<path d="M8 4h8v3H8zM6 5H5v16h14V5h-1M9 12h6M9 16h4"/>',
  dvere: '<path d="M6 21V4h12v17M4 21h16M14.500 12.500v.1"/>', svlec: '<path d="M4 12a8 8 0 1 0 2.500-5.800M4 4v4h4"/>', dum: '<path d="M4 11l8-7 8 7M6 10v10h12V10M10 20v-6h4v6"/>', nahoru: '<path d="M12 19V5M6 11l6-6 6 6"/>', kostka: '<rect x="4" y="4" width="16" height="16" rx="4"/><path d="M8.500 8.500v.1M15.500 15.500v.1M12 12v.1M15.500 8.500v.1M8.500 15.500v.1"/>', darek: '<path d="M4 9h16v4H4zM5.500 13v7h13v-7M12 9v11M12 9C9 9 7 7.500 8 5.500S12 6 12 9c0-3 3-5.500 4-3.500S15 9 12 9z"/>', studio: '<path d="M4 10l1.500-5h13L20 10M4 10a2.700 2.700 0 0 0 5.300 0 2.700 2.700 0 0 0 5.400 0 2.700 2.700 0 0 0 5.300 0M5.500 13v7h13v-7M10 20v-4h4v4"/>',
};
const ik = (k, pl = '') => `<svg class="i ${pl}" viewBox="0 0 24 24" aria-hidden="true">${IK[k]}</svg>`;
const desetina = n => n.toFixed(1).replace('.', ','), cislo = n => Math.round(n).toLocaleString('cs-CZ');
const sklon = (n, a, b, c) => `${n} ${n === 1 ? a : n > 1 && n < 5 ? b : c}`;
const tema = id => TEMATA.find(t => t.id === id), osoba = j => ZAKAZNICE.find(z => z.jmeno === j), vyber = a => a[Math.floor(Math.random() * a.length)], velke = s => s[0].toUpperCase() + s.slice(1);

// ---------------------------------------------------------------- stav a ukládání
const KLIC = 'outfit-a-domov-2', STARY = 'outfit-a-domov-1', CENA = 90; // CENA = mince za jeden „díl“ nábytku
const novy = () => ({ v: 2, mince: 0, fanousci: 0, uroven: 0, kolo: 0, vyhry: 0, darky: {}, nove: {}, pokoje: { obyvak: {}, loznice: {} }, pokoj: 'obyvak', ja: { ...JA }, jaSady: { vrch: 'skola.tee_heart.pud_mal', spodek: 'skola.jeans.dzi', boty: 'skola.sneakers.bil' }, historie: {}, posledni: [], nabidka: null, rozdelano: null, cile: [], cilTema: [], zvuk: true, kvalita: 'auto' });
let S = novy(), prevedeno = false;
const cist = o => Object.fromEntries(Object.entries(o || {}).filter(([, i]) => VECI[i]));
try {
  const u = JSON.parse(localStorage.getItem(KLIC) || 'null');
  if (u?.v === 2) { S = { ...S, ...u }; S.jaSady = cist(S.jaSady); S.darky = Object.fromEntries(Object.keys(S.darky).filter(i => VECI[i]).map(i => [i, 1])); if (S.rozdelano) S.rozdelano.sady = cist(S.rozdelano.sady); }
  else { // převod uložené hry z první verze: domov, postava a úspory zůstávají
    const s = JSON.parse(localStorage.getItem(STARY) || 'null'); if (s?.v === 1 && s.kolo) { S.mince = Math.round((s.mince || 0) * .5 + (s.hvezdy || 0) * CENA); S.pokoje = { ...S.pokoje, ...s.pokoje }; S.pokoj = s.pokoj || 'obyvak'; S.ja = { ...S.ja, ...s.ja }; S.zvuk = s.zvuk ?? true; S.kvalita = s.kvalita || 'auto'; prevedeno = true; }
  }
} catch { /* první spuštění */ }
const uloz = () => { try { localStorage.setItem(KLIC, JSON.stringify(S)); } catch { /* bez ukládání */ } };
nastavZvuk(S.zvuk);
const doplnCile = () => { while (S.cile.length < 3) S.cile.push(novyCil(S.cile.map(c => c.d), S.uroven)); }; doplnCile();
/** Posune cíl; `presne` = porovnává se nejvyšší dosažená hodnota */
function cil(d, n = 1) { for (const c of S.cile) if (c.d === d) c.mam = CILE[d].max ? Math.max(c.mam, n) : Math.min(c.n, c.mam + n); }
const splnenyCil = c => c.mam >= c.n;

// ---------------------------------------------------------------- pomůcky
let kus = []; // konfety
let obr = {}, postavy = [], casovace = [];
const portretni = () => innerHeight > innerWidth;
const po = (ms, f) => { const t = setTimeout(f, ms); casovace.push(t); return t; };
function prepni(jm, def) { obr.konec?.(); kus = []; casovace.forEach(clearTimeout); casovace = []; postavy.forEach(p => p.zrus()); postavy = []; ui.innerHTML = ''; ui.className = jm; Svet.nastavTempo(5); obr = { jm, ...def }; }
function pridej(p, x, y, z, ry = 0) { p.g.position.set(x, y, z); p.g.rotation.y = ry; Svet.aktivni.add(p.g); postavy.push(p); for (let i = 0; i < 25; i++) p.tik(.05); return p; }
function hlaska(t) { $('.hlaska')?.remove(); const e = document.createElement('div'); e.className = 'hlaska'; e.setAttribute('role', 'status'); e.textContent = t; ui.append(e); setTimeout(() => e.remove(), 3000); }
const penize = () => `<div class="penize"><div class="chip" id="cM" title="Mince">${ik('mince')}<span>${cislo(S.mince)}</span></div><div class="chip" id="cF" title="Fanoušci">${ik('srdce', 'pl')}<span>${cislo(S.fanousci)}</span></div></div>`;
function obnovPenize() { for (const [i, v] of [['#cM', S.mince], ['#cF', S.fanousci]]) { const e = $(i); if (!e) continue; const s = $('span', e), z = e.hodnota ?? parseInt(s.textContent.replace(/\D/g, ''), 10); if (z === v) continue; e.hodnota = v; e.classList.remove('poskoc'); void e.offsetWidth; e.classList.add('poskoc'); const t0 = performance.now(), k = () => { if (e.hodnota !== v || !e.isConnected) return; const f = Math.min(1, (performance.now() - t0) / 700); s.textContent = cislo(z + (v - z) * f); if (f < 1) requestAnimationFrame(k); }; k(); } }
function okno(html, trida = '', zavirat = true) { const c = document.createElement('div'); c.className = 'clona'; c.innerHTML = `<div class="okno karta ${trida}" role="dialog" aria-modal="true">${html}</div>`; c.addEventListener('pointerdown', e => { if (e.target === c && zavirat) c.zavri(); }); c.zavri = () => { c.remove(); }; if (!zavirat) c.pevne = true; ui.append(c); $('button', c)?.focus({ preventScroll: true }); return c; }
const hlava = t => `<div class="ohl"><h1>${t}</h1><button class="kul" id="zx" aria-label="Zavřít">${ik('x')}</button></div>`;
function cekej(text) { const e = document.createElement('div'); e.className = 'clona cekani'; e.innerHTML = `<div class="karta">${text}<div class="nacit"><i></i></div></div>`; ui.append(e); return () => e.remove(); }
/** Kamera tak, aby se na šířku vešlo `sirka` metrů do volného místa */
function naSirku(sirka, volno, d) { const [W, H] = Svet.rozmer(); return 2 * Math.atan(sirka * (W / volno) * H / W / 2 / d) * 180 / Math.PI; }
const publikum = () => Math.round(Math.min(60, 4 + Math.sqrt(S.fanousci) * 1.6));

// ---------------------------------------------------------------- studio (hlavní obrazovka)
function kameraStudio(hned) {
  const uvod = !$('#uvod').classList.contains('pryc');
  if (portretni()) return Svet.kam([.25, 1.45, 7.2], [.05, 1.02, -.2], 43, 0, uvod ? -innerHeight * .12 : 0, hned);
  const as = innerWidth / innerHeight; Svet.kam([1.15, 1.5, 6.5], [.35, 1.12, -.6], 2 * Math.atan(Math.tan(17.5 * Math.PI / 180) * Math.min(1.25, 1.9 / Math.max(1.35, as))) * 180 / Math.PI, uvod ? -innerWidth * .2 : 0, 0, hned);
}
function studio(novinka) {
  const U = STUDIO[S.uroven], D = STUDIO[S.uroven + 1], muze = D && S.mince >= D.cena;
  prepni('studio', { vel: () => kameraStudio() }); const sc = Svet.studio(S.uroven);
  ui.innerHTML = `<div class="hore"><button class="kul" id="nast" aria-label="Nastavení">${ik('nastav')}</button><div class="karta stitek"><h1>${U.nazev}</h1><div class="tecky" aria-label="Úroveň ${S.uroven + 1} z 5">${STUDIO.map((_, i) => `<i class="${i <= S.uroven ? 'ma' : ''}"></i>`).join('')}</div>${D ? `<div class="prouzek"><i style="width:${Math.min(100, S.mince / D.cena * 100)}%"></i></div><span>${muze ? 'Můžeš se rozšířit!' : `${cislo(D.cena - S.mince)} mincí <em>do dalšího studia</em>`}</span>` : '<span>Nejvyšší úroveň</span>'}</div>${penize()}</div>
    <section class="cile karta"><h2>Cíle</h2><div id="cl"></div></section>
    <div class="dole"><button class="btn sv" id="dom">${ik('dum')}<span>Domov</span></button><button class="btn hlavni" id="zak">${ik('seznam')}${S.kolo ? 'Nová zakázka' : 'První zakázka'}</button>${D ? `<button class="btn sv ${muze ? 'blika' : ''}" id="vyl">${ik('nahoru')}<span>Vylepšit</span></button>` : ''}<button class="btn sv" id="ja">${ik('saty')}<span>Moje postava</span></button></div>`;
  const ja = pridej(new Postava(S.ja, S.jaSady), 0, sc.userData.y, 0, .12); obr.ja = ja; ja.poza = 'mava'; const zivot = () => { ja.poza = ['stoj', 'bok', 'stoj', 'mava', 'stydi'][Math.floor(Math.random() * 5)]; po(3500 + Math.random() * 3500, zivot); }; po(2200, zivot);
  const ukazCile = () => { const k = $('#cl'); k.innerHTML = ''; S.cile.forEach((c, i) => { const h = splnenyCil(c), e = document.createElement(h ? 'button' : 'div'); e.className = 'cil' + (h ? ' hotovy' : ''); e.innerHTML = `<b>${CILE[c.d].text(c.n)}</b><span>${h ? 'Vyzvednout' : CILE[c.d].max ? '' : `${Math.floor(c.mam)} z ${c.n}`}</span><small>${ik('mince')}${c.odmena}</small>`; if (h) e.onclick = () => { S.mince += c.odmena; S.cile.splice(i, 1); doplnCile(); uloz(); zvuk('nakup'); konfety(40); obnovPenize(); ukazCile(); const d = STUDIO[S.uroven + 1]; if (d && S.mince >= d.cena && !$('.blika')) po(800, () => studio()); }; k.append(e); }); }; ukazCile();
  $('#nast').onclick = () => { zvuk('klik'); nastaveni(); }; $('#zak').onclick = () => { zvuk('klik'); vyberZakazky(); }; $('#dom').onclick = () => { zvuk('klik'); domov(); }; $('#ja').onclick = () => { zvuk('klik'); satna(null); }; if (D) $('#vyl').onclick = () => { zvuk('klik'); vylepsit(); };
  obr.tuk = (x, y) => { const j = Svet.naObrazovku([0, .9, 0]); if (Math.hypot(j[0] - x, (j[1] - y) * .45) < 90) { ja.poskoc(); ja.poza = 'hura'; zvuk('klik'); } };
  obr.tah = dx => { ja.g.rotation.y += dx * .011; };
  kameraStudio(!novinka); if (novinka) { Svet.odkud([3.4, 2.6, 8.6], [.4, 1.3, -1], 52); Svet.nastavTempo(1.1); ja.poza = 'hura'; ja.radost = 1; ja.poskoc(); konfety(240); zvuk('vyhra'); po(3200, () => { ja.radost = 0; Svet.nastavTempo(5); }); }
}
function vylepsit() {
  const D = STUDIO[S.uroven + 1], T = TEMATA.filter(t => t.uroven === S.uroven + 1), chybi = D.cena - S.mince;
  const c = okno(`${hlava(D.nazev)}<p>${D.popis}</p><ul class="vyhody"><li>${ik('saty')}<span>Nové příležitosti: <b>${T.map(t => t.nazev).join(', ')}</b></span></li><li>${ik('mince')}<span>Větší odměny z každé přehlídky (${String(D.nasobek).replace('.', ',')}× základ)</span></li><li>${ik('srdce', 'pl')}<span>Rychleji přibývají fanoušci</span></li></ul><button class="btn" id="kup" ${chybi > 0 ? 'disabled' : ''}>${chybi > 0 ? `Chybí ${cislo(chybi)} mincí` : `Přestěhovat se za ${cislo(D.cena)}${ik('mince')}`}</button>`, 'male');
  $('#zx', c).onclick = () => { zvuk('klik'); c.zavri(); };
  $('#kup', c).onclick = async () => { if (S.mince < D.cena) return; const h = cekej('Stěhujeme se…'); try { await Svet.nactiStudio(S.uroven + 1); } catch { h(); hlaska('Nové studio se nepodařilo načíst. Zkontroluj připojení.'); return; } S.mince -= D.cena; S.uroven++; S.nabidka = null; uloz(); studio(true); hlaska(`${D.nazev} je tvůj! Přibyly nové příležitosti.`); Svet.nactiStudio(Math.min(4, S.uroven + 1)).catch(() => {}); };
}
function vyberZakazky() {
  const otevrene = TEMATA.filter(t => t.uroven <= S.uroven); if (!S.nabidka || S.nabidka.length !== otevrene.length || S.nabidka.some(z => !z.prani)) { S.nabidka = zakazky(S); uloz(); }
  const c = okno(`${hlava('Kam dnes vyrazíme?')}<div class="zaklist"></div>`, 'siroke'), l = $('.zaklist', c); $('#zx', c).onclick = () => { zvuk('klik'); c.zavri(); };
  for (const z of [...S.nabidka].sort((a, b) => b.hvezdna - a.hvezdna)) {
    const t = tema(z.tema), o = osoba(z.kdo), vse = KOLEKCE[t.id].length, mam = moje(t.id, S.darky).length, b = document.createElement('button'); b.className = 'zak' + (z.hvezdna ? ' hvezdna' : ''); b.dataset.t = t.id;
    b.innerHTML = `<div class="foto"><img alt=""><em>${ik('saty')}${mam} z ${vse}</em>${z.hvezdna ? `<strong>${ik('hvezda', 'pl')}Odměna +50 %</strong>` : ''}</div><small>${o.jmeno}</small><h2>${t.nazev}</h2><p>${t.prosby[z.prosba % t.prosby.length]}</p>`; l.append(b);
    b.onclick = () => { zvuk('klik'); satna(z); }; const p = new Postava(o, {}); for (let i = 0; i < 20; i++) p.tik(.05); $('img', b).src = Svet.portret('p' + o.jmeno + t.id, p, MISTA_BARVA[t.id]); p.zrus();
  }
  for (const t of TEMATA.filter(t => t.uroven > S.uroven)) { const b = document.createElement('div'); b.className = 'zak zavrena'; b.innerHTML = `<h2>${t.nazev}</h2><p>Otevře se, až budeš mít ${{ 1: 'krámek', 2: 'butik', 3: 'ateliér', 4: 'módní dům' }[t.uroven]}.</p>`; l.append(b); }
}
const MISTA_BARVA = { skola: '#bcdcf2', maturita: '#f0c9a8', vecirek: '#c9b4f2', piknik: '#cfe8b0', pyzamo: '#d6cdf6', podzim: '#f6cfa0', rande: '#f8c8bc', sport: '#c4e6e0', trhy: '#b9c9ee', pohovor: '#d3dde8', plaz: '#b4e6ee', koncert: '#e2b4e0', svatba: '#f8dbe2', pariz: '#e6dcf0' };

// ---------------------------------------------------------------- šatna
let priblizeni = 1, vyska = 0;
function kameraSatna(hned) {
  const p = $('.panel').getBoundingClientRect(), z = $('.zadani').getBoundingClientRect(), P = portretni(), H = innerHeight, posuv = P ? 0 : (p.width + 22 - Math.min(150, innerWidth * .08)) / 2, nad = P ? z.bottom : z.right > innerWidth / 2 - posuv - H * .13 ? z.bottom - 6 : 84, pod = P ? p.top : H - 30, misto = Math.max(120, pod - nad - 12), y = Svet.aktivni.userData.y;
  Svet.kam([0, 1.08 + y, 6], [0, .80 + y + (priblizeni > 1.15 ? vyska : 0), 0], 2 * Math.atan(1.70 * H / misto / 12) * 180 / Math.PI / priblizeni, posuv, H / 2 - (nad + pod) / 2, hned);
}
function satna(zak) {
  const ja = !zak, t = zak && tema(zak.tema), o = ja ? S.ja : osoba(zak.kdo); let kolekce = ja ? (S.jaKolekce && tema(S.jaKolekce)?.uroven <= S.uroven ? S.jaKolekce : 'skola') : zak.tema;
  let sady = ja ? { ...S.jaSady } : S.rozdelano?.tema === zak.tema && S.rozdelano?.kdo === zak.kdo ? { ...S.rozdelano.sady } : {}, kat = ja ? 'vzhled' : null;
  priblizeni = 1; prepni('satna', { vel: () => kameraSatna(), zpet: () => studio() });
  ui.innerHTML = `<div class="hore"><button class="kul" id="zpet" aria-label="Zpět do studia">${ik('zpet')}</button><div class="karta zadani">${ja ? '<h1>Moje postava</h1><p>Takhle budeš chodit po studiu i doma.</p>' : `<h1>${t.nazev}</h1><p>${o.jmeno}: „${t.prosby[zak.prosba % t.prosby.length]}“</p><ul class="prani" aria-label="Přání">${zak.prani.map((p, i) => `<li><button data-i="${i}" title="Ukázat v šatníku">${ik('ok')}<span>${textPrani(p)}</span></button></li>`).join('')}</ul>`}</div>${penize()}</div>
    <section class="panel karta">${ja ? '<div class="kolekce"><label for="kol">Kolekce</label><select id="kol"></select></div>' : ''}<div class="hled"><label class="pole">${ik('lupa')}<input id="q" type="search" placeholder="Hledat, třeba modré šaty" aria-label="Hledat v šatníku" autocomplete="off" enterkeyhint="search"></label><button class="volba" id="ff" aria-expanded="false">${ik('filtr')}<span>Filtry</span><b hidden></b></button></div><div class="zalozky" role="tablist"></div><div class="druhy"></div><div class="stav" aria-live="polite"></div><div class="telo"><div class="mrizka"></div><div class="filtry" hidden></div></div><div class="pata"><button class="btn" id="dal"></button></div></section>
    <div class="toc"><button class="kul" id="kostka" aria-label="Náhodný outfit" title="Náhodný outfit">${ik('kostka')}</button><button class="kul" id="svlec" aria-label="Svléknout všechno" title="Svléknout všechno">${ik('svlec')}</button></div>`;
  const sc = Svet.studio(S.uroven), p = pridej(new Postava(o, sady), 0, sc.userData.y, 0, 0); p.poza = 'mava'; po(1500, () => { p.poza = 'stoj'; }); if (zak) Svet.nactiMisto(zak.tema).catch(() => {});
  const zal = $('.zalozky'), mr = $('.mrizka'), dal = $('#dal'); let splMin = 0;
  const pata = () => {
    if (ja) { dal.innerHTML = `Hotovo${ik('ok')}`; return; } const hot = oblecena(sady), spl = zak.prani.map(q => splneno(q, sady)); ui.querySelectorAll('.prani li').forEach((l, i) => l.classList.toggle('ano', spl[i])); const n = spl.filter(Boolean).length; if (n > splMin) zvuk('hvezda', n - 1); splMin = n;
    dal.disabled = !hot; dal.innerHTML = hot ? `Jdeme ven${ik('sipka')}` : 'Vyber šaty, nebo svršek a spodek';
  };
  const nasad = () => { p.oblec(o, sady); p.tik(0); if (ja) S.jaSady = { ...sady }; else S.rozdelano = { ...zak, sady: { ...sady } }; uloz(); pata(); };
  const F = prazdny(), stavKarty = b => { const v = VECI[b.dataset.id]; if (!v) return; b.setAttribute('aria-pressed', sady[v.slot] === v.id); b.classList.toggle('novy', !!S.nove[v.id]); };
  const vse = () => moje(kolekce, S.darky), kateg = () => KATEGORIE.filter(k => vse().some(i => k[2].includes(VECI[i].slot))), vZalozce = () => { const k = KATEGORIE.find(k => k[0] === kat); return F.q || !k ? vse() : vse().filter(i => k[2].includes(VECI[i].slot)); };
  const videt = new IntersectionObserver(l => { for (const e of l) if (e.isIntersecting) { videt.unobserve(e.target); const v = VECI[e.target.dataset.id]; Svet.nahled($('img', e.target), v.id, v.model, v.barvy); } }, { root: mr, rootMargin: '260px 0px' }); obr.konec = () => videt.disconnect();
  const obnovK = () => { for (const x of mr.children) if (x.dataset.id) stavKarty(x); };
  const chip = (text, zap, f, extra = '') => { const b = document.createElement('button'); b.className = 'chipf'; b.innerHTML = text + extra; b.setAttribute('aria-pressed', zap); b.onclick = () => { zvuk('klik'); f(); }; return b; };
  const zalozka = (k, scroll = true) => { kat = k; F.druh = null; if (k === 'vzhled') zrusF(); vyska = { hlava: .42, sperky: .3, boty: -.55, spodek: -.2, vrch: .12, taska: -.1 }[k] || 0; kameraSatna(); ukaz(scroll); };
  const zrusF = () => { Object.assign(F, prazdny()); const q = $('#q'); if (q) q.value = ''; };
  const ukaz = () => {
    const K = kateg(); if (!kat || (kat !== 'vzhled' && !K.some(k => k[0] === kat))) kat = K[0][0] === 'saty' && vse().filter(i => VECI[i].slot === 'saty').length < 5 ? K[1][0] : K[0][0]; const obl = kat === 'vzhled' && !F.q;
    zal.innerHTML = ''; for (const [k, n, sl] of [...(ja ? [['vzhled', 'Vzhled', []]] : []), ...K]) { const b = document.createElement('button'); b.textContent = n; b.setAttribute('role', 'tab'); b.setAttribute('aria-selected', k === kat && !F.q); if (vse().some(i => S.nove[i] && sl.includes(VECI[i].slot))) b.classList.add('tecka'); b.onclick = () => { zvuk('klik'); if (F.q) { F.q = ''; $('#q').value = ''; } zalozka(k); }; zal.append(b); if (k === kat) requestAnimationFrame(() => { zal.scrollLeft = b.offsetLeft - zal.clientWidth / 2 + b.offsetWidth / 2; }); }
    seznam();
  };
  const seznam = () => {
    const obl = kat === 'vzhled' && !F.q, dr = $('.druhy'), st = $('.stav'), panel = $('.panel'); panel.classList.toggle('bezfiltru', obl); videt.disconnect(); mr.innerHTML = ''; mr.scrollTop = 0; dr.innerHTML = st.innerHTML = ''; if (obl) return vzhled();
    const zdroj = vZalozce(), ids = filtruj(zdroj, F, S), bezD = filtruj(zdroj, F, S, 'druh'), D = Object.keys(DRUHY).filter(d => bezD.some(i => VECI[i].druh === d) || d === F.druh);
    if (D.length > 1) { dr.append(chip('Vše', !F.druh, () => { F.druh = null; seznam(); }, ` <i>${bezD.length}</i>`)); for (const d of D) dr.append(chip(DRUHY[d], F.druh === d, () => { F.druh = F.druh === d ? null : d; seznam(); }, ` <i>${bezD.filter(i => VECI[i].druh === d).length}</i>`)); }
    const n = pocetFiltru(F) - (F.druh ? 1 : 0), c = $('#ff b'); c.hidden = !n; c.textContent = n; const pocet = document.createElement('span'); pocet.textContent = sklon(ids.length, 'kousek', 'kousky', 'kousků') + (F.q ? ' v celém šatníku' : ''); if (n || F.q) st.append(pocet);
    const pryc = (t, f) => { const b = document.createElement('button'); b.className = 'pryc'; b.innerHTML = t + ik('x'); b.setAttribute('aria-label', 'Zrušit filtr'); b.onclick = () => { zvuk('klik'); f(); seznam(); if (!$('.filtry').hidden) kresliF(); }; st.append(b); };
    for (const b of F.barvy) { const [, nz, h] = BARVY_F.find(x => x[0] === b); pryc(`<i style="background:${h}"></i>${nz}`, () => { F.barvy = F.barvy.filter(x => x !== b); }); } if (F.bez) pryc('Bez: ' + BARVY_F.find(x => x[0] === F.bez)[1].toLowerCase(), () => { F.bez = null; }); if (F.vzor) pryc(F.vzor === 'hladke' ? 'Bez vzoru' : velke(VZORY_CO[F.vzor]), () => { F.vzor = null; }); if (F.styl) pryc(velke(STYLY[F.styl]), () => { F.styl = null; }); if (F.jen) pryc('Z dárků', () => { F.jen = null; });
    if (!ids.length) { const e = document.createElement('div'); e.className = 'nic'; e.innerHTML = '<b>Tady nic takového není.</b><p>Zkus jiné slovo nebo zruš některý filtr.</p>'; const b = document.createElement('button'); b.className = 'volba'; b.textContent = 'Zrušit hledání a filtry'; b.onclick = () => { zvuk('klik'); zrusF(); ukaz(); }; e.append(b); mr.append(e); return; }
    const G = skupiny(ids, S.nove); if (F.q) G.sort((a, b) => b[1].length - a[1].length); for (const [k, l] of G) {
      if (G.length > 1) { const h = document.createElement('h2'); h.className = 'skup'; h.innerHTML = `${k === 'nove' ? 'Nové z dárků' : DRUHY[k]} <i>${l.length}</i>`; mr.append(h); }
      for (const id of l) {
        const v = VECI[id], b = document.createElement('button'); b.className = 'vec' + (v.darek ? ' lux' : ''); b.dataset.id = id; b.innerHTML = `<img alt=""><b>${v.nazev}</b><em>${[...v.styl].map(k => STYLY[k]).join(', ')}</em>`; mr.append(b); stavKarty(b); videt.observe(b);
        b.onclick = () => {
          delete S.nove[id]; if (sady[v.slot] === id) { delete sady[v.slot]; zvuk('svlec'); } else { sady[v.slot] = id; if (v.slot === 'saty') { delete sady.vrch; delete sady.spodek; } if (v.slot === 'vrch' || v.slot === 'spodek') delete sady.saty; zvuk('oblec'); p.poskoc(); p.poza = ['bok', 'stoj', 'mava', 'stydi'][Math.floor(Math.random() * 4)]; clearTimeout(obr.t); obr.t = po(1700, () => { p.poza = 'stoj'; }); }
          nasad(); obnovK();
        };
      }
    }
  };
  const kresliF = () => { // panel s filtry
    const e = $('.filtry'), zdroj = vZalozce(); e.innerHTML = ''; const cast = (nad, kusy) => { if (!kusy.length) return; const h = document.createElement('h2'); h.textContent = nad; const d = document.createElement('div'); d.className = 'rada'; d.append(...kusy); e.append(h, d); }, zm = f => () => { f(); seznam(); kresliF(); };
    const pB = filtruj(zdroj, F, S, 'barvy'), pV = filtruj(zdroj, F, S, 'vzor'), pS = filtruj(zdroj, F, S, 'styl');
    cast('Barva', BARVY_F.filter(([b]) => F.barvy.includes(b) || pB.some(i => VECI[i].rodina === b)).map(([b, nz, h]) => { const k = document.createElement('button'); k.className = 'barva'; k.style.background = h; k.title = nz; k.setAttribute('aria-label', nz); k.setAttribute('aria-pressed', F.barvy.includes(b)); k.onclick = () => { zvuk('klik'); zm(() => { F.barvy = F.barvy.includes(b) ? F.barvy.filter(x => x !== b) : [...F.barvy, b]; if (F.bez === b) F.bez = null; })(); }; return k; }));
    cast('Vzor', [['hladke', 'Bez vzoru'], ...Object.entries(VZORY_CO).map(([k, n]) => [k, velke(n)])].filter(([k]) => F.vzor === k || (k === 'hladke' ? pV.some(i => !VECI[i].vzor) && pV.some(i => VECI[i].vzor) : pV.some(i => VECI[i].vzor === k))).map(([k, n]) => chip(n, F.vzor === k, zm(() => { F.vzor = F.vzor === k ? null : k; }))));
    cast('Styl', Object.keys(STYLY).filter(k => F.styl === k || pS.some(i => VECI[i].styl.includes(k))).map(k => chip(velke(STYLY[k]), F.styl === k, zm(() => { F.styl = F.styl === k ? null : k; })))); if (zdroj.some(i => VECI[i].darek)) cast('Ostatní', [chip('Jen z dárků', F.jen === 'darek', zm(() => { F.jen = F.jen ? null : 'darek'; }))]);
    const d = document.createElement('div'); d.className = 'fpata'; const z = document.createElement('button'); z.className = 'volba'; z.textContent = 'Zrušit vše'; z.onclick = () => { zvuk('klik'); const q = F.q; zrusF(); F.q = q; $('#q').value = q; seznam(); kresliF(); }; const o = document.createElement('button'); o.className = 'volba ano'; o.textContent = `Ukázat ${sklon(filtruj(zdroj, F, S).length, 'kousek', 'kousky', 'kousků')}`; o.onclick = () => { zvuk('klik'); otevriF(false); }; d.append(z, o); e.append(d);
  };
  const otevriF = o => { $('.filtry').hidden = !o; $('#ff').setAttribute('aria-expanded', o); $('.panel').classList.toggle('sfiltry', o); if (o) kresliF(); };
  /** Ťuknutí na přání zákaznice nastaví šatník tak, aby ukázal vhodné kousky. */
  const najdiPrani = q => {
    zrusF(); otevriF(false); const zSlotu = s => KATEGORIE.find(k => k[2].includes(s))[0], hl = ['saty', 'vrch', 'spodek', 'bunda'].includes(kat) ? kat : 'saty'; let k = kat;
    if (q.d === 'barva') { F.barvy = [q.h]; k = hl; } if (q.d === 'nechci') F.bez = q.h; if (q.d === 'styl') F.styl = q.h; if (q.d === 'vzor') { F.vzor = q.h; k = hl; } if (q.d === 'doplnky') k = ['hlava', 'sperky', 'taska'].find(x => !KATEGORIE.find(y => y[0] === x)[2].some(s => sady[s])) || 'hlava';
    let d = null; if (q.d === 'druh') { d = q.h; k = zSlotu(VECI[KOLEKCE[kolekce].find(i => VECI[i].druh === d)].slot); } if (q.d === 'kus') k = ['sukne', 'kalhoty'].includes(q.h) ? 'spodek' : zSlotu(q.h);
    kat = k; if ((q.d === 'barva' || q.d === 'vzor' || q.d === 'styl') && !filtruj(vZalozce(), F, S).length) k = kateg().map(x => x[0]).find(x => { kat = x; return filtruj(vZalozce(), F, S).length; }) || k; zalozka(k); if (d || q.h === 'sukne') { F.druh = d || 'suknek'; seznam(); } if (q.d === 'kus' && !['saty', 'sukne', 'kalhoty', 'bunda', 'taska'].includes(q.h)) { const D = [...new Set(vse().filter(i => VECI[i].slot === q.h).map(i => VECI[i].druh))]; if (D.length === 1) { F.druh = D[0]; seznam(); } }
  };
  const vzhled = () => {
    const d = document.createElement('div'); d.className = 'vzhled'; const zm = (k, h) => { S.ja[k] = h; zvuk('oblec'); nasad(); ukaz(); };
    const rada = (nad, kusy) => { const h = document.createElement('h2'); h.textContent = nad; const r = document.createElement('div'); r.className = 'rada'; r.append(...kusy); d.append(h, r); };
    const bar = (k, l) => l.map((c, i) => { const b = document.createElement('button'); b.className = 'barva'; b.style.background = c; b.setAttribute('aria-label', 'Odstín ' + (i + 1)); b.setAttribute('aria-pressed', S.ja[k] === c); b.onclick = () => zm(k, c); return b; });
    const vol = (k, l) => l.map(([h, n]) => { const b = document.createElement('button'); b.className = 'volba'; b.textContent = n; b.setAttribute('aria-pressed', S.ja[k] === h); b.onclick = () => zm(k, h); return b; });
    rada('Obličej', vol('oblicej', [['usmev', 'Úsměv'], ['knoflik', 'Knoflík']])); rada('Pleť', bar('plet', PLETE)); rada('Účes', vol('vlasy', VLASY)); rada('Barva vlasů', bar('barvaVlasu', BARVY_VLASU)); mr.append(d);
  };
  if (ja) { const s = $('#kol'); for (const q of TEMATA.filter(q => q.uroven <= S.uroven)) s.add(new Option(`${q.nazev} (${moje(q.id, S.darky).length})`, q.id, false, q.id === kolekce)); s.onchange = () => { kolekce = S.jaKolekce = s.value; if (kat === 'vzhled') kat = null; F.druh = null; uloz(); ukaz(); }; }
  $('#zpet').onclick = () => { zvuk('klik'); studio(); }; let cekQ; $('#q').oninput = e => { clearTimeout(cekQ); cekQ = po(140, () => { const bylo = F.q; F.q = e.target.value.trim(); F.druh = null; if (!bylo !== !F.q) ukaz(); else seznam(); if (!$('.filtry').hidden) kresliF(); }); }; $('#q').onkeydown = e => { if (e.key === 'Enter') e.target.blur(); }; $('#ff').onclick = () => { zvuk('klik'); otevriF($('.filtry').hidden); };
  for (const b of ui.querySelectorAll('.prani button')) b.onclick = () => { zvuk('klik'); najdiPrani(zak.prani[+b.dataset.i]); };
  $('#svlec').onclick = () => { sady = {}; zvuk('svlec'); nasad(); obnovK(); }; $('#kostka').onclick = () => { sady = nahodny(kolekce, moje(kolekce, S.darky), true); zvuk('oblec'); p.poskoc(); nasad(); obnovK(); };
  dal.onclick = async () => { if (ja) { zvuk('klik'); uloz(); return studio(); } if (!oblecena(sady)) return; zvuk('klik'); dal.disabled = true; const h = cekej(`Cesta: ${t.kde}`); const souper = soupelky(zak, S.kolo, S.uroven, sady); try { await Promise.all([Svet.nactiMisto(zak.tema), ...[sady, ...souper.map(q => q.sady)].flatMap(q => sady2veci(q).map(v => chtej(v.model)))]); } catch { h(); dal.disabled = false; return hlaska('Místo se nepodařilo načíst. Zkontroluj připojení a zkus to znovu.'); } setTimeout(() => prehlidka(zak, sady, souper), 30); };
  obr.tah = dx => { p.g.rotation.y += dx * .011; obr.setr = dx * .011; }; obr.kolo = d => { priblizeni = Math.max(1, Math.min(2.6, priblizeni * (1 - d * .0012))); kameraSatna(); };
  obr.tik = () => { if (obr.setr && !drzi) { p.g.rotation.y += obr.setr; obr.setr *= .92; } }; ukaz(); pata(); vyska = 0; kameraSatna(true); requestAnimationFrame(() => kameraSatna(true));
}

// ---------------------------------------------------------------- přehlídka
function prehlidka(zak, sady, souper) {
  const t = tema(zak.tema), hist = S.historie[zak.tema] || [], ja = { osoba: osoba(zak.kdo), sady, body: ohodnot(sady, zak, hist), ja: true }, poradi = [souper[1], souper[0], ja];
  prepni('prehlidka', { vel: () => kameraMolo() }); const sc = Svet.misto(t.id), U = sc.userData; U.podium.visible = false; U.lide.n = publikum(); U.lide.rozestup = 0; U.lide.nadseni = .35;
  ui.innerHTML = `<div class="blesk"></div><div class="hore"><div class="karta misto"><h1>${t.kde}</h1><span>${t.nazev}</span></div><button class="btn sv" id="preskoc" style="margin-left:auto">Přeskočit${ik('sipka')}</button></div><div class="ohlas karta" aria-live="polite"></div>`;
  let z = 0, akt = null, i = -1, faze = 0, cas = 0; const bl = $('.blesk'), ohlas = $('.ohlas'), P0 = -2.3;
  const kameraMolo = h => { const P = portretni(); Svet.kam([.55 - (i === 2 ? .35 : 0), 1.25, 8.4 - (faze ? .9 : 0)], [0, .92 + (P ? .1 : -.02), z * .5], (P ? 27 : 20.5) - (i === 2 && faze ? 3 : 0), 0, P ? 0 : 20, h); };
  const dalsi = () => {
    if (akt) { akt.zrus(); postavy = []; } i++; if (i >= 3) return vysledky(zak, t, ja, souper); const q = poradi[i]; akt = pridej(new Postava(q.osoba, q.sady), 0, .025, P0); akt.chuze = 1; faze = 0; cas = 0; U.lide.nadseni = q.ja ? .8 : .35; kameraMolo();
    ohlas.innerHTML = `${q.osoba.jmeno}${q.ja ? '<small>Tvůj outfit!</small>' : '<small>Soupeřka</small>'}`;
  };
  obr.tik = dt => {
    if (!akt) return; cas += dt; U.reflektor.target.position.set(akt.g.position.x, .7, akt.g.position.z);
    if (faze === 0) { akt.g.position.z = Math.min(2.7, P0 + cas * 1.85); z = akt.g.position.z; kameraMolo(); if (z >= 2.7) { faze = 1; cas = 0; akt.chuze = 0; akt.poza = poradi[i].ja ? 'mava' : ['bok', 'stydi'][i]; akt.radost = 1; if (poradi[i].ja) { U.lide.nadseni = .5 + ja.body.celkem * .12; if (ja.body.celkem > 3.4) zvuk('potlesk'); } kameraMolo(); } }
    else if (faze === 1 && cas > .75) { faze = 2; cas = 0; bl.classList.remove('ted'); void bl.offsetWidth; bl.classList.add('ted'); zvuk('foto'); if (poradi[i].ja) akt.poza = 'bok'; }
    else if (faze === 2 && cas > (poradi[i].ja ? 1.7 : .85)) { bl.classList.remove('ted'); void bl.offsetWidth; bl.classList.add('ted'); zvuk('foto'); faze = 3; dalsi(); }
    akt && (akt.g.rotation.y = faze === 0 ? 0 : Math.sin(cas * 2.4) * .22);
  };
  $('#preskoc').onclick = () => { zvuk('klik'); akt?.zrus(); postavy = []; akt = null; vysledky(zak, t, ja, souper); }; dalsi(); kameraMolo(true);
}
function rada(b, zak) {
  if (b.celkem >= 4.7) return 'Porota je nadšená, na tomhle není co zlepšovat!'; const ne = zak.prani.find((_, i) => !b.spl[i]); if (ne) return `Nesplněné přání: ${textPrani(ne).toLowerCase()}.`;
  const k = Object.entries({ barvy: b.barvy, doplnky: b.doplnky, original: b.original }).sort((a, c) => a[1] - c[1])[0][0]; return { barvy: 'Nejlíp působí jedna až dvě výrazné barvy, zbytek nech klidný.', doplnky: 'Čtyři až pět doplňků je ideál. Zkus šperk, něco na hlavu a do ruky.', original: 'Tyhle kousky už porota viděla. Zkus příště jiné, dárkové navíc přidávají body.' }[k];
}
function vysledky(zak, t, ja, souper) {
  const vse = [ja, ...souper].sort((a, b) => b.body.celkem - a.body.celkem || (a.ja ? -1 : 1)), misto = vse.indexOf(ja), b = ja.body, N = STUDIO[S.uroven].nasobek, spl = b.spl.filter(Boolean).length;
  const odM = Math.round(([130, 85, 55][misto] + b.celkem * 18 + spl * 15) * N * (zak.hvezdna ? 1.5 : 1) / 5) * 5, odF = Math.round(b.celkem ** 2 * [3, 2, 1.4][misto] * N), pred = STUDIO[S.uroven + 1] && S.mince < STUDIO[S.uroven + 1].cena;
  S.kolo++; if (!misto) S.vyhry++; S.historie[t.id] = [...new Set([...sady2veci(ja.sady).map(v => v.id), ...(S.historie[t.id] || [])])].slice(0, 16); S.posledni = [t.id, ...S.posledni].slice(0, 5); S.nabidka = null; S.rozdelano = null; for (const i of Object.values(ja.sady)) delete S.nove[i];
  cil('prehlidka'); if (!misto) cil('vyhra'); if (spl === 3) cil('prani'); cil('hodnoceni', b.celkem); cil('fanousci', odF); const vz = sady2veci(ja.sady).filter(v => v.vzor).length; if (vz) cil('vzor', vz); if (b.lux) cil('darek'); cil('doplnky', ['taska', 'hlava', 'krk', 'oci', 'usi', 'ruce', 'nohy'].filter(k => ja.sady[k]).length); if (S.cile.some(c => c.d === 'ruzne') && !S.cilTema.includes(t.id)) { S.cilTema.push(t.id); cil('ruzne'); } if (!S.cile.some(c => c.d === 'ruzne')) S.cilTema = [];
  const D = darky(t.id, S.darky); S.mince += odM; S.fanousci += odF; uloz();
  prepni('vysledky', { vel: () => kam(), zpet: () => { if (!$('.clona')) studio(); } }); const sc = Svet.misto(t.id), U = sc.userData; U.podium.visible = true; U.lide.n = publikum(); U.lide.rozestup = .75; U.lide.nadseni = misto ? .6 : 1; U.reflektor.target.position.set(0, .9, .1);
  ui.innerHTML = `<div class="hore">${penize()}</div><section class="vysl karta"><div><span class="tip" style="display:block">${t.nazev}</span><h1>${misto + 1}. místo${misto ? '' : '!'}</h1></div><ul class="prani">${zak.prani.map((p, i) => `<li class="${b.spl[i] ? 'ano' : 'ne'}">${ik(b.spl[i] ? 'ok' : 'x')}<span>${textPrani(p)}</span></li>`).join('')}</ul>${[['Přání', b.prani], ['Barvy', b.barvy], ['Doplňky', b.doplnky], ['Originalita', b.original]].map(([n, h]) => `<div class="bod"><div class="r"><span>${n}</span><span>${desetina(h)}</span></div><div class="prouzek"><i data-s="${h * 20}" style="width:0"></i></div></div>`).join('')}<p class="tip">${rada(b, zak)}</p></section>
    <section class="odm karta"><h2>Odměna</h2><div class="od"><div class="o">${ik('mince')}+${cislo(odM)}</div><div class="o">${ik('srdce', 'pl')}+${cislo(odF)}</div></div>${zak.hvezdna ? '<p class="tip">Včetně bonusu +50 %</p>' : ''}<div class="akce"><button class="btn" id="dalsi">${D.length ? `Vybrat dárek${ik('darek')}` : `Zpět do studia${ik('sipka')}`}</button></div></section><div id="jm"></div>`;
  $('#cM span').textContent = cislo(S.mince - odM); $('#cF span').textContent = cislo(S.fanousci - odF); $('#cM').hodnota = S.mince - odM; $('#cF').hodnota = S.fanousci - odF; po(900, obnovPenize);
  vse.forEach((q, i) => { const [x, y, z] = U.mista[i], p = pridej(new Postava(q.osoba, q.sady), x, y + .012, z, x * -.12); p.poza = i === 0 ? 'hura' : ['', 'tleska', 'bok'][i]; p.radost = i === 0 || q.ja ? 1 : 0; if (!i) po(300, () => p.poskoc()); q.p = p; const e = document.createElement('div'); e.className = 'jmenovka' + (q.ja ? ' ja' : ''); e.innerHTML = `${i + 1}. ${q.osoba.jmeno}<span>${ik('hvezda', 'pl')}${desetina(q.body.celkem)}</span>`; e.bod = [x, 0, z + .55]; $('#jm').append(e); });
  po(2600, () => { vse[0].p.poza = 'mava'; });
  const kam = h => { const P = portretni(), W = innerWidth, H = innerHeight, vl = P ? W : Math.max(W * .4, W - 2 * $('.vysl').offsetWidth - 90), nad = P ? $('.odm').getBoundingClientRect().bottom + 8 : 70, pod = P ? $('.vysl').getBoundingClientRect().top - 46 : H - 78;
    Svet.kam([0, 1.5, 9], [0, .98, 0], Math.max(naSirku(P ? 3.25 : 3.35, vl, 9), 2 * Math.atan(2.12 * H / Math.max(90, pod - nad) / 18) * 180 / Math.PI), 0, H / 2 - (nad + pod) / 2, h); }; kam(true);
  obr.tik = () => { for (const e of $('#jm').children) { const [x, y] = Svet.naObrazovku(e.bod); e.style.transform = `translate(${x}px,${y + 6}px) translateX(-50%)`; } };
  po(250, () => { for (const i of ui.querySelectorAll('[data-s]')) i.style.width = i.dataset.s + '%'; }); zvuk('potlesk'); zvuk(misto ? 'konec' : 'vyhra'); if (!misto) { konfety(200); po(900, () => konfety(120)); }
  const konec = () => { studio(); const d = STUDIO[S.uroven + 1]; if (pred && d && S.mince >= d.cena) hlaska(`Máš dost na nové studio: ${d.nazev}!`); };
  $('#dalsi').onclick = () => { zvuk('klik'); if (D.length) vyberDarek(t, D, konec); else konec(); };
}
function vyberDarek(t, D, konec) {
  const zb = KOLEKCE[t.id].filter(i => VECI[i].darek && !S.darky[i]).length;
  const c = okno(`<div><h1>Vyber si dárek</h1><p class="tip">Kousky navíc do kolekce ${t.nazev}. Zbývá jich objevit ${zb}.</p></div><div class="balicky"></div>`, 'siroke', false), l = $('.balicky', c);
  D.forEach((ids, i) => { const b = document.createElement('button'); b.className = 'balicek'; b.style.animationDelay = i * .09 + 's'; b.innerHTML = ids.map(id => `<div><img alt="" data-id="${id}"><b>${VECI[id].nazev}</b></div>`).join(''); l.append(b); b.onclick = () => { if (c.vybrano) return; c.vybrano = true; for (const id of ids) { S.darky[id] = 1; S.nove[id] = 1; } uloz(); zvuk('postav'); konfety(70); b.classList.add('vybran'); setTimeout(konec, 750); }; });
  for (const im of l.querySelectorAll('img')) { const v = VECI[im.dataset.id]; Svet.nahled(im, v.id, v.model, v.barvy); }
}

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
  prepni('domov', { vel: () => kameraDomov(), konec: () => { uhel = 0; }, zpet: () => studio() });
  const jiny = POKOJE.find(p => p.id !== S.pokoj), otevreno = S.pokoj === 'loznice' || POKOJE[0].sloty.every(s => S.pokoje.obyvak[s.id] !== undefined);
  ui.innerHTML = `<div class="hore"><button class="kul" id="zpet" aria-label="Zpět do studia">${ik('zpet')}</button><div class="karta stitek"><h1>${P.nazev}</h1><div class="prouzek"><i style="width:${hot / P.sloty.length * 100}%"></i></div><span>${vse ? 'Hotovo!' : `${hot} z ${P.sloty.length}<em> kousků hotovo</em>`}</span></div>
    <button class="kul" id="jinam" aria-label="${otevreno ? 'Přejít: ' + jiny.nazev : jiny.nazev + ' je zatím zamčená'}" title="${jiny.nazev}">${ik('dvere')}</button>${penize()}</div>
    <div id="body"></div><div class="dole"><button class="btn" id="stud">${ik('studio')}Do studia</button></div>`;
  Svet.postavPokoj(P.id, st);
  const ja = pridej(new Postava(S.ja, S.jaSady), P.ja[0], 0, P.ja[1], .35); ja.poza = 'mava'; obr.ja = ja;
  const zivot = () => { ja.poza = ['stoj', 'bok', 'stoj', 'mava', 'stydi'][Math.floor(Math.random() * 5)]; po(3500 + Math.random() * 3500, zivot); }; po(2600, zivot);
  const body = $('#body');
  for (const q of P.sloty) {
    const ma = st[q.id] !== undefined, b = document.createElement('button'); b.className = 'plus' + (ma ? ' hot' : ''); b.innerHTML = ik(ma ? 'stetec' : 'plus') + `<span>${q.nazev}</span>`; b.setAttribute('aria-label', (ma ? 'Změnit: ' : 'Zařídit: ') + q.nazev); b.onclick = () => { zvuk('klik'); vyberVarianty(P, q); }; b.bod = q.bod; body.append(b);
  }
  obr.tik = () => { for (const b of body.children) { const [x, y, z] = Svet.naObrazovku(b.bod), m = 26; b.style.transform = `translate(${portretni() ? x : Math.min(innerWidth - m, Math.max(m, x))}px,${Math.min(innerHeight - 110, Math.max(100, y))}px)`; b.style.display = z && (!portretni() || (x > 14 && x < innerWidth - 14)) ? '' : 'none'; } };
  obr.tah = dx => { posun = Math.max(-1.45, Math.min(1.45, posun - dx * .0075)); uhel = Math.max(-.30, Math.min(.42, uhel - dx * .0022)); kameraDomov(); };
  obr.tuk = (x, y) => { const j = Svet.naObrazovku([P.ja[0], .85, P.ja[1]]); if (Math.hypot(j[0] - x, (j[1] - y) * .45) < 60) { ja.poskoc(); ja.poza = 'hura'; zvuk('klik'); return; } const s = Svet.trefa(x, y, Object.values(Svet.aktivni.userData.slotG)); if (s) { zvuk('klik'); vyberVarianty(P, P.sloty.find(q => q.id === s)); } };
  $('#zpet').onclick = () => { zvuk('klik'); studio(); };
  $('#stud').onclick = () => { zvuk('klik'); studio(); };
  $('#jinam').onclick = () => { if (!otevreno) { zvuk('ne'); hlaska('Ložnice se odemkne, až bude hotový celý obývák.'); return; } zvuk('klik'); S.pokoj = jiny.id; uloz(); domov(); kameraDomov(true); };
  kameraDomov(true); if (portretni() && S.kolo <= 2 && !hot && P.id === 'obyvak') hlaska('Táhni prstem do stran a prohlédni si celý pokoj.');
}
function vyberVarianty(P, q) {
  const st = S.pokoje[P.id], ma = st[q.id] !== undefined; let v = ma ? st[q.id] : 0; $('.vyber')?.remove(); $('#body').style.display = 'none'; $('.dole').style.display = 'none';
  const e = document.createElement('section'); e.className = 'vyber karta'; ui.append(e);
  const ukaz = () => { Svet.postavPokoj(P.id, st, { slot: q.id, varianta: v }); };
  const zavri = () => { e.remove(); $('#body').style.display = ''; $('.dole').style.display = ''; Svet.postavPokoj(P.id, st); obr.zpet = null; kameraDomov(); };
  const cena = q.cena * CENA, chybi = cena - S.mince;
  const slovo = ma ? 'Použít' : chybi > 0 ? `Chybí ${cislo(chybi)} mincí` : `Koupit za ${cislo(cena)}`;
  e.innerHTML = `<div class="popis"><h2>${q.nazev}</h2><button class="btn" id="koupit" ${!ma && chybi > 0 ? 'disabled' : ''}>${slovo}${!ma && chybi <= 0 ? ik('mince') : ''}</button><button class="btn sv" id="zrus">Zpět</button></div><div class="karty"></div>`;
  const k = $('.karty', e);
  q.varianty.forEach((w, i) => {
    const b = document.createElement('button'); b.className = 'vec'; b.setAttribute('aria-pressed', i === v);
    if (w.model) { b.innerHTML = `<img alt=""><b>${w.nazev}</b>`; const [d] = [q.id === 'koberec' ? 'podlaha' : ['obrazy', 'zavesy', 'svetlo'].includes(q.id) ? 'stena' : 'dum']; k.append(b); Svet.nahled($('img', b), P.id + q.id + i, w.model, w.barvy, d); }
    else { b.innerHTML = `<div class="vzorek">${(w.steny || [w.podlaha]).map(c => `<i style="background:${c}"></i>`).join('')}</div><b>${w.nazev}</b>`; k.append(b); }
    b.onclick = () => { v = i; zvuk('klik'); for (const x of k.children) x.setAttribute('aria-pressed', x === b); ukaz(); };
  });
  $('#zrus', e).onclick = () => { zvuk('klik'); zavri(); }; obr.zpet = zavri;
  $('#koupit', e).onclick = () => {
    if (!ma) { if (S.mince < cena) return; S.mince -= cena; cil('domov'); } st[q.id] = v; uloz(); zvuk(ma ? 'klik' : 'postav'); const u = uhel; if (!ma) konfety(50); zavri();
    if (!ma) { const vse = P.sloty.every(s => st[s.id] !== undefined); domov(); uhel = u; kameraDomov(true); obr.ja.poza = 'hura'; obr.ja.poskoc(); if (vse) { konfety(220); zvuk('vyhra'); hlaska(P.id === 'obyvak' ? 'Obývák je hotový! Odemkla se ložnice.' : 'Ložnice je hotová! Celý byt je zařízený.'); } }
  };
  posun = q.bod[0]; ukaz(); kameraDomov();
}
// ---------------------------------------------------------------- nastavení
function nastaveni() {
  const c = okno(`<div style="display:flex;justify-content:space-between;align-items:center"><h1>Nastavení</h1><button class="kul" id="zx" aria-label="Zavřít">${ik('x')}</button></div>
    <div class="nast"><div class="r"><span>Zvuky</span><button class="volba" id="nz" aria-pressed="${S.zvuk}">${S.zvuk ? 'Zapnuté' : 'Vypnuté'}</button></div><div class="r"><span>Kvalita obrazu</span><button class="volba" id="nk">${{ auto: 'Vysoká', nizka: 'Úsporná' }[S.kvalita]}</button></div>
    <p>Každá příležitost má vlastní šatník. Plň přání zákaznice, dolaď barvy a doplňky. Za mince si vylepšuješ studio a zařizuješ domov, po každé přehlídce si vybereš dárek do kolekce.</p><p style="color:var(--mut)">Přehlídek: ${S.kolo}, z toho vyhraných: ${S.vyhry}. Hra se ukládá sama v tomto prohlížeči.</p><div class="r"><span>Začít úplně znovu</span><button class="volba" id="nr">Smazat postup</button></div></div>`, 'male');
  $('#zx', c).onclick = () => { zvuk('klik'); c.zavri(); };
  $('#nz', c).onclick = e => { S.zvuk = !S.zvuk; nastavZvuk(S.zvuk); uloz(); e.currentTarget.textContent = S.zvuk ? 'Zapnuté' : 'Vypnuté'; e.currentTarget.setAttribute('aria-pressed', S.zvuk); zvuk('klik'); };
  $('#nk', c).onclick = e => { S.kvalita = S.kvalita === 'nizka' ? 'auto' : 'nizka'; Svet.nastavKvalitu(S.kvalita); mereno = true; uloz(); e.currentTarget.textContent = S.kvalita === 'nizka' ? 'Úsporná' : 'Vysoká'; };
  let jiste = false; $('#nr', c).onclick = e => { if (!jiste) { jiste = true; e.currentTarget.textContent = 'Opravdu smazat?'; e.currentTarget.setAttribute('aria-pressed', true); return; } const { zvuk: z, kvalita: k } = S; S = { ...novy(), zvuk: z, kvalita: k }; doplnCile(); uloz(); studio(); hlaska('Začínáš od začátku.'); };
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
addEventListener('keydown', e => { if (e.key === 'Escape') { const c = $('.clona'); if (c) { if (!c.pevne) c.zavri(); } else obr.zpet?.(); } if (obr.jm === 'satna' && (e.key === 'ArrowLeft' || e.key === 'ArrowRight') && !e.target.closest?.('.zalozky')) obr.tah?.(e.key === 'ArrowLeft' ? -18 : 18); });
addEventListener('resize', () => { obr.vel?.(); });

// ---------------------------------------------------------------- smyčka a start
let minule = 0, snimku = 0, soucet = 0, mereno = false;
function smycka(n) {
  requestAnimationFrame(smycka); const skut = (n - minule) / 1000, dt = Math.min(.05, skut || .016); minule = n;
  if (!mereno && obr.jm && document.visibilityState === 'visible' && skut < 1) { snimku++; if (snimku > 90) soucet += skut; if (snimku === 210) { mereno = true; if (soucet / 120 > .034 && S.kvalita === 'auto') Svet.nastavKvalitu('nizka'); } }
  for (const p of postavy) p.tik(dt); obr.tik?.(dt); Svet.kresli(dt); Svet.tikNahledu(); kresliKonfety(dt);
}
async function spust() {
  const pr = $('#pruh'), st = $('#start'), C = { zaklad: [5, 60], dum: [65, 27] };
  try {
    for (const k in C) await nacti(`../data/${k}.js`, h => { pr.style.width = C[k][0] + h * C[k][1] + '%'; });
    Svet.start(pl); if (S.kvalita === 'nizka') Svet.nastavKvalitu('nizka'); await Svet.nactiStudio(S.uroven); studio(); ui.style.visibility = 'hidden'; requestAnimationFrame(smycka);
    st.innerHTML = `<button class="btn" id="hrat">${S.kolo ? 'Pokračovat' : 'Hrát'}${ik('sipka')}</button>`; const h = $('#hrat'); h.focus({ preventScroll: true });
    h.onclick = () => { zvuk('klik'); $('#uvod').classList.add('pryc'); $('#uvod').inert = true; ui.style.visibility = ''; kameraStudio(); if (prevedeno) { hlaska('Vítej zpátky! Domov i postava ti zůstaly a hvězdy jsme vyměnili za mince.'); prevedeno = false; uloz(); } else if (!S.kolo && !S.rozdelano) vyberZakazky(); };
    Svet.nactiStudio(Math.min(4, S.uroven + 1)).catch(() => {});
  } catch (e) {
    console.error(e); st.innerHTML = `<p><b>Hru se nepodařilo spustit.</b> Zkus stránku načíst znovu. Prohlížeč musí mít zapnutou 3D grafiku (WebGL).</p>`;
  }
}
window.__hra = { get S() { return S; }, set S(x) { S = x; }, domov, studio, satna, prehlidka, uloz, get obr() { return obr; } };
spust();

// Katalog: barvy, oblečení, příležitosti, zákaznice a studio
import { SATNIKY } from './satnik.js';
import { STRIHY } from './strihy.js';
import { dopln } from './kolekce.js';
export { DRUHY } from './strihy.js';
export { POKOJE } from './pokoje.js';

// kód: [odstín, přídavné jméno bez koncovky, rodina]
export const BARVY = {
  bil: ['#fffaf5', 'bíl', 'svetla'], kre: ['#f6ead2', 'krémov', 'svetla'], pud: ['#f7c4cb', 'pudrov', 'ruzova'], ruz: ['#f59bb0', 'růžov', 'ruzova'], mal: ['#d4557a', 'malinov', 'ruzova'], fuc: ['#e23c8c', 'fuchsiov', 'ruzova'],
  cerv: ['#d63c50', 'červen', 'cervena'], vin: ['#8a2a44', 'vínov', 'cervena'], kor: ['#ff8a74', 'korálov', 'oranzova'], mer: ['#ffc09a', 'meruňkov', 'oranzova'], ora: ['#ec8838', 'oranžov', 'oranzova'],
  zlu: ['#ffd564', 'žlut', 'zluta'], hor: ['#d9a03a', 'hořčicov', 'zluta'], zla: ['#e3bb63', 'zlat', 'leskla'], stri: ['#cfd5e0', 'stříbrn', 'leskla'],
  zel: ['#3f8f5a', 'zelen', 'zelena'], sma: ['#17806a', 'smaragdov', 'zelena'], oli: ['#85864f', 'olivov', 'zelena'], sal: ['#9db89a', 'šalvějov', 'zelena'], mat: ['#9ddccd', 'mátov', 'zelena'],
  tyr: ['#35aeb8', 'tyrkysov', 'modra'], neb: ['#9cc8ea', 'nebesky modr', 'modra'], mod: ['#4f7fc0', 'modr', 'modra'], kra: ['#2b58ad', 'královsky modr', 'modra'], nam: ['#34466e', 'tmavě modr', 'modra'], dzi: ['#7ba4d4', 'světl', 'modra'], dzt: ['#44618e', 'tmav', 'modra'],
  lev: ['#bfa9ea', 'levandulov', 'fialova'], fia: ['#7a5cb0', 'fialov', 'fialova'], sva: ['#6a3a6e', 'švestkov', 'fialova'],
  bez: ['#dcc3a0', 'béžov', 'hneda'], kar: ['#c48a52', 'karamelov', 'hneda'], hne: ['#8a5a3c', 'hněd', 'hneda'], cok: ['#5a3a2c', 'čokoládov', 'hneda'], cer: ['#2e2a35', 'čern', 'cerna'], sed: ['#a9a6b3', 'šed', 'seda'],
};
export const RODINY = { svetla: 'bílého nebo krémového', ruzova: 'růžového', cervena: 'červeného', oranzova: 'oranžového nebo korálového', zluta: 'žlutého', zelena: 'zeleného', modra: 'modrého', fialova: 'fialového', hneda: 'hnědého nebo béžového', cerna: 'černého', leskla: 'zlatého nebo stříbrného', seda: 'šedého' };
const VZORY = { pruhy: 'proužkovan', svisle: 'proužkovan', puntiky: 'puntíkat', karo: 'kostkovan', gingham: 'károvan', kytky: 'květovan', srdce: 'srdíčkov', hvezdy: 'hvězdičkov', leo: 'leopard', ombre: 'duhov', vlocky: 'vločkov' };
export const VZORY_CO = { proužkovan: 'proužky', puntíkat: 'puntíky', kostkovan: 'kostky', károvan: 'káro', květovan: 'kytičky', srdíčkov: 'srdíčka', hvězdičkov: 'hvězdičky', leopard: 'leopardí vzor', vločkov: 'vločky' };
const KONC = { m: 'ý', f: 'á', n: 'é', p: 'é' }, velke = s => s[0].toUpperCase() + s.slice(1);
export const VECI = {}; export const KOLEKCE = {}; // KOLEKCE[příležitost] = [id…]
for (const t in SATNIKY) {
  const jmena = new Set(), mam = {}, uz = new Set(); KOLEKCE[t] = [];
  const pridej = (slot, model, rod, nazev, styl, b, darek, plne) => {
    const [hl, d2, d3] = b.split('+'), [c, vz, c2] = hl.split('/'), B = BARVY[c], vzor = vz && VZORY[vz], ko = vzor === 'leopard' ? 'í' : KONC[rod], s1 = B[1] + KONC[rod], s2 = vzor + ko, kl = x => x + ' ' + nazev;
    let n = !vzor ? s1 : vz === 'ombre' ? s1 + ' přechodov' + KONC[rod] : plne || jmena.has(kl(s2)) ? s1 + ' ' + s2 : s2; if (jmena.has(kl(n))) { if (plne) return; n = s1 + (vzor ? ' ' + s2 : ''); } jmena.add(kl(n));
    const id = [t, model, b.replace(/[/+]/g, '_')].join('.'), barvy = { main: vz ? [B[0], vz, BARVY[c2][0]] : B[0], second: d2 ? BARVY[d2][0] : undefined, accent: d3 ? BARVY[d3][0] : undefined }; for (const k in barvy) if (!barvy[k]) delete barvy[k];
    VECI[id] = { id, tema: t, slot, model, druh: STRIHY[model].druh, styl, nazev: nazev === 'malé černé' ? 'Malé černé' : velke(n + ' ' + nazev), barvy, rodina: B[2], rodina2: vz ? BARVY[c2][2] : null, vzor: vzor && VZORY_CO[vzor] ? vzor : null, darek };
    KOLEKCE[t].push(id); mam[slot] = (mam[slot] || 0) + 1; uz.add(model + '|' + hl);
  };
  for (const r of SATNIKY[t].trim().split('\n')) {
    const [a, styl, bb] = r.split('|').map(x => x.trim()), [slot, model, rod, ...nz] = a.split(' ');
    for (let b of bb.split(' ')) { const darek = b.endsWith('*'); pridej(slot, model, rod, nz.join(' '), styl, darek ? b.slice(0, -1) : b, darek); }
  }
  for (const d of dopln(t, mam, uz)) { const s = STRIHY[d.model]; pridej(d.slot, d.model, s.rod, s.nazev, s.styl, d.barva, d.darek, true); }
}
export const STYLY = { e: 'elegantní', p: 'pohodlné', r: 'roztomilé', s: 'sportovní', t: 'teplé', o: 'odvážné', k: 'klasické', l: 'letní' };
export const KATEGORIE = [
  ['saty', 'Šaty', ['saty']], ['vrch', 'Svršky', ['vrch']], ['spodek', 'Spodky', ['spodek']], ['bunda', 'Přes ramena', ['bunda']],
  ['boty', 'Boty', ['boty', 'nohy']], ['hlava', 'Na hlavu', ['hlava', 'oci']], ['sperky', 'Šperky', ['krk', 'usi', 'ruce']], ['taska', 'Do ruky', ['taska']],
];
// Příležitosti. uroven = od které úrovně studia jsou dostupné, misto = barvy scény, svetlo = nálada osvětlení
export const TEMATA = [
  { id: 'skola', nazev: 'První den na vysoké', kde: 'Před fakultou', uroven: 0, prosby: ['Chci udělat dobrý dojem a vydržet v tom celý den.', 'Nikoho tam neznám, tak ať mě aspoň poznají podle stylu.', 'Ráno přednáška, odpoledne kafe se spolužáky.'] },
  { id: 'maturita', nazev: 'Maturitní ples', kde: 'Plesový sál', uroven: 0, prosby: ['Jednou za život! Chci vypadat jako hvězda večera.', 'Půjdu po schodech dolů a všichni se otočí.', 'Celá třída se chystá měsíce. Já ti věřím.'] },
  { id: 'vecirek', nazev: 'Narozeninový večírek', kde: 'Klub', uroven: 0, prosby: ['Bude se tančit do rána, chci zářit na parketu.', 'Slavím já, takže žádná skromnost!', 'Něco, co se bude třpytit pod diskokoulí.'] },
  { id: 'piknik', nazev: 'Letní piknik', kde: 'Louka za městem', uroven: 0, prosby: ['Sluníčko, deka a limonáda. Něco lehkého!', 'Fotek bude spousta, tak ať je to barevné.', 'Budeme sedět v trávě a jíst jahody.'] },
  { id: 'pyzamo', nazev: 'Pyžamová párty', kde: 'U kamarádky v pokoji', uroven: 0, prosby: ['Film, kakao a deka. Měkké a pohodlné.', 'Bude soutěž o nejhezčí pyžamo!', 'Celý víkend nevylezeme z peřin.'] },
  { id: 'podzim', nazev: 'Podzimní procházka', kde: 'Městský park', uroven: 1, prosby: ['Bude foukat. Chci ladit s listím.', 'Jdeme sbírat kaštany a pak na dýňovou polévku.', 'Teplo, ale ať to má styl.'] },
  { id: 'rande', nazev: 'Rande v kavárně', kde: 'Kavárenská ulička', uroven: 1, prosby: ['Chci být půvabná, ale ne přehnaně nastrojená.', 'Naše první rande! Trochu se klepu.', 'Už jsme spolu rok a chci ho překvapit.'] },
  { id: 'sport', nazev: 'Ráno v posilovně', kde: 'Fitness studio', uroven: 1, prosby: ['Hlavně ať se v tom dá hýbat.', 'Začínám cvičit a potřebuju motivaci.', 'Jóga, pak běh. A pak smoothie.'] },
  { id: 'trhy', nazev: 'Vánoční trhy', kde: 'Zasněžené náměstí', uroven: 2, prosby: ['Mrzne, až praští. A trochu svátečního kouzla.', 'Punč, trdelník a koledy. Chci se tam hodit.', 'Hledám dárky a chci být jako z pohlednice.'] },
  { id: 'pohovor', nazev: 'Pracovní pohovor', kde: 'Kancelář v centru', uroven: 2, prosby: ['Potřebuju vypadat profesionálně, žádné výstřelky.', 'Moje vysněná práce. Musím je přesvědčit!', 'Bude tam i ředitelka, ta si stylu všímá.'] },
  { id: 'plaz', nazev: 'Dovolená u moře', kde: 'Pláž', uroven: 2, prosby: ['Procházka po pláži a večer grilované ryby.', 'Konečně slunce! Chci letní barvy.', 'Koktejl v ruce, vítr ve vlasech.'] },
  { id: 'koncert', nazev: 'Koncert pod širákem', kde: 'Festivalové pódium', uroven: 3, prosby: ['Budu v první řadě. Klidně to přežeň.', 'Hrají moji nejoblíbenější, musím být vidět.', 'Chci vypadat, jako že patřím ke kapele.'] },
  { id: 'svatba', nazev: 'Svatba kamarádky', kde: 'Zahrada s obloukem z růží', uroven: 3, prosby: ['Slavnostně, ale bílá je jen pro nevěstu.', 'Jdu za družičku a budu na všech fotkách.', 'Chytám kytici, tak ať se v tom dá skákat.'] },
  { id: 'pariz', nazev: 'Víkend v Paříži', kde: 'Nábřeží s výhledem na věž', uroven: 4, prosby: ['Chci zapadnout mezi Pařížanky.', 'Croissant, galerie a procházka podél Seiny.', 'Vždycky jsem chtěla být jako z francouzského filmu.'] },
];
export const STUDIO = [
  { nazev: 'Garáž', cena: 0, nasobek: 1, popis: 'Bedny, holá žárovka a velký sen.' },
  { nazev: 'Krámek', cena: 450, nasobek: 1.35, popis: 'Vlastní výloha, šicí stroj a první štendr.' },
  { nazev: 'Butik', cena: 1300, nasobek: 1.8, popis: 'Růžový salon, kam se zákaznice rády vracejí.' },
  { nazev: 'Ateliér', cena: 2800, nasobek: 2.4, popis: 'Velká okna, krejčovské panny a lustr.' },
  { nazev: 'Módní dům', cena: 5500, nasobek: 3.2, popis: 'Sloupy, samet a zlato. Mluví o tobě celé město.' },
];
export const ZAKAZNICE = [
  { jmeno: 'Nela', plet: '#f3c2a2', vlasy: 'bob', barvaVlasu: '#e2ad62', oblicej: 'usmev' },
  { jmeno: 'Bára', plet: '#a06a48', vlasy: 'fringe', barvaVlasu: '#2c2026', oblicej: 'usmev' },
  { jmeno: 'Klára', plet: '#edb592', vlasy: 'long', barvaVlasu: '#7a452b', oblicej: 'usmev' },
  { jmeno: 'Ema', plet: '#f6cbb0', vlasy: 'pony', barvaVlasu: '#c4552f', oblicej: 'knoflik' },
  { jmeno: 'Sofie', plet: '#8a5a3e', vlasy: 'wavy', barvaVlasu: '#3a2620', oblicej: 'usmev' },
  { jmeno: 'Tereza', plet: '#f0bd9b', vlasy: 'short', barvaVlasu: '#4a3040', oblicej: 'knoflik' },
  { jmeno: 'Justýna', plet: '#d99a72', vlasy: 'wavy', barvaVlasu: '#b8793f', oblicej: 'usmev' },
  { jmeno: 'Viky', plet: '#f3c2a2', vlasy: 'fringe', barvaVlasu: '#e58fa8', oblicej: 'usmev' },
  { jmeno: 'Adéla', plet: '#f8d4bd', vlasy: 'wavy', barvaVlasu: '#c4552f', oblicej: 'usmev' },
  { jmeno: 'Lucie', plet: '#e3a881', vlasy: 'bob', barvaVlasu: '#2c2026', oblicej: 'knoflik' },
  { jmeno: 'Míša', plet: '#c4855c', vlasy: 'long', barvaVlasu: '#4a3040', oblicej: 'usmev' },
  { jmeno: 'Zuzka', plet: '#f8d4bd', vlasy: 'pony', barvaVlasu: '#e2ad62', oblicej: 'usmev' },
];
export const JA = { jmeno: 'Ty', plet: '#efb996', vlasy: 'long', barvaVlasu: '#7d4a30', oblicej: 'usmev' };
export const PLETE = ['#f8d4bd', '#f3c2a2', '#e3a881', '#c4855c', '#a06a48', '#6f4630'];
export const VLASY = [['long', 'Dlouhé'], ['wavy', 'Vlnité'], ['fringe', 'S ofinou'], ['bob', 'Mikádo'], ['short', 'Krátké'], ['pony', 'Culík']];
export const BARVY_VLASU = ['#2c2026', '#4a3040', '#7d4a30', '#b8793f', '#e2ad62', '#c4552f', '#e58fa8', '#9a86d8'];


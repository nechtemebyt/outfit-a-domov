// Katalog: oblečení, témata, zákaznice a nábytek
// styl: e elegantní, p pohodlné, r roztomilé, s sportovní, t teplé, o odvážné, k klasické, l letní
const D = (nazev, slot, model, styl, cena, od, main, second, accent) => ({ nazev, slot, model, styl, cena, od, barvy: { main, second, accent } });
export const VECI = {
  // svršky
  tee_bila: D('Bílé tričko', 'vrch', 'tee', 'psk', 0, 0, '#fffaf5'),
  tee_pruhy: D('Proužkaté tričko', 'vrch', 'tee', 'prl', 90, 0, ['#fffaf5', 'pruhy', '#5b8fc7']),
  tee_srdce: D('Tričko se srdíčky', 'vrch', 'tee', 'rlp', 120, 4, ['#ffd9e0', 'srdce', '#e8557a']),
  tee_zluta: D('Žluté tričko', 'vrch', 'tee', 'pls', 80, 0, '#ffd27a'),
  top_mata: D('Mátové tílko', 'vrch', 'tank', 'lsp', 70, 0, '#9ad9cc'),
  top_cerny: D('Černé tílko', 'vrch', 'tank', 'oek', 110, 6, '#33303c'),
  svetr_vanilka: D('Vanilkový svetr', 'vrch', 'sweater', 'tpr', 160, 0, '#ffe3ab'),
  svetr_lila: D('Šeříkový svetr', 'vrch', 'sweater', 'tpr', 170, 3, '#c3b0ee'),
  svetr_pruhy: D('Námořnický svetr', 'vrch', 'sweater', 'tpk', 190, 8, ['#fff6ea', 'pruhy', '#3f5e91', .7]),
  rolak_malina: D('Malinový rolák', 'vrch', 'turtle', 'tek', 180, 5, '#d4557a'),
  rolak_kremovy: D('Krémový rolák', 'vrch', 'turtle', 'tek', 180, 2, '#f6ead8'),
  halenka_ruzova: D('Růžová halenka', 'vrch', 'blouse', 'ekr', 200, 3, '#f9bccb'),
  halenka_smaragd: D('Smaragdová halenka', 'vrch', 'blouse', 'eo', 260, 10, '#2f9478'),
  kosile_bila: D('Bílá košile', 'vrch', 'shirt', 'ek', 150, 0, '#fffdf8', '#d9c7ae'),
  kosile_kvet: D('Květovaná košile', 'vrch', 'shirt', 'rl', 210, 7, ['#dff0ea', 'kytky', '#f07f96', .8], '#ffffff'),
  // bundy a saka
  sako_modre: D('Modré sako', 'bunda', 'blazer', 'ek', 230, 0, '#41608f', '#36517a'),
  sako_ruzove: D('Růžové sako', 'bunda', 'blazer', 'eor', 340, 9, '#f07f96', '#dc6a83'),
  sako_salvej: D('Šalvějové sako', 'bunda', 'blazer', 'ek', 320, 6, '#8fae93', '#7c9b81'),
  svetrik_mata: D('Mátový svetřík', 'bunda', 'cardigan', 'prt', 220, 2, '#a5dccf'),
  svetrik_kakao: D('Kakaový svetřík', 'bunda', 'cardigan', 'ptk', 220, 4, '#a57a5e'),
  bunda_dzin: D('Džínová bunda', 'bunda', 'cropjacket', 'pso', 260, 1, '#6e9bcb', '#5b86b6'),
  bunda_kuze: D('Černá koženka', 'bunda', 'cropjacket', 'o', 380, 8, '#2f2b36', '#3b3644'),
  kabat_karamel: D('Karamelový kabát', 'bunda', 'coat', 'tek', 420, 5, '#cf9a63', '#bb8750'),
  kabat_cerveny: D('Červený kabát', 'bunda', 'coat', 'teo', 460, 12, '#d6455a', '#bd384c'),
  // spodky
  dzinsy: D('Široké džíny', 'spodek', 'wide', 'pko', 150, 0, '#7ba4d4'),
  kalhoty_bile: D('Bílé kalhoty', 'spodek', 'wide', 'elp', 190, 4, '#fbf3e6'),
  kalhoty_salvej: D('Šalvějové kalhoty', 'spodek', 'wide', 'ek', 240, 6, '#8fae93'),
  kalhoty_cerne: D('Černé kalhoty', 'spodek', 'slim', 'eko', 170, 0, '#37343f'),
  leginy: D('Lila legíny', 'spodek', 'slim', 'sp', 110, 2, '#a993dc'),
  kratasy_dzin: D('Džínové kraťasy', 'spodek', 'shorts', 'lsp', 120, 1, '#86aedb'),
  kratasy_korali: D('Korálové kraťasy', 'spodek', 'shorts', 'lsr', 120, 5, '#ff9d86'),
  sukne_karo: D('Kostkovaná sukně', 'spodek', 'pleat', 'kr', 210, 0, ['#d8566a', 'karo', '#3c4a78']),
  sukne_skladana: D('Růžová skládaná sukně', 'spodek', 'pleat', 'rl', 200, 3, '#f9a9bb'),
  sukne_kuze: D('Černá minisukně', 'spodek', 'mini', 'o', 220, 7, '#2f2b36'),
  sukne_dzin: D('Džínová sukně', 'spodek', 'mini', 'plr', 170, 2, '#6e9bcb'),
  sukne_midi: D('Krémová midi sukně', 'spodek', 'midi', 'ekl', 250, 5, '#f8e7cb'),
  sukne_kvet: D('Květovaná midi sukně', 'spodek', 'midi', 'rl', 270, 9, ['#b9a5e8', 'kytky', '#fff6ea', .8]),
  // šaty
  saty_puntik: D('Puntíkaté šaty', 'saty', 'sundress', 'rl', 320, 0, ['#f799ab', 'puntiky', '#fff6ea'], '#e97f95'),
  saty_kvet: D('Květinové šaty', 'saty', 'sundress', 'rl', 380, 6, ['#ffe9b8', 'kytky', '#f07f96', .8], '#f2b45e'),
  saty_namorni: D('Tmavě modré šaty', 'saty', 'sundress', 'ek', 360, 4, '#3f5388', '#fff6ea'),
  saty_svetr: D('Svetrové šaty', 'saty', 'knitdress', 'tpr', 360, 3, '#d9a58c', '#8a5a44'),
  saty_saten: D('Saténové minišaty', 'saty', 'slip', 'eo', 420, 8, '#d23a5e', '#a92848'),
  saty_noc: D('Černé koktejlky', 'saty', 'slip', 'eo', 440, 11, '#2b2833', '#e3bb63'),
  roba_smaragd: D('Smaragdová róba', 'saty', 'gown', 'e', 620, 7, '#238a70', '#e3bb63'),
  roba_levandule: D('Levandulová róba', 'saty', 'gown', 'er', 640, 12, '#b49ae6', '#f4ead6'),
  overal_mata: D('Mátový overal', 'saty', 'jumpsuit', 'pel', 400, 5, '#8fd0c4', '#ffd27a'),
  overal_dzin: D('Džínový overal', 'saty', 'jumpsuit', 'pso', 380, 9, '#5f88b9', '#a9683e'),
  // boty
  tenisky_bile: D('Bílé tenisky', 'boty', 'sneakers', 'psl', 0, 0, '#fffaf5'),
  tenisky_ruzove: D('Růžové tenisky', 'boty', 'sneakers', 'psr', 110, 2, '#f59bb0'),
  mokasiny: D('Mokasíny s podkolenkami', 'boty', 'loafers', 'kr', 160, 0, '#6b3a2a', '#fffaf5'),
  mokasiny_cerne: D('Černé mokasíny', 'boty', 'loafers', 'ek', 180, 5, '#2b2833', '#4a4656'),
  kozacky_hnede: D('Hnědé kozačky', 'boty', 'boots', 'tk', 240, 1, '#8a5230'),
  kozacky_cerne: D('Černé kozačky', 'boty', 'boots', 'to', 260, 6, '#2b2833'),
  baleriny_zlate: D('Zlaté baleríny', 'boty', 'flats', 'er', 190, 4, '#e3bb63'),
  baleriny_cervene: D('Červené baleríny', 'boty', 'flats', 'ekr', 170, 0, '#d6455a'),
  // tašky
  kabelka_hneda: D('Hnědá kabelka', 'taska', 'handbag', 'k', 140, 0, '#a5693c', '#e3bb63'),
  kabelka_bila: D('Bílá kabelka', 'taska', 'handbag', 'er', 190, 4, '#fff6ea', '#e3bb63'),
  kabelka_malina: D('Malinová kabelka', 'taska', 'handbag', 'or', 210, 8, '#d4557a', '#e3bb63'),
  taska_platena: D('Plátěná taška', 'taska', 'tote', 'pls', 80, 1, '#fbeed6', '#e97f95'),
  psanicko: D('Zlaté psaníčko', 'taska', 'clutch', 'e', 230, 6, '#e3bb63', '#fff6ea'),
  // na hlavu
  baret_cerveny: D('Červený baret', 'hlava', 'beret', 'tkr', 130, 2, '#d6455a'),
  baret_kremovy: D('Krémový baret', 'hlava', 'beret', 'tek', 140, 7, '#f3e3c8'),
  klobouk: D('Slaměný klobouk', 'hlava', 'strawhat', 'lr', 150, 1, '#ecc98c', '#f07f96'),
  masle: D('Růžová mašle', 'hlava', 'bow', 'r', 90, 0, '#f07f96', '#dc6a83'),
  masle_cerna: D('Sametová mašle', 'hlava', 'bow', 'er', 110, 5, '#33303c', '#e3bb63'),
  // ostatní doplňky
  bryle_kulate: D('Kulaté brýle', 'oci', 'glasses', 'kr', 100, 1, '#3a2f3a'),
  bryle_zlate: D('Zlaté obroučky', 'oci', 'glasses', 'ek', 160, 6, '#d9a441'),
  nausnice: D('Zlaté náušnice', 'usi', 'earrings', 'e', 150, 3, '#e3bb63'),
  nahrdelnik: D('Náhrdelník', 'krk', 'necklace', 'er', 140, 0, '#e3bb63', '#f07f96'),
  sala_cervena: D('Červená šála', 'krk', 'scarf', 'tr', 120, 2, '#d6455a', '#fff6ea'),
  sala_seda: D('Šedá šála', 'krk', 'scarf', 'tk', 120, 5, '#a9a6b3', '#6f6c7a'),
};
for (const id in VECI) { VECI[id].id = id; VECI[id].od *= 2; } // od = kolik celkem získaných hvězd odemkne věc
export const START = ['tee_bila', 'svetr_vanilka', 'kosile_bila', 'dzinsy', 'sukne_karo', 'kalhoty_cerne', 'tenisky_bile', 'mokasiny', 'kabelka_hneda', 'masle'];
export const STYLY = { e: 'elegantní', p: 'pohodlné', r: 'roztomilé', s: 'sportovní', t: 'teplé', o: 'odvážné', k: 'klasické', l: 'letní' };
export const KATEGORIE = [
  ['vrch', 'Svršky', ['vrch']], ['bunda', 'Bundy', ['bunda']], ['spodek', 'Spodky', ['spodek']], ['saty', 'Šaty', ['saty']],
  ['boty', 'Boty', ['boty']], ['dopl', 'Doplňky', ['taska', 'hlava', 'oci', 'usi', 'krk']],
];
// chce: styl -> váha; barvy: preferovaná nálada (pastel, tmave, teple, vyrazne, neutral)
export const TEMATA = [
  { id: 'skola', nazev: 'První den na vysoké', prosba: 'Chci působit chytře, ale hlavně v tom vydržet celý den.', chce: { k: .55, p: .45 }, nechce: 'o', barvy: 'neutral' },
  { id: 'brunch', nazev: 'Brunch s kamarádkami', prosba: 'Něco roztomilého a jarního. Fotek bude spousta!', chce: { r: .6, l: .45 }, nechce: 't', barvy: 'pastel' },
  { id: 'pohovor', nazev: 'Pracovní pohovor', prosba: 'Potřebuju vypadat profesionálně, žádné výstřelky.', chce: { e: .5, k: .55 }, nechce: 'so', barvy: 'neutral' },
  { id: 'les', nazev: 'Podzimní procházka', prosba: 'Bude foukat. Chci být v teple a ladit s listím.', chce: { t: .65, p: .3, k: .2 }, nechce: 'l', barvy: 'teple' },
  { id: 'rande', nazev: 'Rande v kavárně', prosba: 'Chci být půvabná, ale ne přehnaně nastrojená.', chce: { r: .5, e: .45 }, nechce: 's', barvy: 'pastel' },
  { id: 'piknik', nazev: 'Letní piknik', prosba: 'Sluníčko, deka a limonáda. Něco lehkého!', chce: { l: .65, r: .3, p: .25 }, nechce: 't', barvy: 'pastel' },
  { id: 'koncert', nazev: 'Koncert pod širákem', prosba: 'Chci zářit v první řadě. Klidně to přežeň.', chce: { o: .7, p: .25 }, nechce: 'e', barvy: 'tmave' },
  { id: 'trhy', nazev: 'Vánoční trhy', prosba: 'Mrzne, až praští. Teplo a trocha svátečního kouzla.', chce: { t: .7, r: .3 }, nechce: 'l', barvy: 'teple' },
  { id: 'ples', nazev: 'Maturitní ples', prosba: 'Jednou za život! Chci vypadat jako hvězda večera.', chce: { e: .75, r: .15, o: .1 }, nechce: 'sp', barvy: 'vyrazne' },
  { id: 'cviceni', nazev: 'Ranní jóga v parku', prosba: 'Hlavně ať se v tom dá hýbat.', chce: { s: .7, p: .4 }, nechce: 'e', barvy: 'pastel' },
  { id: 'galerie', nazev: 'Vernisáž v galerii', prosba: 'Umělci si potrpí na styl. Elegance s nápadem.', chce: { e: .5, o: .4, k: .15 }, nechce: 's', barvy: 'tmave' },
  { id: 'gauc', nazev: 'Líné odpoledne doma', prosba: 'Film, čaj a deka. Měkké a pohodlné.', chce: { p: .6, t: .4 }, nechce: 'e', barvy: 'pastel' },
  { id: 'svatba', nazev: 'Svatba kamarádky', prosba: 'Slavnostně, ale bílá je jen pro nevěstu.', chce: { e: .6, r: .4 }, nechce: 'so', barvy: 'pastel' },
  { id: 'mesto', nazev: 'Výlet do Paříže', prosba: 'Chci zapadnout mezi Pařížanky.', chce: { k: .55, e: .35, r: .2 }, nechce: 's', barvy: 'neutral' },
];
export const NALADY = { pastel: 'Jemné pastely', tmave: 'Tmavé tóny', teple: 'Teplé barvy', vyrazne: 'Výrazné barvy', neutral: 'Klidné barvy' };
export const ZAKAZNICE = [
  { jmeno: 'Nela', plet: '#f3c2a2', vlasy: 'bob', barvaVlasu: '#e2ad62', oblicej: 'usmev' },
  { jmeno: 'Bára', plet: '#a06a48', vlasy: 'fringe', barvaVlasu: '#2c2026', oblicej: 'usmev' },
  { jmeno: 'Klára', plet: '#edb592', vlasy: 'long', barvaVlasu: '#7a452b', oblicej: 'usmev' },
  { jmeno: 'Ema', plet: '#f6cbb0', vlasy: 'pony', barvaVlasu: '#c4552f', oblicej: 'knoflik' },
  { jmeno: 'Sofie', plet: '#8a5a3e', vlasy: 'wavy', barvaVlasu: '#3a2620', oblicej: 'usmev' },
  { jmeno: 'Tereza', plet: '#f0bd9b', vlasy: 'short', barvaVlasu: '#4a3040', oblicej: 'knoflik' },
  { jmeno: 'Justýna', plet: '#d99a72', vlasy: 'wavy', barvaVlasu: '#b8793f', oblicej: 'usmev' },
  { jmeno: 'Viky', plet: '#f3c2a2', vlasy: 'fringe', barvaVlasu: '#e58fa8', oblicej: 'usmev' },
];
export const JA = { jmeno: 'Ty', plet: '#efb996', vlasy: 'long', barvaVlasu: '#7d4a30', oblicej: 'usmev' };
export const PLETE = ['#f8d4bd', '#f3c2a2', '#e3a881', '#c4855c', '#a06a48', '#6f4630'];
export const VLASY = [['long', 'Dlouhé'], ['wavy', 'Vlnité'], ['fringe', 'S ofinou'], ['bob', 'Mikádo'], ['short', 'Krátké'], ['pony', 'Culík']];
export const BARVY_VLASU = ['#2c2026', '#4a3040', '#7d4a30', '#b8793f', '#e2ad62', '#c4552f', '#e58fa8', '#9a86d8'];

// ---------------------------------------------------------------- domov
const N = (nazev, model, barvy) => ({ nazev, model, barvy });
const drevo = { svetle: '#e2b57f', stredni: '#c48d58', bile: '#fbf4ea', tmave: '#8a5a3c' };
const KNIHY = { b1: '#8fd0c4', b2: '#ffd27a', b3: '#f59bb0', b4: '#b9a5e8' }, KNIHY2 = { b1: '#e58a6a', b2: '#f6e3bd', b3: '#6f9fa8', b4: '#d8b25e' }, KNIHY3 = { b1: '#9cc3e6', b2: '#fff3e0', b3: '#f3a6b8', b4: '#a9d6b0' };
export const POKOJE = [
  { id: 'obyvak', nazev: 'Obývák', ja: [.72, .25, -.35], sloty: [
    { id: 'steny', nazev: 'Stěny', cena: 1, bod: [-2.6, 1.75, .6], varianty: [{ nazev: 'Růžová a mátová', steny: ['#fbe6e6', '#b7dcd2'] }, { nazev: 'Vanilková a modrá', steny: ['#fff3da', '#a9c8e4'] }, { nazev: 'Krémová a šalvějová', steny: ['#f8efe2', '#a9c0a2'] }, { nazev: 'Levandulová', steny: ['#f4ebf8', '#c9b9ea'] }] },
    { id: 'podlaha', nazev: 'Podlaha', cena: 1, bod: [.6, .05, 1.0], varianty: [{ nazev: 'Medové dřevo', podlaha: '#e3b88a' }, { nazev: 'Světlý dub', podlaha: '#f0d9bb' }, { nazev: 'Tmavý ořech', podlaha: '#a8744e' }] },
    { id: 'pohovka', nazev: 'Pohovka', cena: 2, bod: [-.75, .75, -1.35], pos: [-.75, -1.45, 0], krabice: 1, varianty: [N('Obláček', 'sofa_round', { main: '#f7a3b5', second: '#ffd98f', accent: '#c9b6f0' }), N('Skandi', 'sofa_mid', { main: '#9ed8cc', second: '#fff3e0', accent: '#f7a3b5', wood: drevo.svetle }), N('Knoflík', 'sofa_tuft', { main: '#ffd48a', second: '#c9b6f0', accent: '#fff3e0', wood: drevo.stredni }), N('Rohovka', 'sofa_corner', { main: '#f6ebe0', second: '#9ed8cc', accent: '#f7a3b5', wood: drevo.svetle })] },
    { id: 'koberec', nazev: 'Koberec', cena: 1, bod: [.45, .05, .15], pos: [-.35, -.05, 0], varianty: [N('Terčík', 'rug_round', { main: '#fff3e2', second: '#ffc3a6' }), N('Rámeček', 'rug_box', { main: '#fff8ee', second: '#f59bb0' }), N('Proužky', 'rug_stripe', { main: '#bfe3dc', second: '#fff8ee' })] },
    { id: 'stolek', nazev: 'Stolek', cena: 1, bod: [-.5, .55, -.15], pos: [-.5, -.15, 0], varianty: [N('Kulatý', 'table_round', { wood: drevo.svetle, second: '#8fd0c4', accent: '#f59bb0' }), N('Bubínek', 'table_drum', { main: '#fbf4ea', second: '#f59bb0', accent: '#ffd27a' }), N('S poličkou', 'table_box', { wood: drevo.stredni, second: '#ffd27a', accent: '#b9a5e8' })] },
    { id: 'kreslo', nazev: 'Křeslo', cena: 2, bod: [1.6, .75, -.3], pos: [1.62, -.3, -.95], krabice: 1, varianty: [N('Mušle', 'chair_round', { main: '#9ed8cc', second: '#c9b6f0', wood: drevo.svetle }), N('Ušák', 'chair_box', { main: '#f9b9a6', second: '#fff3e0', wood: drevo.stredni }), N('Sedací vak', 'chair_bag', { main: '#ffd48a', second: '#f7a3b5' })] },
    { id: 'lampa', nazev: 'Lampa', cena: 1, bod: [.62, 1.3, -1.72], pos: [.62, -1.72, 0], varianty: [N('Stojací', 'lamp_floor', { main: '#fff3e0', second: '#e8bd6c' }), N('Trojnožka', 'lamp_tripod', { main: '#ffd9e0', wood: drevo.svetle }), N('Oblouk', 'lamp_arc', { main: '#8fd0c4', second: '#e8bd6c' })] },
    { id: 'police', nazev: 'Knihovna', cena: 2, bod: [-2.45, 1.1, 1.15], pos: [-2.52, 1.15, Math.PI / 2], krabice: 1, varianty: [N('Vysoká', 'shelf_tall', { wood: drevo.svetle, ...KNIHY }), N('Nízká', 'shelf_low', { main: '#fbf4ea', ...KNIHY2 }), N('Závěsná', 'shelf_wall', { wood: drevo.svetle, main: '#fbf4ea', ...KNIHY3 })] },
    { id: 'kytka', nazev: 'Rostlina', cena: 1, bod: [2.25, .9, -1.55], pos: [2.25, -1.55, 0], varianty: [N('Monstera', 'plant_monstera', { main: '#f59bb0' }), N('Tchynin jazyk', 'plant_snake', { main: '#ffd27a' }), N('Palma', 'plant_palm', { main: '#8fd0c4' })] },
    { id: 'obrazy', nazev: 'Obrazy', cena: 1, bod: [-.75, 1.75, -2.1], pos: [-.75, -2.13, 0], y: 1.66, varianty: [N('Trojice', 'pics_three', { wood: drevo.svetle, ...KNIHY }), N('Velký obraz', 'pics_big', { wood: drevo.svetle, ...KNIHY2 }), N('Galerie', 'pics_grid', { wood: drevo.bile, ...KNIHY3 })] },
    { id: 'zavesy', nazev: 'Závěsy', cena: 1, bod: [1.45, 2.1, -2.0], pos: [1.45, -2.04, 0], varianty: [N('Dlouhé bílé', 'curtain_long', { main: '#fffaf2', second: '#e8bd6c' }), N('S volánem', 'curtain_valance', { main: '#ffd9e0', second: '#f7a3b5' }), N('Římská roleta', 'curtain_roman', { main: '#fff3e0', second: drevo.svetle })] },
    { id: 'svetlo', nazev: 'Lustr', cena: 1, bod: [-.5, 2.05, -.2], pos: [-.5, -.2, 0], y: 2.7, varianty: [N('Klobouk', 'pend_dome', { main: '#ffd27a' }), N('Lampion', 'pend_ball', { main: '#fff3e0' }), N('Kytka', 'pend_flower', { main: '#fff0d0', second: '#e8bd6c' })] },
  ] },
  { id: 'loznice', nazev: 'Ložnice', ja: [.72, .1, -.3], sloty: [
    { id: 'steny', nazev: 'Stěny', cena: 1, bod: [-2.6, 1.75, .6], varianty: [{ nazev: 'Levandulová', steny: ['#f3ecfa', '#cdbfec'] }, { nazev: 'Broskvová', steny: ['#fff0e6', '#fbc9b2'] }, { nazev: 'Nebeská', steny: ['#eef5fb', '#b5d2ec'] }, { nazev: 'Pistáciová', steny: ['#f5f6e6', '#c3d9a8'] }] },
    { id: 'podlaha', nazev: 'Podlaha', cena: 1, bod: [.9, .05, 1.0], varianty: [{ nazev: 'Světlý dub', podlaha: '#f0d9bb' }, { nazev: 'Medové dřevo', podlaha: '#e3b88a' }, { nazev: 'Bílená prkna', podlaha: '#f3ebe2' }] },
    { id: 'postel', nazev: 'Postel', cena: 3, bod: [-.95, .9, -.9], pos: [-.95, -1.06, 0], krabice: 1, varianty: [N('Měkká', 'bed_soft', { main: '#f7a3b5', second: '#fff3e0' }), N('Dřevěná', 'bed_wood', { main: '#a9c8e4', second: '#ffd98f', wood: drevo.svetle }), N('S nebesy', 'bed_canopy', { main: '#d8c9f5', second: '#f7a3b5', accent: '#fffaf2', wood: '#fffaf2' })] },
    { id: 'nocni', nazev: 'Noční stolek', cena: 1, bod: [.18, .75, -1.85], pos: [.20, -1.87, 0], varianty: [N('Se zásuvkami', 'night_box', { main: '#fbf4ea', second: '#f59bb0', wood: drevo.svetle }), N('Kulatý', 'night_round', { second: '#8fd0c4', wood: drevo.svetle }), N('Taburet', 'night_stool', { main: '#ffd48a', second: '#b9a5e8', wood: drevo.bile })] },
    { id: 'skrin', nazev: 'Skříň', cena: 2, bod: [-2.3, 1.3, 1.25], pos: [-2.40, 1.25, Math.PI / 2], krabice: 1, varianty: [N('Venkovská', 'ward_panel', { main: '#fbf4ea', second: '#d8c9f5', wood: '#e8bd6c' }), N('Zrcadlová', 'ward_mirror', { main: '#f9c9d2', second: '#fbe0e4', wood: '#e8bd6c' }), N('Otevřená', 'ward_open', { wood: drevo.svetle, ...KNIHY })] },
    { id: 'toaletka', nazev: 'Toaletka', cena: 2, bod: [2.2, 1.1, -.4], pos: [2.40, -.45, -Math.PI / 2], krabice: 1, varianty: [N('Kulaté zrcadlo', 'van_round', { main: '#fbf4ea', second: '#f59bb0', accent: '#ffd27a', wood: drevo.svetle }), N('Herecká', 'van_lights', { main: '#f9c9d2', second: '#fffaf2', accent: '#c9b6f0', wood: drevo.svetle }), N('Oválné zrcadlo', 'van_oval', { main: '#bfe3dc', second: '#fff3e0', accent: '#f7a3b5', wood: '#e8bd6c' })] },
    { id: 'koberec', nazev: 'Koberec', cena: 1, bod: [.75, .05, .35], pos: [.45, .35, 0], varianty: [N('Terčík', 'rug_round', { main: '#fff8ee', second: '#c9b6f0' }), N('Rámeček', 'rug_box', { main: '#ffe3e6', second: '#fff8ee' }), N('Proužky', 'rug_stripe', { main: '#fbd3c0', second: '#fff8ee' })] },
    { id: 'kytka', nazev: 'Rostlina', cena: 1, bod: [2.1, 1.45, -1.7], pos: [2.28, -1.65, 0], varianty: [N('Palma', 'plant_palm', { main: '#ffd27a' }), N('Monstera', 'plant_monstera', { main: '#b9a5e8' }), N('Tchynin jazyk', 'plant_snake', { main: '#f59bb0' })] },
    { id: 'obrazy', nazev: 'Obrazy', cena: 1, bod: [-.95, 1.8, -2.1], pos: [-.95, -2.13, 0], y: 1.80, varianty: [N('Velký obraz', 'pics_big', { wood: drevo.bile, ...KNIHY }), N('Trojice', 'pics_three', { wood: drevo.svetle, ...KNIHY3 }), N('Galerie', 'pics_grid', { wood: drevo.svetle, ...KNIHY2 })] },
    { id: 'zavesy', nazev: 'Závěsy', cena: 1, bod: [1.45, 2.1, -2.0], pos: [1.45, -2.04, 0], varianty: [N('S volánem', 'curtain_valance', { main: '#fffaf2', second: '#c9b6f0' }), N('Dlouhé růžové', 'curtain_long', { main: '#fbd3da', second: '#e8bd6c' }), N('Římská roleta', 'curtain_roman', { main: '#e9e0fa', second: drevo.bile })] },
    { id: 'svetlo', nazev: 'Lustr', cena: 1, bod: [.2, 2.05, 0], pos: [.2, 0, 0], y: 2.7, varianty: [N('Lampion', 'pend_ball', { main: '#ffe3e6' }), N('Kytka', 'pend_flower', { main: '#fff0d0', second: '#e8bd6c' }), N('Klobouk', 'pend_dome', { main: '#b9a5e8' })] },
  ] },
];

// Postava: kostra, oblékání, pózy a animace
import * as THREE from '../lib/three.module.min.js';
import { model, maModel, material, objekt, chtej } from './modely.js';
import { VECI } from './veci.js';
import { STRIHY } from './strihy.js';
import { podstin } from './svet.js';

const V = (x, y, z) => new THREE.Vector3(x, y, z).normalize();
const RODIC = { spine: 'pelvis', neck: 'spine', head: 'neck', arm_l: 'spine', fore_l: 'arm_l', hand_l: 'fore_l', arm_r: 'spine', fore_r: 'arm_r', hand_r: 'fore_r', thigh_l: 'pelvis', calf_l: 'thigh_l', foot_l: 'calf_l', thigh_r: 'pelvis', calf_r: 'thigh_r', foot_r: 'calf_r', eye_l: 'head', eye_r: 'head', mouth: 'head' };
// směry paží: [levá nadloktí, levé předloktí, pravé nadloktí, pravé předloktí]; levá = +x
const POZY = {
  stoj: { a: [V(.26, -1, .02), V(.14, -1, .16), V(-.26, -1, .02), V(-.14, -1, .16)], h: [0, 0, .05], b: 0, n: [.02, -.02] },
  bok: { a: [V(.27, -1, .02), V(.15, -1, .16), V(-.80, -1, -.22), V(.52, -.62, .52)], h: [0, .06, -.08], b: .035, n: [.05, -.01] },
  mava: { a: [V(.26, -1, .02), V(.14, -1, .16), V(-.85, -.42, .22), V(-.38, 1, .30)], h: [0, -.05, .08], b: -.02, n: [.03, -.02] },
  hura: { a: [V(.55, .75, .15), V(.12, 1, .12), V(-.55, .75, .15), V(-.12, 1, .12)], h: [-.08, 0, 0], b: 0, n: [.03, -.03] },
  stydi: { a: [V(.34, -1, .22), V(-.62, -.18, .72), V(-.34, -1, .22), V(.62, -.22, .72)], h: [.10, 0, -.10], b: -.02, n: [.01, -.01] },
  tleska: { a: [V(.36, -.9, .35), V(-.36, .22, .9), V(-.36, -.9, .35), V(.36, .22, .9)], h: [0, 0, .06], b: 0, n: [.02, -.02] },
};
const q1 = new THREE.Quaternion(), q2 = new THREE.Quaternion(), v1 = new THREE.Vector3(), e1 = new THREE.Euler();
// jak se kousky k sobě chovají
const mn = t => new Set(t.split(' ')), dleDruhu = (...d) => new Set(Object.values(STRIHY).filter(x => d.includes(x.druh)).map(x => x.model));
const SUKNE = dleDruhu('suknek', 'sukned'), NOHAVICE = dleDruhu('overaly');
const SIRE = { ballgown: .80, princess: .72, tutu: .55, corsetdress: .55, rufflegown: .52, tulle_maxi: .46, longsleevegown: .46, tulle_midi: .40, tulledress: .40, teadress: .36, bubble: .36, bubbledress: .36, traingown: .34, capegown: .30, boho: .34, tiered_maxi: .32, circle: .34, skater: .30, hilo: .3, tiered_mini: .3, tiered_midi: .3, tiered_dress: .3, puffdress: .34, folkdress: .34, pleat_maxi: .28, pleat_midi: .22, buttonskirt: .18, wrapskirt: .20, kilt: .16, mermaid: .16, midi: .24, maxi: .26, sundress: .28, sunstrap: .26, slitgown: .26, onegown: .28, wrapdress: .26, gown: .28, offgown: .3, velvetgown: .28, greekgown: .26, haltermaxi: .28, nightgown: .28, pinafore: .24, dungareeskirt: .20, feather_mini: .26, fauxfurdress: .22, polodress: .18, offmini: .18, knitmaxi: .20, aline: .24, pleat: .2, santadress: .24, tennis: .22, culottes: .1, partysuit: .08, romper: .08, palazzo: .08 };
const DLOUHE = mn('trench longcoat furcoat robe coat duffle parka raincoat cardigan_long kimono cape'), KRATKE = mn('shorts hotshorts shortalls culottes bermuda bikeshorts ruffleshorts romper pjshortset capri'), BEZRUK = mn('vest_puffer vest_fur vest_denim cape boa shawl poncho'), VYSOKE = mn('paperbag palazzo bermuda sequinpants ruffleshorts');
const UZKE = mn('slim jeans leggings joggers onesie dungarees leatherpants momjeans boilersuit'), SIROKE = mn('wide flares jumpsuit partysuit cargo palazzo paperbag trackpants sequinpants velvetpants tracksuit pjset');
const BOTY = { boots: .206, chunky: .206, laceboots: .206, kneeboots: .300, overknee: .385, rainboots: .215, cowboy: .215, furboots: .160, ankleboots: .115, hightops: .100 };
const NEZASTRCIT = mn('peplum tunic babydoll blouse_wrapruf wrap_ballet');
const PODTO = new Set(['dungarees', 'shortalls']), OTEVRENE = new Set(['hilo', 'wrapdress', 'fringeskirt', 'flapper', 'slitgown']);
const ZAKLAD = { vrch: ['tank', { main: '#f4ece6' }], spodek: ['shorts', { main: '#e6dcd6' }] };

const bityM = new Map(), bity = id => { if (!bityM.has(id)) bityM.set(id, Uint8Array.from(atob(model(id).meta.skryj || ''), c => c.charCodeAt(0))); return bityM.get(id); }; // plošky těla zakryté oblečením

export class Postava {
  constructor(vzhled, sady) {
    this.g = new THREE.Group(); this.sit = new THREE.Group(); this.g.add(this.sit); this.stin = podstin(.62, .5, .42); this.stin.position.y = .026; this.g.add(this.stin);
    const M = model('body').meta; this.M = M;
    this.kosti = {}; const seznam = M.order.map(n => { const b = new THREE.Bone(); b.name = n; this.kosti[n] = b; return b; });
    for (const n of M.order) {
      const p = RODIC[n], a = M.bones[n], r = p ? M.bones[p] : [0, 0, 0];
      this.kosti[n].position.set(a[0] - r[0], a[1] - r[1], a[2] - r[2]);
      (p ? this.kosti[p] : this.sit).add(this.kosti[n]);
    }
    this.sit.updateMatrixWorld(true); this.kostra = new THREE.Skeleton(seznam);
    const d = (a, b) => new THREE.Vector3(...M.bones[b]).sub(new THREE.Vector3(...M.bones[a])).normalize();
    this.klid = { arm_l: d('arm_l', 'fore_l'), fore_l: d('fore_l', 'hand_l'), arm_r: d('arm_r', 'fore_r'), fore_r: d('fore_r', 'hand_r') };
    this.y0 = M.bones.pelvis[1]; this.pas = M.bones.pelvis[1] + .089;
    this.poza = 'stoj'; this.chuze = 0; this.t = Math.random() * 20; this.mrk = 1 + Math.random() * 3; this.skok = 0; this.radost = 0;
    this.casti = []; this.taska = null;
    this.oblec(vzhled, sady);
  }
  _pridej(id, barvy, volby = {}) {
    const vys = [];
    for (const p of model(id).parts) {
      const mat = material(p.m, barvy, { skin: true, ...volby });
      const o = new THREE.SkinnedMesh(p.geo, mat); o.frustumCulled = false; o.castShadow = o.receiveShadow = p.m.k !== 'tulle'; if (p.m.k === 'tulle') o.renderOrder = 1;
      this.sit.add(o); o.bind(this.kostra, new THREE.Matrix4()); this.casti.push(o); vys.push(o);
    }
    return vys;
  }
  /** vzhled: {plet, vlasy, barvaVlasu, oblicej}; sady: {slot: id věci} */
  oblec(vzhled, sady) {
    for (const o of this.casti) { this.sit.remove(o); if (o.userData.vlastniGeo) o.geometry.dispose(); }
    this.casti = []; if (this.taska) { this.sit.remove(this.taska); this.taska = null; }
    this.vzhled = vzhled; this.puvodni = sady; this.sady = { ...sady };
    const kuze = { kuze: vzhled.plet }, maska = new Set(), S = this.sady;
    const obl = {}, chybi = []; for (const s in S) if (S[s] && VECI[S[s]]) { const v = VECI[S[s]]; if (maModel(v.model)) obl[s] = [v.model, v.barvy]; else chybi.push(v.model); }
    if (PODTO.has(obl.saty?.[0]) && !maModel('tee')) chybi.push('tee');
    if (chybi.length) { const z = this.zadost = {}; Promise.all(chybi.map(chtej)).then(() => { if (this.zadost === z && !this.zruseno) this.oblec(this.vzhled, this.puvodni); }).catch(() => {}); } else this.zadost = null;
    if (!obl.saty) { obl.vrch ??= ZAKLAD.vrch; obl.spodek ??= ZAKLAD.spodek; }
    const sp = obl.spodek?.[0], st = obl.saty?.[0], bu = obl.bunda?.[0], bo = obl.boty?.[0], sukne = SUKNE.has(sp), dolni = sp || st, sirka = SIRE[dolni] || 0, dlouha = DLOUHE.has(bu);
    if (obl.nohy && !(sukne || KRATKE.has(dolni) || (st && !NOHAVICE.has(st)))) delete obl.nohy;
    if (PODTO.has(st)) obl.pod = ['tee', { main: '#fffaf3' }];
    const skirt = sukne || (st && !NOHAVICE.has(st)), dira = skirt && maModel(dolni) ? [this._lem(dolni) + (OTEVRENE.has(dolni) ? .16 : .035), this.pas + .012] : null;
    for (const s in obl) {
      const [id, b] = obl[s]; if (!maModel(id)) continue;
      if (!model(id).parts[0].geo.attributes.skinIndex) { this.taska = objekt(id, b); this.sit.add(this.taska); continue; }
      const horni = s === 'vrch' || s === 'saty', upr = (s === 'vrch' && (sukne || VYSOKE.has(sp))) || (horni && bu) || (bu && (s === 'spodek' || s === 'saty')) || (BOTY[bo] && (s === 'spodek' || s === 'saty') && !sukne) || (s === 'boty' && SIROKE.has(dolni)) || s === 'nohy' || (s === 'krk' && bu) || s === 'pod' || s === 'spodek';
      const ms = this._pridej(id, b, upr ? { vlastni: true } : {});
      if (upr) for (const o of ms) {
        const U = o.material.userData.U; U.pas.value = this.pas; if (s === 'pod') { U.shr.value = .012; U.cut.value = this.pas - .01; }
        if (s === 'vrch' && (sukne || VYSOKE.has(sp)) && !NEZASTRCIT.has(id)) U.cut.value = this.pas - .006;  if (s === 'nohy' && dira) U.dira.value.set(dira[0], 9); if (s === 'spodek' && !sukne) U.bok.value = .05;
        if (bu) { if (horni) { U.shr.value = .0055; if (bu !== 'bolero' && !BEZRUK.has(bu)) U.ruk.value = .42; } if (s === 'spodek') U.bok.value = .06; if (id === 'nightgown') U.pas.value = this.pas + .20; if (dlouha && (sukne || (s === 'saty' && !NOHAVICE.has(id)))) U.uz.value = sirka > .5 ? .50 : sirka > .2 ? .70 : .84; }
        if (BOTY[bo] && UZKE.has(id)) U.cut.value = BOTY[bo]; if (s === 'boty') U.max.value = .10;
      }
      if (id !== 'tights') maska.add(id);
      if (s === 'krk' && bu) for (const o of ms) o.material.userData.U.pred.value = .02;
    }
    this.siroka = sukne || (st && !NOHAVICE.has(st)) ? Math.max(.15, sirka) : sirka;
    const bl = vzhled.barvaVlasu;
    this._pridej('hair_' + vzhled.vlasy, {}, { vlasy: bl });
    this._pridej('face_' + (vzhled.oblicej || 'usmev'), { brow: '#' + new THREE.Color(bl).multiplyScalar(.5).getHexString() }, kuze);
    // tělo: schovat plošky zakryté oblečením
    const p = model('body').parts[0], src = p.geo.index.array, pryc = new Set(); maska.forEach(id => { const b = bity(id); for (let i = 0; i < b.length; i++) if (b[i]) for (let k = 0; k < 8; k++) if (b[i] & (128 >> k)) pryc.add(i * 8 + k); });
    const nove = []; for (let i = 0; i < p.fm.length; i++) if (!pryc.has(p.fm[i])) nove.push(src[i * 3], src[i * 3 + 1], src[i * 3 + 2]);
    const g = new THREE.BufferGeometry(); for (const a in p.geo.attributes) g.setAttribute(a, p.geo.attributes[a]); g.setIndex(nove);
    const o = new THREE.SkinnedMesh(g, material(p.m, {}, { skin: true, vlastni: !!dira, ...kuze })); if (dira) o.material.userData.U.dira.value.set(...dira); o.frustumCulled = false; o.castShadow = o.receiveShadow = true; o.userData.vlastniGeo = true;
    this.sit.add(o); o.bind(this.kostra, new THREE.Matrix4()); this.casti.push(o);
  }
  _lem(id) { let m = 9; for (const p of model(id).parts) { if (p.m.k === 'tulle' && id !== 'tutu') continue; if (!p.geo.boundingBox) p.geo.computeBoundingBox(); m = Math.min(m, p.geo.boundingBox.min.y); } return m; }
  poskoc() { this.skok = 1; }
  tik(dt) {
    this.t += dt; const t = this.t, K = this.kosti, P = POZY[this.poza] || POZY.stoj, w = this.chuze, f = 1 - Math.exp(-dt * 9), krok = Math.sin(t * 7.2) * w;
    const aim = (s, i) => {
      const x = s === 'l' ? 1 : -1; let a = P.a[i], b = P.a[i + 1];
      v1.copy(a); if (this.siroka && a.y < -.9 && Math.abs(a.x) < .4) v1.x += x * this.siroka; v1.z += krok * .42 * -x; v1.y += Math.sin(t * 1.7 + x) * .012; v1.normalize();
      q1.setFromUnitVectors(this.klid['arm_' + s], v1); K['arm_' + s].quaternion.slerp(q1, f);
      v1.copy(b);
      if (this.poza === 'mava' && s === 'r') { v1.x += Math.sin(t * 9) * .32; v1.normalize(); }
      if (this.poza === 'tleska') { v1.x += x * (Math.sin(t * 13) * .16 - .02); v1.normalize(); }
      if (this.poza === 'hura') { v1.x += Math.sin(t * 8 + x) * .2; v1.normalize(); }
      v1.z += Math.max(0, -krok * x) * .35; v1.normalize();
      q2.copy(q1).invert(); v1.applyQuaternion(q2); q2.setFromUnitVectors(this.klid['fore_' + s], v1); K['fore_' + s].quaternion.slerp(q2, f);
    };
    aim('l', 0); aim('r', 2);
    const na = (n, x, y, z) => { q1.setFromEuler(e1.set(x, y, z)); K[n].quaternion.slerp(q1, f); };
    na('pelvis', 0, krok * .10, P.b + Math.sin(t * 7.2) * w * .025 + Math.sin(t * .8) * .010);
    na('spine', .008 * Math.sin(t * 1.7), -krok * .16, -P.b * 1.4 - Math.sin(t * .8) * .016);
    na('neck', 0, 0, P.b * .5); na('head', P.h[0] + Math.sin(t * .9) * .02 + (this.radost ? Math.sin(t * 8) * .03 : 0), P.h[1] + Math.sin(t * .47) * .06 * (1 - w), P.h[2] + Math.sin(t * .63) * .025);
    for (const [s, x] of [['l', 1], ['r', -1]]) {
      const kr = krok * x; na('thigh_' + s, -kr * .42, 0, -x * .075 + P.n[x > 0 ? 0 : 1] - P.b); na('calf_' + s, Math.max(0, kr) * .1 + Math.max(0, Math.cos(t * 7.2) * w * -x) * .5, 0, x * .05); na('foot_' + s, kr * .22, 0, x * .02);
    }
    // mrkání
    this.mrk -= dt; const z = this.mrk < .13 ? Math.max(.08, Math.abs(this.mrk - .065) / .065) : 1; if (this.mrk < 0) this.mrk = 1.6 + Math.random() * 3.4;
    const rad = this.radost ? .55 : 1; K.eye_l.scale.y = K.eye_r.scale.y = Math.min(z, 1) * (this.radost ? .92 : 1);
    K.mouth.scale.set(this.radost ? 1.3 : 1, this.radost ? 1.35 : 1 + Math.sin(t * 1.3) * .04, 1);
    if (this.skok > 0) { this.skok = Math.max(0, this.skok - dt * 2.6); }
    // nohy na zemi
    this.sit.position.y = 0; this.sit.updateMatrixWorld(true);
    const fy = Math.min(v1.setFromMatrixPosition(K.foot_l.matrixWorld).y, v1.setFromMatrixPosition(K.foot_r.matrixWorld).y) - this.g.getWorldPosition(v1).y;
    this.sit.position.y = this.M.bones.foot_l[1] - fy + .012 + Math.sin(this.skok * Math.PI) * .13;
    if (this.taska) {
      const h = K.hand_l; v1.fromArray(this.M.tip.l).sub(new THREE.Vector3(...this.M.bones.hand_l)).multiplyScalar(2.6); h.localToWorld(v1); this.sit.worldToLocal(v1);
      this.taska.position.copy(v1); this.taska.rotation.set(krok * .18 + Math.sin(t * 1.5) * .02, 1.25, 0);
    }
  }
  zrus() { this.zruseno = true; this.g.parent?.remove(this.g); for (const o of this.casti) if (o.userData.vlastniGeo) o.geometry.dispose(); this.kostra.dispose(); }
}

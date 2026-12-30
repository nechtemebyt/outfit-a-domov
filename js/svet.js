// Vykreslování: renderer, světla, tři scény (šatna, přehlídka, domov) a náhledy věcí
import * as THREE from '../lib/three.module.min.js';
import { objekt, material, model } from './modely.js';
import { VECI, POKOJE } from './veci.js';

export let renderer;
const cil = { pos: new THREE.Vector3(0, 1, 5), look: new THREE.Vector3(0, .9, 0), fov: 34, dx: 0, dy: 0 };
export const kamera = new THREE.PerspectiveCamera(34, 1, .05, 90);
const ted = { pos: new THREE.Vector3(0, 1, 5), look: new THREE.Vector3(0, .9, 0), fov: 34, dx: 0, dy: 0 };
let W = 1, H = 1, prostredi, kvalita = 'auto';

function pozadi(horni, dolni, slunce = .0) {
  const s = new THREE.Scene(), g = new THREE.SphereGeometry(20, 32, 24), c = [], p = g.attributes.position, a = new THREE.Color(horni), b = new THREE.Color(dolni), t = new THREE.Color();
  for (let i = 0; i < p.count; i++) { const y = p.getY(i) / 20; t.copy(b).lerp(a, Math.min(1, Math.max(0, y * .75 + .5))); c.push(t.r, t.g, t.b); }
  g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); s.add(new THREE.Mesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.BackSide })));
  const box = (x, y, z, w, h, i, col = '#fff6ea') => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(col).multiplyScalar(i), side: THREE.DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); s.add(m); };
  box(-7, 8, 7, 8, 6, 3.2); box(9, 5, 3, 5, 7, 1.7, '#ffe3d6'); box(0, 11, -3, 10, 6, 1.6, '#eef4ff');
  return s;
}
export function start(platno) {
  renderer = new THREE.WebGLRenderer({ canvas: platno, antialias: true, powerPreference: 'high-performance' });
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap;
  renderer.toneMapping = THREE.NeutralToneMapping; renderer.toneMappingExposure = 1.0;
  const pm = new THREE.PMREMGenerator(renderer); prostredi = pm.fromScene(pozadi('#fffaf7', '#f3e2da'), .03).texture; pm.dispose();
  velikost(); addEventListener('resize', velikost);
}
export function velikost() {
  W = innerWidth; H = innerHeight; const dpr = Math.min(devicePixelRatio || 1, kvalita === 'nizka' ? 1 : 2);
  renderer.setPixelRatio(dpr); renderer.setSize(W, H, false); renderer.shadowMap.needsUpdate = true;
}
export function nastavKvalitu(k) { kvalita = k; for (const s of Object.values(sceny)) if (s) s.traverse(o => { if (o.isDirectionalLight && o.castShadow) { const n = k === 'nizka' ? 1024 : 2048; if (o.shadow.mapSize.x !== n) { o.shadow.mapSize.set(n, n); o.shadow.map?.dispose(); o.shadow.map = null; } } }); velikost(); }
function zaklad(sila, slunce, pozice, cilS, rozsah, barvaPozadi) {
  const s = new THREE.Scene(); s.environment = prostredi; s.environmentIntensity = sila; s.background = new THREE.Color(barvaPozadi);
  const l = new THREE.DirectionalLight('#fff0dc', slunce); l.position.set(...pozice); l.target.position.set(...cilS); s.add(l, l.target); l.castShadow = true;
  l.shadow.mapSize.set(2048, 2048); const c = l.shadow.camera; c.left = c.bottom = -rozsah; c.right = c.top = rozsah; c.near = .5; c.far = 24; l.shadow.bias = -.0004; l.shadow.normalBias = .022; l.shadow.radius = 4.5; s.userData.slunce = l;
  return s;
}
export const sceny = { satna: null, prehlidka: null, domov: null };
export let aktivni = null;
export function scena(jm) { aktivni = sceny[jm] ??= STAV[jm](); return aktivni; }
const STAV = {
  satna() {
    const s = zaklad(.86, 1.7, [-2.6, 5.2, 5], [0, .8, 0], 3.2, '#fbe6ea'); s.add(objekt('dressroom')); return s;
  },
  prehlidka() {
    const s = zaklad(.88, 1.7, [-3, 6.5, 6], [0, .6, .8], 4.6, '#fbdde2');
    const st = objekt('stage'); st.position.z = -2.2; s.add(st);
    const pod = new THREE.Mesh(new THREE.PlaneGeometry(40, 30), new THREE.MeshStandardMaterial({ color: '#f9cdd4', roughness: .85 })); pod.rotation.x = -Math.PI / 2; pod.receiveShadow = true; s.add(pod);
    s.fog = new THREE.Fog('#fbdde2', 9, 24);
    const molo = new THREE.Mesh(new THREE.BoxGeometry(1.5, .05, 5.2), new THREE.MeshStandardMaterial({ color: '#fffaf5', roughness: .4 })); molo.position.set(0, .025, 1.1); molo.receiveShadow = true; s.add(molo); s.userData.molo = molo;
    const lem = new THREE.Mesh(new THREE.BoxGeometry(1.62, .03, 5.32), new THREE.MeshStandardMaterial({ color: '#f59bb0', roughness: .6 })); lem.position.set(0, .015, 1.1); lem.receiveShadow = true; s.add(lem); s.userData.lem = lem;
    const vys = [.42, .26, .15], x = [0, -1.0, 1.0], b = ['#ffd27a', '#8fd0c4', '#f59bb0'], g = new THREE.Group();
    for (let i = 0; i < 3; i++) { const p = objekt('podium'); p.scale.y = vys[i]; p.position.set(x[i], 0, .1); g.add(p); const r = objekt('ring', { main: b[i] }); r.position.set(x[i], vys[i] - .09, .1); g.add(r); }
    s.add(g); s.userData.podium = g; s.userData.mista = x.map((q, i) => [q, vys[i], .1]);
    s.userData.balonky = [-3.1, -2.4, 2.5, 3.2, -3.9, 3.9].map((q, i) => { const o = objekt('balloon', { main: ['#ffd27a', '#f59bb0', '#b9a5e8', '#8fd0c4', '#8fd0c4', '#ffd27a'][i] }); o.position.set(q, 2.2 + (i % 3) * .3, -.9 - (i % 2) * .5); s.add(o); return o; });
    return s;
  },
  domov() {
    const s = zaklad(1.08, 3.0, [2.5, 5.0, -7.4], [.1, .2, -.2], 4.6, '#dcefF6');
    s.userData.slunce.color.set('#ffe6c2'); s.userData.slunce.shadow.camera.far = 20;
    const l = new THREE.DirectionalLight('#ffeade', .85); l.position.set(1.5, 3, 5); s.add(l); s.userData.vypln = l;
    for (const [i, x, z, m] of [[0, .4, -5.4, 1.7], [1, 2.7, -5.9, 1.7], [0, 4.2, -4.6, 1.5], [1, -5.2, -.3, 1.6], [0, -5.4, 1.3, 1.5]]) { const t = objekt('tree' + i, {}, false); t.position.set(x, -.5, z); t.scale.setScalar(m); s.add(t); }
    const tr = new THREE.Mesh(new THREE.CircleGeometry(30, 32), new THREE.MeshStandardMaterial({ color: '#b9dfa6', roughness: 1 })); tr.rotation.x = -Math.PI / 2; tr.position.y = -.12; s.add(tr);
    s.userData.pokoj = new THREE.Group(); s.add(s.userData.pokoj); return s;
  },
};
let stinTex;
/** Měkký stín pod objektem */
export function podstin(sx, sz, sila = .34) {
  if (!stinTex) { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'), g = x.createRadialGradient(64, 64, 6, 64, 64, 64); g.addColorStop(0, 'rgba(70,35,30,1)'); g.addColorStop(.55, 'rgba(70,35,30,.55)'); g.addColorStop(1, 'rgba(70,35,30,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); stinTex = new THREE.CanvasTexture(c); stinTex.colorSpace = THREE.SRGBColorSpace; }
  const o = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: stinTex, transparent: true, opacity: sila, depthWrite: false, toneMapped: false })); o.rotation.x = -Math.PI / 2; o.scale.set(sx, sz, 1); o.renderOrder = 2; return o;
}
/** Postaví pokoj podle uložených variant. nahled = {slot, varianta} */
export function postavPokoj(idPokoje, stav, nahled) {
  const s = scena('domov'), P = POKOJE.find(p => p.id === idPokoje), g = s.userData.pokoj; g.clear();
  const vyber = id => nahled && nahled.slot === id ? nahled.varianta : stav[id];
  const v = id => { const i = vyber(id); return i === undefined ? null : P.sloty.find(q => q.id === id).varianty[i]; };
  const st = v('steny')?.steny || ['#e4ddd3', '#d6cec2'], pd = v('podlaha')?.podlaha || '#c9b8a4';
  g.add(objekt('shell', { wall: st[0], wall2: st[1], floor: pd }));
  const slotG = {};
  for (const q of P.sloty) {
    if (!q.pos) continue; const w = v(q.id); let o = null;
    if (w) o = objekt(w.model, w.barvy); else if (q.krabice) { o = objekt('crate'); o.scale.setScalar(.8); }
    if (!o) continue; o.position.set(q.pos[0], q.y ?? .001, q.pos[1]); o.rotation.y = q.pos[2]; o.userData.slot = q.id; if (!q.y && !['koberec', 'zavesy'].includes(q.id)) { const b = new THREE.Box3(); for (const x of model(o.userData.id).parts) { x.geo.computeBoundingBox(); b.union(x.geo.boundingBox); } const r = b.getSize(new THREE.Vector3()), c = b.getCenter(new THREE.Vector3()), st = podstin(r.x * (q.id === 'kytka' ? .7 : 1.28), r.z * (q.id === 'kytka' ? .7 : 1.4), .42); st.position.set(c.x, .024, c.z); o.add(st); } g.add(o); slotG[q.id] = o;
  }
  s.userData.slotG = slotG; return slotG;
}
// ---------------------------------------------------------------- kamera
export function kam(pos, look, fov, dx = 0, dy = 0, hned = false) { cil.pos.set(...pos); cil.look.set(...look); cil.fov = fov; cil.dx = dx; cil.dy = dy; if (hned) { ted.pos.copy(cil.pos); ted.look.copy(cil.look); ted.fov = fov; ted.dx = dx; ted.dy = dy; } }
export function kresli(dt, rychlost = 5) {
  const f = 1 - Math.exp(-dt * rychlost); ted.pos.lerp(cil.pos, f); ted.look.lerp(cil.look, f); for (const k of ['fov', 'dx', 'dy']) ted[k] += (cil[k] - ted[k]) * f;
  kamera.aspect = W / H; kamera.fov = ted.fov; kamera.position.copy(ted.pos); kamera.lookAt(ted.look);
  if (Math.abs(ted.dx) + Math.abs(ted.dy) > .5) kamera.setViewOffset(W, H, ted.dx, ted.dy, W, H); else kamera.clearViewOffset();
  kamera.updateProjectionMatrix(); if (aktivni) renderer.render(aktivni, kamera);
}
export function naObrazovku(b) { const v = new THREE.Vector3(...b).project(kamera); return [(v.x + 1) / 2 * W, (1 - v.y) / 2 * H, v.z < 1]; }
export const rozmer = () => [W, H];
const paprsek = new THREE.Raycaster();
export function trefa(x, y, objekty) { paprsek.setFromCamera(new THREE.Vector2(x / W * 2 - 1, 1 - y / H * 2), kamera); for (const h of paprsek.intersectObjects(objekty, true)) { let o = h.object; while (o && !o.userData.slot) o = o.parent; if (o) return o.userData.slot; } return null; }

// ---------------------------------------------------------------- náhledy věcí
let nr, ns, nk; const hotove = new Map(), fronta = [];
function pripravNahledy() {
  nr = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true }); nr.setPixelRatio(1); nr.setSize(256, 256, false); nr.toneMapping = THREE.NeutralToneMapping; nr.setClearColor(0, 0);
  ns = new THREE.Scene(); ns.add(new THREE.HemisphereLight('#fffaf6', '#e6cfc6', 2.5)); const l = new THREE.DirectionalLight('#fff4e6', 1.9); l.position.set(-1.4, 2.2, 2.6); ns.add(l); nk = new THREE.PerspectiveCamera(20, 1, .1, 60);
}
function vyfot(klic, id, barvy, druh) {
  const g = new THREE.Group(), b = new THREE.Box3();
  for (const p of model(id).parts) { const o = new THREE.Mesh(p.geo, material(p.m, barvy, { nahled: 1, skin: druh === 'veci' })); g.add(o); p.geo.computeBoundingBox(); b.union(p.geo.boundingBox); }
  if (id === 'earrings') b.min.x = b.max.x - .03;
  ns.add(g); const c = b.getCenter(new THREE.Vector3()), r = b.getSize(new THREE.Vector3()), smer = new THREE.Vector3(...(druh === 'veci' ? (r.y < .28 ? [.5, .55, 1] : [.22, .12, 1]) : druh === 'stena' ? [.15, .05, 1] : druh === 'podlaha' ? [0, 1.1, 1] : [.5, .42, 1])).normalize();
  const vel = Math.max(r.x + r.z * .35, r.y + r.z * (druh === 'veci' ? .2 : .38)) * 1.06; nk.position.copy(c).addScaledVector(smer, vel / 2 / Math.tan(Math.PI / 18) + r.z * .3); nk.lookAt(c); nk.near = .05; nk.far = 60; nk.updateProjectionMatrix();
  nr.render(ns, nk); ns.remove(g); const u = nr.domElement.toDataURL('image/webp', .9); hotove.set(klic, u); return u;
}
export function nahled(img, klic, id, barvy, druh = 'veci') { if (hotove.has(klic)) { img.src = hotove.get(klic); return; } fronta.push([img, klic, id, barvy, druh]); }
export function tikNahledu() { for (let i = 0; i < 2 && fronta.length; i++) { const [img, k, id, b, d] = fronta.shift(); if (!img.isConnected) continue; if (!nr) pripravNahledy(); img.src = hotove.get(k) || vyfot(k, id, b, d); } }

/** Portrét postavy do karty zakázky */
export function portret(klic, postava) {
  if (hotove.has(klic)) return hotove.get(klic); if (!nr) pripravNahledy();
  const st = postava.stin.visible; postava.stin.visible = false; ns.add(postava.g); postava.g.rotation.y = .22; postava.g.updateMatrixWorld(true);
  nk.position.set(0, 1.28, 4.2); nk.lookAt(0, 1.12, 0); nk.fov = 13.5; nk.updateProjectionMatrix(); nr.setClearColor('#f9d9de', 1); nr.render(ns, nk); nr.setClearColor(0, 0); nk.fov = 20; nk.updateProjectionMatrix();
  ns.remove(postava.g); postava.stin.visible = st; const u = nr.domElement.toDataURL('image/webp', .9); hotove.set(klic, u); return u;
}

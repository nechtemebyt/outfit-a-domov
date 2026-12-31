// Vykreslování: renderer, světla, scény (studio, místa přehlídek, domov), publikum a náhledy věcí
import * as THREE from '../lib/three.module.min.js';
import { objekt, material, model, maModel, nacti, chtej } from './modely.js';
import { POKOJE } from './pokoje.js';
import { MISTA, STUDIA } from './prostredi.js';
import { vykresli, velikostEfektu, nalada } from './efekty.js';

export let renderer;
const pohled = () => ({ pos: new THREE.Vector3(0, 1, 5), look: new THREE.Vector3(0, .9, 0), fov: 34, dx: 0, dy: 0 }), cil = pohled(), ted = pohled();
export const kamera = new THREE.PerspectiveCamera(34, 1, .1, 90);
let W = 1, H = 1, kvalita = 'auto', cas = 0, pm; const C = c => new THREE.Color(c);

// ---------------------------------------------------------------- základ
function koule(horni, dolni, r = 45) {
  const g = new THREE.SphereGeometry(r, 32, 24), c = [], p = g.attributes.position, a = C(horni), b = C(dolni), t = C();
  for (let i = 0; i < p.count; i++) { const y = p.getY(i) / r; t.copy(b).lerp(a, Math.min(1, Math.max(0, y * 1.9 + .02))); c.push(t.r, t.g, t.b); }
  g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.BackSide, fog: false, depthWrite: false })); m.renderOrder = -9; return m;
}
const okoliSklad = new Map();
/** Odrazy a rozptýlené světlo z barev oblohy a velkých „softboxů“ */
function okoli(horni, dolni, tepla) {
  const k = horni + dolni + tepla; if (okoliSklad.has(k)) return okoliSklad.get(k); const s = new THREE.Scene(), sm = (a, b, t) => '#' + C(a).lerp(C(b), t).getHexString();
  s.add(koule(sm(horni, '#fffaf7', .72), sm(dolni, '#f3e2da', .72), 20)); const box = (x, y, z, w, h, i, col) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: C(col).multiplyScalar(i), side: THREE.DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); s.add(m); };
  box(-7, 8, 7, 8, 6, 3.4, tepla ? '#ffe6c6' : '#fff6ea'); box(9, 5, 3, 5, 7, 1.9, sm(horni, '#ffe3d6', .5)); box(0, 11, -3, 10, 6, 1.7, sm(horni, '#eef4ff', .5));
  const t = pm.fromScene(s, .03).texture; okoliSklad.set(k, t); return t;
}
export function start(platno) {
  renderer = new THREE.WebGLRenderer({ canvas: platno, antialias: true, powerPreference: 'high-performance' }); renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap; renderer.toneMapping = THREE.NeutralToneMapping; renderer.info.autoReset = false;
  pm = new THREE.PMREMGenerator(renderer); velikost(); addEventListener('resize', velikost);
}
export function velikost() {
  W = innerWidth; H = innerHeight; const strop = Math.sqrt((kvalita === 'nizka' ? 1.3e6 : 3.2e6) / (W * H)), dpr = Math.min(devicePixelRatio || 1, kvalita === 'nizka' ? 1.25 : 2, Math.max(.8, strop));
  renderer.setPixelRatio(dpr); renderer.setSize(W, H, false); if (kvalita !== 'nizka') { const v = renderer.getDrawingBufferSize(new THREE.Vector2()); velikostEfektu(v.x, v.y); }
}
const stinovka = l => { const n = kvalita === 'nizka' ? 1024 : 2048; if (l.shadow.mapSize.x !== n) { l.shadow.mapSize.set(n, n); l.shadow.map?.dispose(); l.shadow.map = null; } };
export function nastavKvalitu(k) { kvalita = k; for (const s of sklad.values()) s.traverse(o => { if (o.isDirectionalLight && o.castShadow) stinovka(o); }); velikost(); }
function zaklad(d, cilS, rozsah) {
  const s = new THREE.Scene(), nebe = d.nebe || [d.pozadi, d.pozadi]; s.environment = okoli(...nebe, d.tepla); s.environmentIntensity = d.okoli; s.background = C(nebe[1]); s.userData.d = d; s.userData.tik = [];
  const l = new THREE.DirectionalLight(d.slunce[0], d.slunce[1]); l.position.set(...d.slunce[2]); l.target.position.set(...cilS); l.position.add(l.target.position); s.add(l, l.target); l.castShadow = true; stinovka(l);
  const c = l.shadow.camera; c.left = c.bottom = -rozsah; c.right = c.top = rozsah; c.near = .5; c.far = 30; l.shadow.bias = -.0005; l.shadow.normalBias = .024; l.shadow.radius = 4; s.userData.slunce = l;
  const o = new THREE.DirectionalLight(nebe[0], d.slunce[1] * .32); o.position.set(3.5, 3.5, -5); s.add(o); // obrysové světlo zezadu
  for (const [b, i, x, y, z, dosah] of d.body || []) { const p = new THREE.PointLight(b, i, dosah, 1.7); p.position.set(x, y, z); s.add(p); }
  if (d.castice) castice(s, ...d.castice); return s;
}
// ---------------------------------------------------------------- částice: sníh, listí, okvětní plátky, jiskry…
const DRUHY = { snih: [.045, -.42, .25, ['#ffffff']], listi: [.10, -.36, .55, ['#e0803a', '#f0a93f', '#c94a3a', '#f2c14e']], platky: [.06, -.26, .45, ['#f8c9d2', '#fffaf5', '#f3a9ba']], konfety: [.05, -.40, .4, ['#ff5fa2', '#ffd27a', '#35d0ff', '#b48cff']], jiskry: [.035, .07, .25, ['#ffdf9a', '#fff0cc']], pyl: [.028, .05, .3, ['#fff7cf']], prach: [.020, .02, .16, ['#ffe6c0']] };
function castice(s, druh, n) {
  const [vel, vy, kym, bar] = DRUHY[druh], p = [], c = [], r = []; for (let i = 0; i < n; i++) { p.push((Math.random() - .5) * 11, Math.random() * 5, Math.random() * 10 - 5.5); const b = C(bar[i % bar.length]); c.push(b.r, b.g, b.b); r.push(Math.random()); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); g.setAttribute('nah', new THREE.Float32BufferAttribute(r, 1)); const ploche = ['listi', 'platky', 'konfety'].includes(druh), svit = ['jiskry', 'pyl', 'prach'].includes(druh);
  const m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: svit ? THREE.AdditiveBlending : THREE.NormalBlending, uniforms: { t: { value: 0 }, v: { value: new THREE.Vector3(vel, vy, kym) }, h: { value: 900 } },
    vertexShader: `attribute float nah; attribute vec3 color; uniform float t,h; uniform vec3 v; varying vec3 b; varying float r; varying float z;
      void main(){ vec3 p=position; p.y=mod(p.y+t*v.y*(.7+.6*nah),5.); p.x+=sin(t*(.5+nah)+nah*40.)*v.z; p.z+=cos(t*(.4+nah*.7)+nah*20.)*v.z*.6; b=color; r=nah*6.28+t*(1.+nah)*1.2; z=smoothstep(.0,.3,p.y)*smoothstep(5.,4.3,p.y)*(.6+.4*sin(t*2.*(1.+nah)+nah*50.)); vec4 q=modelViewMatrix*vec4(p,1.); gl_Position=projectionMatrix*q; gl_PointSize=min(60.,v.x*(.7+.6*nah)*h*projectionMatrix[1][1]/-q.z*.5); }`,
    fragmentShader: `varying vec3 b; varying float r; varying float z; void main(){ vec2 q=gl_PointCoord-.5; float a; ${ploche ? `q=mat2(cos(r),-sin(r),sin(r),cos(r))*q; q.y/=.35+.65*abs(sin(r*1.7)); ${druh === 'konfety' ? 'a=step(abs(q.x),.38)*step(abs(q.y),.26);' : 'a=1.-smoothstep(.36,.42,length(q*vec2(1.,1.7+q.x*1.4)));'} gl_FragColor=vec4(b*(.75+.35*sin(r*1.7)),a);` : `a=1.-smoothstep(.12,.5,length(q)); gl_FragColor=vec4(b*${svit ? '1.8' : '1.1'},a*${svit ? 'z' : '.95'});`} }` });
  const o = new THREE.Points(g, m); o.frustumCulled = false; o.renderOrder = 5; s.add(o); s.userData.tik.push(() => { m.uniforms.t.value = cas; m.uniforms.h.value = H * renderer.getPixelRatio(); });
}
function kuzely(s, bar) {
  const g = new THREE.ConeGeometry(.75, 5.2, 28, 1, true); g.translate(0, -2.6, 0);
  bar.forEach((b, i) => { const m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: { b: { value: C(b) } }, vertexShader: 'varying float y; varying vec3 n; varying vec3 v; void main(){ y=-position.y/5.2; vec4 q=modelViewMatrix*vec4(position,1.); n=normalMatrix*normal; v=-q.xyz; gl_Position=projectionMatrix*q; }', fragmentShader: 'uniform vec3 b; varying float y; varying vec3 n; varying vec3 v; void main(){ float f=abs(dot(normalize(n),normalize(v))); gl_FragColor=vec4(b*.85,pow(f,1.6)*(1.-y)*.5); }' });
    const o = new THREE.Mesh(g, m); o.position.set((i - (bar.length - 1) / 2) * (6.4 / bar.length), 4.0, -2.6); o.renderOrder = 6; s.add(o); s.userData.tik.push(() => { o.rotation.z = Math.sin(cas * .8 + i * 1.7) * .42; o.rotation.x = -.35 + Math.cos(cas * .6 + i) * .22; }); });
}
function mraky(s, n) {
  const c = document.createElement('canvas'); c.width = 256; c.height = 128; const x = c.getContext('2d'); for (const [a, b, r] of [[70, 80, 40], [115, 62, 52], [165, 72, 46], [200, 88, 30], [95, 90, 36], [145, 92, 40]]) { const g = x.createRadialGradient(a, b, 2, a, b, r); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(.6, 'rgba(255,255,255,.75)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 256, 128); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; for (let i = 0; i < n; i++) { const o = new THREE.Mesh(new THREE.PlaneGeometry(11, 5.5), new THREE.MeshBasicMaterial({ map: t, transparent: true, opacity: .8, fog: false, depthWrite: false })); const x0 = -24 + 48 * (i + .5) / n; o.position.set(x0, 7 + (i * 37 % 7), -36); o.scale.setScalar(.6 + (i * 53 % 10) / 12); o.renderOrder = -8; s.add(o); s.userData.tik.push(() => { o.position.x = ((x0 + 28 + cas * .18) % 56) - 28; }); }
}
function hvezdne(s) { const p = []; for (let i = 0; i < 420; i++) { const a = Math.random() * 6.28, b = Math.random() * 1.3 + .05; p.push(42 * Math.cos(a) * Math.cos(b), 42 * Math.sin(b), 42 * Math.sin(a) * Math.cos(b)); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); s.add(new THREE.Points(g, new THREE.PointsMaterial({ color: '#fff6e0', size: 2.2, sizeAttenuation: false, fog: false, transparent: true, opacity: .8 }))); }

// ---------------------------------------------------------------- publikum
const POC = 60, DR = 6; let lideGeo, lideMat;
const VYBER = m => m.k === 'hair' ? 2 : m.k === 'skin' || m.c === '#e9ae8a' ? 1 : m.c === '@main' ? 3 : m.c === '@second' ? 4 : 0;
function pripravLidi() {
  lideGeo = Array.from({ length: DR }, (_, d) => {
    const P = model('lide' + d).parts, n = P.reduce((a, p) => a + p.geo.attributes.position.count, 0), pos = new Float32Array(n * 3), nor = new Float32Array(n * 3), bar = new Float32Array(n * 4), idx = []; let o = 0;
    for (const p of P) { const a = p.geo.attributes, k = a.position.count, v = VYBER(p.m), c = C(p.m.c[0] === '@' ? '#ffd27a' : p.m.c), f = v === 2 ? C(p.m.c).g / C('#808080').g : 1; for (let i = 0; i < k; i++) { const q = o + i, ao = .45 + .55 * a.info.getX(i); pos.set([a.position.getX(i), a.position.getY(i), a.position.getZ(i)], q * 3); nor.set([a.normal.getX(i), a.normal.getY(i), a.normal.getZ(i)], q * 3); bar.set(v ? [f * ao, f * ao, f * ao, v] : [c.r * ao, c.g * ao, c.b * ao, 0], q * 4); } for (const i of p.geo.index.array) idx.push(i + o); o += k; }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.BufferAttribute(nor, 3)); g.setAttribute('bar', new THREE.BufferAttribute(bar, 4)); g.setIndex(idx); return g;
  });
  lideMat = new THREE.MeshStandardMaterial({ roughness: .75 }); lideMat.onBeforeCompile = s => { s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 bar; attribute vec3 b1,b2,b3,b4; varying vec3 vB;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvB=bar.a<.5?bar.rgb:bar.rgb*(bar.a<1.5?b1:bar.a<2.5?b2:bar.a<3.5?b3:b4);'); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vB;').replace('#include <color_fragment>', 'diffuseColor.rgb=vB;'); };
}
function lide(s) {
  if (!lideGeo) pripravLidi(); const g = new THREE.Group(), L = []; let k = 7 + sklad.size * 1313; const n = () => (k = (k * 16807) % 2147483647) / 2147483647, z = a => C(a[Math.floor(n() * a.length)]);
  const pl = ['#f8d4bd', '#f3c2a2', '#e3a881', '#c4855c', '#a06a48', '#7a4c34'], vb = ['#2c2026', '#4a3040', '#7d4a30', '#b8793f', '#e2ad62', '#c4552f', '#e58fa8'], sb = ['#f59bb0', '#ffd27a', '#8fd0c4', '#b9a5e8', '#4f7fc0', '#d4557a', '#fff3e2', '#6f9f7a', '#e58a5a', '#3a4a78'];
  // rozestavení: nejdřív první řady u mola, pak dál
  const M = []; for (let r = 0; r < 4; r++) for (let j = 0; j < 8; j++) for (const x of [-1, 1]) M.push([r * 3 + Math.abs(j - 3) * .8 + n() * 2, x * (1.66 + r * .54 + n() * .14), 3.7 - j * .58 - (r % 2) * .27 + n() * .12]); M.sort((a, b) => a[0] - b[0]);
  M.slice(0, POC).forEach((q, i) => L.push({ x: q[1], z: q[2], v: .90 + n() * .14, f: n() * 6.28, r: -Math.sign(q[1]) * (1.05 + n() * .5), nad: n(), d: i % DR, i: Math.floor(i / DR) }));
  const nd = POC / DR, I = lideGeo.map(G => { const h = G.clone(); for (const [k2, a] of [['b1', pl], ['b2', vb], ['b3', sb], ['b4', sb]]) { const f = new Float32Array(nd * 3); for (let i = 0; i < nd; i++) z(a).toArray(f, i * 3); h.setAttribute(k2, new THREE.InstancedBufferAttribute(f, 3)); } const o = new THREE.InstancedMesh(h, lideMat, nd); o.frustumCulled = false; o.castShadow = o.receiveShadow = true; g.add(o); return o; }); s.add(g);
  const o = new THREE.Object3D(); s.userData.lide = { g, n: 0, nadseni: 0, rozestup: 0 }; const U = s.userData.lide;
  // blesky fotoaparátů
  const bl = Array.from({ length: 5 }, () => { const m = new THREE.Sprite(new THREE.SpriteMaterial({ map: zarTex(), color: C('#ffffff').multiplyScalar(1.5), blending: THREE.AdditiveBlending, transparent: true, depthWrite: false, opacity: 0 })); m.scale.setScalar(.24); m.renderOrder = 7; g.add(m); return m; });
  s.userData.tik.push(dt => {
    const N = Math.min(kvalita === 'nizka' ? 14 : POC, U.n); for (const [d, m] of I.entries()) m.count = Math.ceil(Math.max(0, N - d) / DR);
    for (let i = 0; i < N; i++) { const q = L[i], sk = Math.abs(Math.sin(cas * (3 + q.nad * 2.5) + q.f)) * .06 * U.nadseni * (q.nad > .3 ? 1 : .2); o.position.set(q.x + Math.sign(q.x) * U.rozestup, .01 + sk, q.z); o.rotation.set(0, q.r + Math.sin(cas * .7 + q.f) * .10, Math.sin(cas * 1.6 + q.f) * .025); o.scale.setScalar(q.v); o.updateMatrix(); I[q.d].setMatrixAt(q.i, o.matrix); }
    for (const m of I) m.instanceMatrix.needsUpdate = true;
    for (const b of bl) { b.material.opacity = Math.max(0, b.material.opacity - dt * 7); if (N && b.material.opacity <= 0 && Math.random() < dt * U.nadseni * .8) { const q = L[Math.floor(Math.random() * N)]; b.position.set(q.x + Math.sign(q.x) * U.rozestup - Math.sign(q.x) * .2, 1.2, q.z); b.material.opacity = 1; } }
  });
}
let zar; function zarTex() { if (!zar) { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'), g = x.createRadialGradient(32, 32, 0, 32, 32, 32); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(.2, 'rgba(255,255,255,.6)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 64, 64); zar = new THREE.CanvasTexture(c); } return zar; }

// ---------------------------------------------------------------- scény
const sklad = new Map(); export let aktivni = null;
function scena(k, f) { if (!sklad.has(k)) sklad.set(k, f()); aktivni = sklad.get(k); const d = aktivni.userData.d, U = nalada; U.uZar.value = d.zar ?? .38; U.uRoz.value = d.roz ?? .75; U.uOs.value.set(...(d.ostrost || [9.5, 17])); U.uTon.value.set(...(d.tepla ? [1.03, 1, .965] : [1, 1, 1])); return aktivni; }
export function studio(i) {
  return scena('studio' + i, () => { const d = { roz: .5, ostrost: [6.6, 10], ...STUDIA[i] }, s = zaklad(d, [0, .8, 0], 3.6); s.add(objekt(d.model, d.barvy)); s.userData.y = d.y; return s; });
}
export const nactiMisto = async t => { if (!maModel('lide0')) await nacti('../data/lide.js'); if (!maModel('misto_' + t)) await nacti(`../data/misto_${t}.js`); }, nactiStudio = async i => { const m = STUDIA[i].model; if (!maModel(m)) await nacti(`../data/${m}.js`); };
export function misto(t) {
  return scena('misto_' + t, () => {
    const d = MISTA[t], s = zaklad(d, [0, .3, .2], 6.4); s.add(koule(...d.nebe)); if (d.mlha) s.fog = new THREE.Fog(d.nebe[1], ...d.mlha); if (d.mraky) mraky(s, d.mraky); if (d.hvezdy) hvezdne(s); if (d.kuzely) kuzely(s, d.kuzely);
    s.add(objekt('misto_' + t, d.barvy)); lide(s);
    const rf = new THREE.SpotLight('#fff2de', d.reflektor ?? 26, 14, .20, .85, 1.2); rf.position.set(.8, 5.2, 7); s.add(rf, rf.target); s.userData.reflektor = rf; rf.target.position.set(0, .7, 1);
    if (d.disko) { const p = s.children.filter(o => o.isPointLight); s.userData.tik.push(() => p.forEach((o, i) => { o.intensity = d.body[i][1] * (.65 + .35 * Math.sin(cas * 5 + i * 2.6)); o.position.x = d.body[i][2] + Math.sin(cas * .9 + i) * 1.1; })); }
    const vys = [.42, .26, .15], x = [0, -1, 1], b = ['#ffd27a', '#8fd0c4', '#f59bb0'], g = new THREE.Group(); for (let i = 0; i < 3; i++) { const p = objekt('podium'); p.scale.y = vys[i]; p.position.set(x[i], .02, .1); g.add(p); const r = objekt('ring', { main: b[i] }); r.position.set(x[i], vys[i] - .07, .1); g.add(r); } g.visible = false; s.add(g); s.userData.podium = g; s.userData.mista = x.map((q, i) => [q, vys[i] + .02, .1]);
    return s;
  });
}
const DOMOV = { nebe: ['#8cc8f0', '#e6f4f6'], slunce: ['#ffe2b6', 3.9, [2.4, 4.9, -7.3]], okoli: .84, mraky: 5, zar: .42, roz: 0, castice: ['prach', 40] };
export const domov = () => scena('domov', () => {
  const s = zaklad(DOMOV, [.1, .2, -.2], 4.6); s.add(koule(...DOMOV.nebe)); const l = new THREE.DirectionalLight('#ffeade', .75); l.position.set(1.5, 3, 5); s.add(l); 
  for (const [i, x, z, m] of [[0, .4, -5.4, 1.7], [1, 2.7, -5.9, 1.7], [0, 4.2, -4.6, 1.5], [1, -5.2, -.3, 1.6], [0, -5.4, 1.3, 1.5]]) { const t = objekt('tree' + i, {}, false); t.position.set(x, -.5, z); t.scale.setScalar(m); s.add(t); }
  const tr = new THREE.Mesh(new THREE.CircleGeometry(30, 32), new THREE.MeshStandardMaterial({ color: '#b9dfa6', roughness: 1 })); tr.rotation.x = -Math.PI / 2; tr.position.y = -.12; s.add(tr); mraky(s, 5); s.userData.pokoj = new THREE.Group(); s.add(s.userData.pokoj); return s;
});
let stinTex;
/** Měkký stín pod objektem */
export function podstin(sx, sz, sila = .34) {
  if (!stinTex) { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'), g = x.createRadialGradient(64, 64, 6, 64, 64, 64); g.addColorStop(0, 'rgba(70,35,30,1)'); g.addColorStop(.55, 'rgba(70,35,30,.55)'); g.addColorStop(1, 'rgba(70,35,30,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); stinTex = new THREE.CanvasTexture(c); stinTex.colorSpace = THREE.SRGBColorSpace; }
  const o = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: stinTex, transparent: true, opacity: sila, depthWrite: false, toneMapped: false })); o.rotation.x = -Math.PI / 2; o.scale.set(sx, sz, 1); o.renderOrder = 2; return o;
}
/** Postaví pokoj podle uložených variant. nahled = {slot, varianta} */
export function postavPokoj(idPokoje, stav, nahled) {
  const s = domov(), P = POKOJE.find(p => p.id === idPokoje), g = s.userData.pokoj; g.clear();
  const v = id => { const i = nahled && nahled.slot === id ? nahled.varianta : stav[id]; return i === undefined ? null : P.sloty.find(q => q.id === id).varianty[i]; };
  const st = v('steny')?.steny || ['#cfc8bf', '#c0b7ac'], pd = v('podlaha')?.podlaha || '#a99a89'; g.add(objekt('shell', { wall: [st[0], 'omitka', '#' + C(st[0]).multiplyScalar(.93).getHexString()], wall2: st[1], floor: pd }));
  const slotG = {};
  for (const q of P.sloty) {
    if (!q.pos) continue; const w = v(q.id); let o = null; if (w) o = objekt(w.model, w.barvy); else if (q.krabice) { o = objekt('crate'); o.scale.setScalar(.8); }
    if (!o) continue; o.position.set(q.pos[0], q.y ?? .001, q.pos[1]); o.rotation.y = q.pos[2]; o.userData.slot = q.id;
    if (!q.y && !['koberec', 'zavesy'].includes(q.id)) { const b = new THREE.Box3(); for (const x of model(o.userData.id).parts) { x.geo.computeBoundingBox(); b.union(x.geo.boundingBox); } const r = b.getSize(new THREE.Vector3()), c = b.getCenter(new THREE.Vector3()), k = q.id === 'kytka' ? .7 : 1.3, st = podstin(r.x * k, r.z * k, .42); st.position.set(c.x, .024, c.z); o.add(st); }
    g.add(o); slotG[q.id] = o;
    if (w && q.id === 'lampa' || w && q.id === 'svetlo') { const l = new THREE.PointLight('#ffcf90', q.id === 'lampa' ? 1.6 : 2.2, 4, 1.8); l.position.set(q.pos[0], q.id === 'lampa' ? 1.35 : 2.0, q.pos[1]); g.add(l); }
  }
  s.userData.slotG = slotG; return slotG;
}
// ---------------------------------------------------------------- kamera a kreslení
export function kam(pos, look, fov, dx = 0, dy = 0, hned = false) { cil.pos.set(...pos); cil.look.set(...look); Object.assign(cil, { fov, dx, dy }); if (hned) { ted.pos.copy(cil.pos); ted.look.copy(cil.look); Object.assign(ted, { fov, dx, dy }); } }
export const odkud = (pos, look, fov) => { ted.pos.set(...pos); ted.look.set(...look); ted.fov = fov; };
export let tempo = 5; export const nastavTempo = t => { tempo = t; };
export function kresli(dt) {
  cas += dt; const f = 1 - Math.exp(-dt * tempo); ted.pos.lerp(cil.pos, f); ted.look.lerp(cil.look, f); for (const k of ['fov', 'dx', 'dy']) ted[k] += (cil[k] - ted[k]) * f;
  kamera.aspect = W / H; kamera.fov = ted.fov; kamera.position.copy(ted.pos); kamera.lookAt(ted.look); if (Math.abs(ted.dx) + Math.abs(ted.dy) > .5) kamera.setViewOffset(W, H, ted.dx, ted.dy, W, H); else kamera.clearViewOffset(); kamera.updateProjectionMatrix();
  if (!aktivni) return; for (const t of aktivni.userData.tik) t(dt); renderer.info.reset(); if (kvalita === 'nizka') { renderer.setRenderTarget(null); renderer.render(aktivni, kamera); } else vykresli(renderer, aktivni, kamera);
}
export function naObrazovku(b) { const v = new THREE.Vector3(...b).project(kamera); return [(v.x + 1) / 2 * W, (1 - v.y) / 2 * H, v.z < 1]; }
export const rozmer = () => [W, H];
const paprsek = new THREE.Raycaster();
export function trefa(x, y, objekty) { paprsek.setFromCamera(new THREE.Vector2(x / W * 2 - 1, 1 - y / H * 2), kamera); for (const h of paprsek.intersectObjects(objekty, true)) { let o = h.object; while (o && !o.userData.slot) o = o.parent; if (o) return o.userData.slot; } return null; }

// ---------------------------------------------------------------- náhledy věcí
let nr, ns, nk; const hotove = new Map(); let fronta = [];
function pripravNahledy() {
  nr = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true }); nr.setPixelRatio(1); nr.setSize(256, 256, false); nr.toneMapping = THREE.NeutralToneMapping; nr.setClearColor(0, 0); const p = new THREE.PMREMGenerator(nr), sc = new THREE.Scene(); sc.add(koule('#ffffff', '#e8d2c8', 20)); const m = new THREE.Mesh(new THREE.PlaneGeometry(8, 6), new THREE.MeshBasicMaterial({ color: C('#ffffff').multiplyScalar(3.5), side: THREE.DoubleSide })); m.position.set(-6, 8, 7); m.lookAt(0, 0, 0); sc.add(m);
  ns = new THREE.Scene(); ns.environment = p.fromScene(sc, .03).texture; ns.environmentIntensity = .8; const l = new THREE.DirectionalLight('#fff0dc', 2.2); l.position.set(-1.6, 2.2, 2.4); ns.add(l); const z = new THREE.DirectionalLight('#ffd9e4', 1.2); z.position.set(2, 1, -2); ns.add(z); nk = new THREE.PerspectiveCamera(20, 1, .1, 60);
}
const KRK = new Set(['necklace', 'pearls', 'choker', 'statement', 'bowtie', 'medal', 'neckerchief']);
function vyfot(klic, id, barvy, druh) {
  const g = new THREE.Group(), b = new THREE.Box3(); for (const p of model(id).parts) { const o = new THREE.Mesh(p.geo, material(p.m, barvy, { nahled: 1, skin: druh === 'veci' })); if (p.m.k === 'tulle') o.renderOrder = 1; g.add(o); p.geo.computeBoundingBox(); b.union(p.geo.boundingBox); }
  if (/^(ear|hoops)/.test(id)) b.min.x = b.max.x - .05; if (/^(gloves|mittens|bracelets)/.test(id)) b.min.x = b.max.x * .3;
  ns.add(g); const c = b.getCenter(new THREE.Vector3()), r = b.getSize(new THREE.Vector3()), smer = new THREE.Vector3(...(druh === 'veci' ? (r.y < .28 && !KRK.has(id) ? [.5, .5, 1] : [.25, .12, 1]) : druh === 'stena' ? [.15, .05, 1] : druh === 'podlaha' ? [0, 1.1, 1] : [.5, .42, 1])).normalize();
  const vel = Math.max(r.x + r.z * .35, r.y + r.z * (druh === 'veci' ? .2 : .38)) * 1.06; nk.position.copy(c).addScaledVector(smer, vel / 2 / Math.tan(Math.PI / 18) + r.z * .3); nk.lookAt(c); nk.near = .05; nk.far = 60; nk.updateProjectionMatrix();
  nr.render(ns, nk); ns.remove(g); const u = nr.domElement.toDataURL('image/webp', .9); hotove.set(klic, u); if (hotove.size > 1500) hotove.delete(hotove.keys().next().value); if (druh === 'veci') for (const p of model(id).parts) p.geo.dispose(); return u;
}
export function nahled(img, klic, id, barvy, druh = 'veci') { if (hotove.has(klic)) { img.src = hotove.get(klic); return; } fronta.push([img, klic, id, barvy, druh]); }
export function tikNahledu() { const t = performance.now(), dal = []; while (fronta.length && performance.now() - t < 7) { const q = fronta.shift(), [img, k, id, b, d] = q; if (!img.isConnected) continue; if (!maModel(id)) { if (!q.ceka) { q.ceka = 1; chtej(id)?.catch(() => { q.ceka = 0; }); } dal.push(q); continue; } if (!nr) pripravNahledy(); img.src = hotove.get(k) || vyfot(k, id, b, d); } fronta.push(...dal); }
/** Portrét postavy do karty zakázky */
export function portret(klic, postava, barva = '#f9d9de') {
  if (hotove.has(klic)) return hotove.get(klic); if (!nr) pripravNahledy(); const st = postava.stin.visible; postava.stin.visible = false; ns.add(postava.g); postava.g.rotation.y = .22; postava.g.updateMatrixWorld(true);
  nk.position.set(0, 1.28, 4.2); nk.lookAt(0, 1.12, 0); nk.fov = 13.5; nk.updateProjectionMatrix(); nr.setClearColor(barva, 1); nr.render(ns, nk); nr.setClearColor(0, 0); nk.fov = 20; nk.updateProjectionMatrix();
  ns.remove(postava.g); postava.stin.visible = st; const u = nr.domElement.toDataURL('image/webp', .9); hotove.set(klic, u); return u;
}

// Načítání 3D modelů a materiály
import * as THREE from '../lib/three.module.min.js';

const sklad = {}; // id modelu -> { parts:[{geo, m}], meta }

async function rozbal(b64) {
  const bin = atob(b64), u = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) u[i] = bin.charCodeAt(i);
  const s = new Blob([u]).stream().pipeThrough(new DecompressionStream('gzip'));
  return new Uint8Array(await new Response(s).arrayBuffer());
}
// rozdílové kódování: zvlášť dolní a horní bajty
function d16(b, o, n, r) {
  const v = new Uint16Array(n * r);
  for (let k = 0; k < r; k++) {
    let a = 0; const lo = o + k * n * 2, hi = lo + n;
    for (let i = 0; i < n; i++) { a = (a + b[lo + i] + (b[hi + i] << 8)) & 65535; v[k * n + i] = a; }
  }
  return v;
}
function d8(b, o, n, r, T) {
  const v = new T(n * r);
  for (let k = 0; k < r; k++) { let a = 0; for (let i = 0; i < n; i++) { a = (a + b[o + k * n + i]) & 255; v[i * r + k] = a; } }
  return v;
}
export async function nacti(soubor, hlas) {
  const { manifest, data } = await import(soubor);
  const b = await rozbal(data);
  let i = 0;
  for (const id in manifest) {
    const M = manifest[id], parts = [];
    for (const e of M.parts) {
      const n = e.n, q = d16(b, e.p, n, 3), pos = new Float32Array(n * 3), g = new THREE.BufferGeometry();
      for (let j = 0; j < n; j++) for (let k = 0; k < 3; k++) pos[j * 3 + k] = e.lo[k] + q[k * n + j] * e.sp;
      g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
      g.setAttribute('normal', new THREE.BufferAttribute(d8(b, e.nr, n, 3, Int8Array), 3, true));
      const ao = d8(b, e.a, n, 1, Uint8Array), info = new Uint8Array(n * 2);
      for (let j = 0; j < n; j++) { info[j * 2] = ao[j]; info[j * 2 + 1] = e.b === undefined ? 0 : b[e.b + j]; }
      g.setAttribute('info', new THREE.BufferAttribute(info, 2, true));
      if (e.si !== undefined) {
        g.setAttribute('skinIndex', new THREE.BufferAttribute(d8(b, e.si, n, 4, Uint8Array), 4));
        const w = d8(b, e.sw, n, 4, Uint8Array), f = new Float32Array(n * 4);
        for (let j = 0; j < n; j++) { const s = w[j * 4] + w[j * 4 + 1] + w[j * 4 + 2] + w[j * 4 + 3] || 1; for (let k = 0; k < 4; k++) f[j * 4 + k] = w[j * 4 + k] / s; }
        g.setAttribute('skinWeight', new THREE.BufferAttribute(f, 4));
      }
      const idx = d16(b, e.i, e.t, 1);
      g.setIndex(new THREE.BufferAttribute(idx, 1));
      const p = { geo: g, m: e.m };
      if (e.fm !== undefined) p.fm = new Uint32Array(b.slice(e.fm, e.fm + e.t / 3 * 4).buffer);
      parts.push(p);
    }
    sklad[id] = { parts, meta: M };
    if (++i % 6 === 0) { hlas?.(i / Object.keys(manifest).length); await new Promise(r => setTimeout(r)); }
  }
}
export const model = id => { if (!sklad[id]) throw new Error('Chybí model ' + id); return sklad[id]; };

// ---------------------------------------------------------------- materiály
const VZORY = { none: 0, pruhy: 1, puntiky: 2, karo: 3, prkna: 4, svisle: 5, kytky: 6, srdce: 7 };
const cache = new Map();
const L = c => new THREE.Color(c);
const NOS = '#e9a17b'; // barva nosu v modelu, přebarvuje se podle pleti

export function material(m, barvy = {}, volby = {}) {
  let c = m.c, vz = 'none', c2 = '#ffffff', mer = 1;
  if (c && c[0] === '@') {
    let v = barvy[c.slice(1)] ?? ({ wood: '#d3a26c', second: '#fff6ea', accent: '#ffd27a' })[c.slice(1)] ?? '#cccccc';
    if (Array.isArray(v)) { vz = v[1]; c2 = v[2]; mer = v[3] || 1; v = v[0]; }
    c = v;
  }
  if (m.k === 'planks') { vz = 'prkna'; c2 = L(c).multiplyScalar(.86).getStyle(); }
  const klic = [c, m.k, m.r, m.m, m.e, vz, c2, mer, volby.kuze, volby.vlasy, volby.skin, volby.nahled].join('|');
  if (cache.has(klic) && !volby.vlastni) return cache.get(klic);
  let col = L(c);
  if (volby.kuze && (m.k === 'skin' || m.c === '#e9ae8a')) col = L(volby.kuze);
  if (volby.kuze && m.c === NOS) { col = L(volby.kuze); col.r *= 1; col.g *= .84; col.b *= .78; }
  if (volby.vlasy && m.k === 'hair') { const f = L(m.c).g / L('#808080').g; col = L(volby.vlasy).multiplyScalar(f); }
  const kov = m.m > 0;
  const mat = new THREE.MeshStandardMaterial({
    color: col, roughness: m.k === 'satin' ? .34 : m.k === 'hair' ? .46 : m.k === 'skin' ? .55 : (m.k === 'fabric' || m.k === 'knit') ? .92 : Math.max(.12, m.r ?? .6),
    metalness: kov ? (m.r < .2 ? .9 : .55) : 0, side: volby.skin && !volby.vlastni ? THREE.DoubleSide : THREE.FrontSide,
    emissive: m.e ? L(c) : new THREE.Color(0), emissiveIntensity: m.e ? Math.min(1.4, m.e) : 0,
  });
  const U = { cut: { value: -99 }, shr: { value: 0 } };
  mat.userData.U = U;
  const typ = VZORY[vz], latka = m.k === 'fabric' || m.k === 'knit' || m.k === 'hair', kuze = m.k === 'skin' || (volby.kuze && m.c === '#e9ae8a'), plete = m.k === 'knit';
  mat.onBeforeCompile = s => {
    s.uniforms.uCut = U.cut; s.uniforms.uShr = U.shr; s.uniforms.uC2 = { value: L(c2) }; s.uniforms.uMer = { value: mer };
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec2 info; varying vec2 vInfo; varying vec3 vP; uniform float uShr;')
      .replace('#include <begin_vertex>', 'vec3 transformed = position - normal*uShr*smoothstep(.40,.52,position.y); vInfo = info; vP = position;');
    let f = '';
    if (typ === 1) f = 'float t=smoothstep(.46,.5,abs(fract(vP.y*uMer*22.)-.5)*1.0+.24); diffuseColor.rgb=mix(diffuseColor.rgb,uC2,t);';
    if (typ === 5) f = 'float t=step(.5,fract((abs(vNl.x)>.7?vP.z:vP.x)*uMer*9.)); diffuseColor.rgb=mix(diffuseColor.rgb,uC2,t);';
    if (typ === 2 || typ === 6 || typ === 7) f = `vec2 q=vec2(abs(vNl.x)>.75?vP.z:vP.x,vP.y)*uMer*21.; q.x+=.5*step(1.,mod(q.y,2.)); vec2 g=fract(q)-.5;`
      + (typ === 2 ? 'float t=1.-smoothstep(.20,.25,length(g));' : typ === 6 ? 'float a=atan(g.y,g.x); float t=1.-smoothstep(.02,.06,length(g)-.20-.09*cos(a*5.)); t*=smoothstep(.06,.09,length(g));'
        : 'vec2 h=g*2.6; h.y+=.15; float k=length(vec2(h.x,h.y-.62*sqrt(abs(h.x)))); float t=1.-smoothstep(.52,.6,k);') + ' diffuseColor.rgb=mix(diffuseColor.rgb,uC2,t);';
    if (typ === 3) f = 'float u=fract(atan(vP.x,vP.z+.02)*2.55*uMer), v=fract(vP.y*16.*uMer); float t=.5*(step(u,.45)+step(v,.45)); float l=max(step(abs(u-.72),.03),step(abs(v-.72),.03)); diffuseColor.rgb=mix(diffuseColor.rgb,uC2,t*.9); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.95,.86,.7),l*.55);';
    if (typ === 4) f = 'vec2 q=vec2(vP.x/1.5,-vP.z/.16); float r=floor(q.y); q.x+=fract(sin(r*12.98)*43758.5); float i=floor(q.x); float h=fract(sin(dot(vec2(r,i),vec2(12.9,78.2)))*43758.5); vec2 g=fract(q); float w=fwidth(q.y)*1.2; float e=max(1.-smoothstep(.0,.03+w,g.y),1.-smoothstep(.0,.004+fwidth(q.x),g.x)); float z=sin(vP.x*9.+h*40.+sin(-vP.z*60.+h*9.)*.8)*.5+.5; diffuseColor.rgb=mix(diffuseColor.rgb,uC2,h*.9+z*.12); diffuseColor.rgb*=1.-.28*e*(1.-smoothstep(.2,.9,w));';
    if (plete) f += 'float zz=sin((abs(vNl.x)>.75?vP.z:vP.x)*420.); diffuseColor.rgb*=.96+.05*zz*(1.-smoothstep(.3,1.2,fwidth(vP.x)*420.));';
    s.vertexShader = s.vertexShader.replace('varying vec2 vInfo;', 'varying vec2 vInfo; varying vec3 vNl;').replace('vInfo = info;', 'vInfo = info; vNl = normal;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec2 vInfo; varying vec3 vP; varying vec3 vNl; uniform float uCut,uMer; uniform vec3 uC2;')
      .replace('#include <color_fragment>', `#include <color_fragment>\nif(vP.y<uCut) discard;\n${f}\n${kuze ? 'diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*vec3(1.12,.62,.62),min(1.,vInfo.y*1.7));' : ''}`)
      .replace('#include <aomap_fragment>', `float ao=vInfo.x; ao=mix(.32,1.,ao*ao*(3.-2.*ao));
        reflectedLight.indirectDiffuse*=ao; reflectedLight.indirectSpecular*=ao*ao; reflectedLight.directDiffuse*=mix(.72,1.,ao);
        ${kuze ? 'reflectedLight.indirectDiffuse+=diffuseColor.rgb*vec3(.10,.035,.02);' : ''}
        ${latka ? 'float fr=pow(1.-saturate(dot(normalize(vViewPosition),normal)),3.); reflectedLight.indirectDiffuse+=(diffuseColor.rgb*.5+.06)*fr*.55*ao;' : ''}`);
  };
  mat.customProgramCacheKey = () => [typ, latka, kuze, plete].join();
  if (!volby.vlastni) cache.set(klic, mat);
  return mat;
}

/** Statický objekt (nábytek, dekorace) */
export function objekt(id, barvy, stin = true) {
  const g = new THREE.Group();
  for (const p of model(id).parts) {
    const o = new THREE.Mesh(p.geo, material(p.m, barvy));
    o.castShadow = stin && !p.m.e; o.receiveShadow = true; g.add(o);
  }
  g.userData.id = id;
  return g;
}

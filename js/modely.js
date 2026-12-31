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
      { const N = g.attributes.normal.array; for (let j = 0; j < n; j++) if (!N[j * 3] && !N[j * 3 + 1] && !N[j * 3 + 2]) N[j * 3 + 1] = 100; }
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
export const maModel = id => !!sklad[id];
const cekaji = new Map();
/** Dotáhne střih oblečení (každý má svůj soubor). Opakovaná volání sdílí jedno stahování. */
export function chtej(id) {
  if (sklad[id]) return null; if (!cekaji.has(id)) cekaji.set(id, (async () => { for (let k = 0; ; k++) { try { return await nacti(`../data/obleceni/${id}.js${k ? '?' + k : ''}`); } catch (e) { if (k > 2) { cekaji.delete(id); throw e; } await new Promise(r => setTimeout(r, 900 * (k + 1))); } } })());
  return cekaji.get(id);
}
export const model = id => { if (!sklad[id]) throw new Error('Chybí model ' + id); return sklad[id]; };

// ---------------------------------------------------------------- materiály
const VZORY = { none: 0, pruhy: 1, puntiky: 2, karo: 3, prkna: 4, svisle: 5, kytky: 6, srdce: 7, hvezdy: 8, leo: 9, gingham: 10, ombre: 11, vlocky: 12, dlazba: 13, parkety: 14, trava: 15, cihly: 16, omitka: 17 };
const LATKY = { fabric: 1, knit: 2, denim: 3, fur: 4, sequin: 5, velvet: 6, tulle: 7, puffer: 8, satin: 9, hair: 10, skin: 11, stocking: 12 };
const cache = new Map();
const L = c => new THREE.Color(c);
const NOS = '#e9a17b'; // barva nosu v modelu, přebarvuje se podle pleti

const VZOR_GLSL = {
  1: 'float t=smoothstep(.70,.74,abs(fract(vP.y*uMer*22.)-.5)+.24); diffuseColor.rgb=mix(diffuseColor.rgb,uC2,t);',
  2: 'vec2 g=mriz(21.); float t=1.-smoothstep(.20,.25,length(g)); diffuseColor.rgb=mix(diffuseColor.rgb,uC2,t);',
  3: 'float u=fract(atan(vP.x,vP.z+.02)*2.55*uMer), v=fract(vP.y*16.*uMer); float t=.5*(step(u,.45)+step(v,.45)); float l=max(step(abs(u-.72),.03),step(abs(v-.72),.03)); diffuseColor.rgb=mix(diffuseColor.rgb,uC2,t*.9); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.95,.86,.7),l*.55);',
  4: 'vec2 q=vec2(vP.x/1.5,-vP.z/.16); float r=floor(q.y); q.x+=fract(sin(r*12.98)*43758.5); float i=floor(q.x); float h=fract(sin(dot(vec2(r,i),vec2(12.9,78.2)))*43758.5); vec2 g=fract(q); float w=fwidth(q.y)*1.2; float e=max(1.-smoothstep(.0,.03+w,g.y),1.-smoothstep(.0,.004+fwidth(q.x),g.x)); float z=sin(vP.x*9.+h*40.+sin(-vP.z*60.+h*9.)*.8)*.5+.5; float z2=sum2(vec2(vP.x*5.+h*30.,vP.z*70.)); diffuseColor.rgb=mix(diffuseColor.rgb,uC2,h*.95+z*.12); diffuseColor.rgb*=.92+.14*z2; diffuseColor.rgb*=1.-.34*e*(1.-smoothstep(.2,.9,w)); lesk=.18*(h-.5);',
  5: 'float t=step(.5,fract((abs(vNl.x)>.7?vP.z:vP.x)*uMer*9.)); diffuseColor.rgb=mix(diffuseColor.rgb,uC2,t);',
  6: 'vec2 g=mriz(15.); float a=atan(g.y,g.x); float r=length(g); float t=1.-smoothstep(.02,.05,r-.22-.10*cos(a*5.)); float s=1.-smoothstep(.07,.10,r); diffuseColor.rgb=mix(diffuseColor.rgb,uC2,t); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(1.,.78,.25),s); vec2 l=fract(mrizka*1.+vec2(.5,.0))-.5; float k=1.-smoothstep(.02,.05,length(l*vec2(1.,2.6))-.13); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.42,.68,.42),k*(1.-t)*.85);',
  7: 'vec2 h=mriz(17.)*2.6; h.y+=.15; float k=length(vec2(h.x,h.y-.62*sqrt(abs(h.x)))); diffuseColor.rgb=mix(diffuseColor.rgb,uC2,1.-smoothstep(.62,.7,k));',
  8: 'vec2 g=mriz(15.); float a=atan(g.x,g.y); float r=length(g)*(1.35+.55*cos(a*5.+3.1416)); diffuseColor.rgb=mix(diffuseColor.rgb,uC2,1.-smoothstep(.26,.31,r));',
  9: 'vec2 q=plocha()*uMer*30.; vec2 c=floor(q); float m1=9.; vec2 b=vec2(0.); for(int y=-1;y<2;y++)for(int x=-1;x<2;x++){vec2 o=c+vec2(x,y); vec2 r=o+.5+.42*(vec2(nah(o),nah(o+7.))-.5)*2.; float d=length((q-r)*vec2(1.,1.25)); if(d<m1){m1=d;b=o;}} float w=.30+.14*nah(b); float an=nah(b+3.); vec2 dd=q-b-.5; float ot=smoothstep(.12,.2,abs(fract(atan(dd.y,dd.x)/6.283+an)-.5)); diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*.62,1.-smoothstep(w-.12,w-.08,m1)); diffuseColor.rgb=mix(diffuseColor.rgb,uC2,smoothstep(w-.14,w-.08,m1)*(1.-smoothstep(w,w+.06,m1))*ot);',
  10: 'float u=step(.5,fract(atan(vP.x,vP.z+.02)*5.1*uMer)), v=step(.5,fract(vP.y*26.*uMer)); diffuseColor.rgb=mix(diffuseColor.rgb,uC2,.5*(u+v));',
  11: 'diffuseColor.rgb=mix(uC2,diffuseColor.rgb,smoothstep(.12,.85,vP.y));',
  12: 'float yy=vP.y*uMer*9.; float r=floor(yy); vec2 g=vec2(fract((abs(vNl.x)>.75?vP.z:vP.x)*uMer*13.+.5*mod(r,2.)),fract(yy))-.5; float a=atan(g.y,g.x),d=length(g); float t=(1.-smoothstep(.0,.05,abs(sin(a*3.))*d-.015))*(1.-smoothstep(.32,.36,d)); float z=1.-smoothstep(.02,.05,abs(fract(yy+.5)-.5-.10*abs(fract(vP.x*26.)-.5))); diffuseColor.rgb=mix(diffuseColor.rgb,uC2,max(t*step(.5,mod(r,2.)),z*.9));',
  13: 'vec2 q=vP.xz*uMer*1.6; vec2 c=floor(q); vec2 g=fract(q); float h=nah(c); float w=fwidth(q.x)+fwidth(q.y); float e=max(1.-smoothstep(.0,.022+w,min(g.x,g.y)),0.); diffuseColor.rgb=mix(diffuseColor.rgb,uC2,mod(c.x+c.y,2.)); diffuseColor.rgb*=.95+.07*h; float zi=sum2(q*2.3+sum2(q*1.1)*3.); diffuseColor.rgb*=1.-.10*smoothstep(.55,.62,zi)*(1.-smoothstep(.62,.72,zi)); diffuseColor.rgb*=1.-.25*e*(1.-smoothstep(.2,.8,w)); lesk=-.12;',
  14: 'vec2 q=vP.xz*uMer*2.2; vec2 c=floor(q); vec2 g=fract(q); if(mod(c.x+c.y,2.)>.5) g=g.yx; float s=floor(g.x*4.); float h=nah(c*3.1+s); float e=1.-smoothstep(.0,.05+fwidth(q.x)*3.,fract(g.x*4.)); diffuseColor.rgb=mix(diffuseColor.rgb,uC2,h); diffuseColor.rgb*=.93+.12*sum2(vec2(g.x*9.,g.y*1.5)*4.+h*20.); diffuseColor.rgb*=1.-.22*e*(1.-smoothstep(.2,.6,fwidth(q.x)*4.)); lesk=-.10;',
  15: 'float n=sum2(vP.xz*1.3)*.6+sum2(vP.xz*6.)*.4; float j=sum2(vec2(vP.x*70.,vP.z*24.)); diffuseColor.rgb=mix(diffuseColor.rgb,uC2,smoothstep(.3,.75,n)); diffuseColor.rgb*=.86+.26*j;',
  16: 'vec2 q=vec2(abs(vNl.x)>.6?vP.z:vP.x,vP.y)*uMer*vec2(4.,10.); float r=floor(q.y); q.x+=.5*mod(r,2.); vec2 g=fract(q); float h=nah(vec2(floor(q.x),r)); float e=max(1.-smoothstep(.02,.06,min(g.x,1.-g.x)),1.-smoothstep(.05,.13,min(g.y,1.-g.y))); diffuseColor.rgb*=.84+.28*h; diffuseColor.rgb=mix(diffuseColor.rgb,uC2,e);',
  17: 'vec2 q=vec2(vP.x+vP.y*.31,vP.z*1.03+vP.y); float n=sum2(q*2.2)*.5+sum2(q*11.)*.5; diffuseColor.rgb=mix(diffuseColor.rgb,uC2,smoothstep(.35,.75,n)*.55);',
};
const POMOC = `
float nah(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float sum2(vec2 p){vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(nah(i),nah(i+vec2(1,0)),f.x),mix(nah(i+vec2(0,1)),nah(i+vec2(1,1)),f.x),f.y);}
vec2 plocha(){return vec2(abs(vNl.x)>.75?vP.z:vP.x,abs(vNl.y)>.8?vP.z:vP.y);}
vec2 mrizka; vec2 mriz(float s){vec2 q=plocha()*uMer*s; q.x+=.5*step(1.,mod(q.y,2.)); mrizka=q; return fract(q)-.5;}`;
// výška povrchu látky (pro drobný reliéf)
const VYSKA = {
  1: 'sin(p.x*1150.)*.5+sin(p.y*1150.)*.5', 2: 'abs(sin(p.x*310.))*1.6+sin(p.y*520.+3.1*step(0.,sin(p.x*310.)))*.7', 3: 'sin((p.x+p.y)*900.)*.9+sin(p.x*300.)*.2',
  4: 'sum2(p*vec2(230.,120.))*3.+sum2(p*vec2(520.,300.))*1.6', 6: 'sum2(p*600.)*.7', 8: 'smoothstep(0.,1.,abs(sin(p.y*47.)))*9.+sum2(p*vec2(70.,30.))*2.2', 9: 'sum2(p*vec2(26.,9.))*1.4',
};
const SILA = { 1: .00022, 2: .00085, 3: .00035, 4: .0011, 6: .0004, 8: .0013, 9: .0011 };

export function material(m, barvy = {}, volby = {}) {
  let c = m.c, vz = 'none', c2 = '#ffffff', mer = 1;
  if (c && c[0] === '@') {
    let v = barvy[c.slice(1)] ?? ({ wood: '#d3a26c', second: '#fff6ea', accent: '#ffd27a' })[c.slice(1)] ?? '#cccccc';
    if (Array.isArray(v)) { vz = v[1]; c2 = v[2] || '#ffffff'; mer = v[3] || 1; v = v[0]; }
    c = v;
  }
  if (m.k === 'planks') { vz = vz === 'none' ? 'prkna' : vz; if (vz === 'prkna') c2 = '#' + L(c).multiplyScalar(.80).getHexString(); }
  const klic = [c, m.k, m.r, m.m, m.e, vz, c2, mer, volby.kuze, volby.vlasy, volby.skin, volby.nahled].join('|');
  if (cache.has(klic) && !volby.vlastni) return cache.get(klic);
  let col = L(c);
  const lt = LATKY[m.k] || 0, kuze = m.k === 'skin' || (volby.kuze && m.c === '#e9ae8a'), kov = m.m > 0;
  if (volby.kuze && (m.k === 'skin' || m.c === '#e9ae8a')) col = L(volby.kuze);
  if (volby.kuze && m.c === NOS) { col = L(volby.kuze); col.g *= .84; col.b *= .78; }
  if (volby.vlasy && m.k === 'hair') { const f = L(m.c).g / L('#808080').g; col = L(volby.vlasy).multiplyScalar(f); }
  const drs = { satin: .30, hair: .42, skin: .52, fabric: .88, knit: .95, denim: .85, fur: 1, velvet: .80, puffer: .36, tulle: .7, stocking: .6, sequin: .22 };
  const mat = new THREE.MeshStandardMaterial({
    color: col, roughness: drs[m.k] ?? Math.max(.08, m.r ?? .6), metalness: m.k === 'sequin' ? .62 : kov ? (m.r < .2 ? .9 : .72) : 0,
    side: volby.skin && !volby.vlastni ? THREE.DoubleSide : THREE.FrontSide,
    emissive: m.e ? L(c) : new THREE.Color(0), emissiveIntensity: m.e ? Math.min(2.2, m.e) * (volby.nahled ? .6 : 1) : 0,
  });
  if (m.k === 'tulle' || m.k === 'stocking' || m.k === 'cocka') { mat.transparent = true; mat.opacity = m.k === 'tulle' ? .46 : m.k === 'cocka' ? .80 : .72; mat.depthWrite = m.k !== 'tulle'; if (m.k === 'tulle') mat.side = THREE.DoubleSide; }
  const U = { cut: { value: -99 }, max: { value: 99 }, shr: { value: 0 }, bok: { value: 0 }, uz: { value: 1 }, ruk: { value: 9 }, pas: { value: .72 }, pred: { value: 0 }, dira: { value: new THREE.Vector2(9, -9) } };
  mat.userData.U = U;
  const typ = VZORY[vz], sat = volby.skin && !kuze && lt !== 10 && !kov;
  mat.onBeforeCompile = s => {
    Object.assign(s.uniforms, { uCut: U.cut, uMax: U.max, uShr: U.shr, uBok: U.bok, uUz: U.uz, uRuk: U.ruk, uPas: U.pas, uDira: U.dira, uPred: U.pred, uC2: { value: L(c2) }, uMer: { value: mer } });
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec2 info; varying vec2 vInfo; varying vec3 vP; varying vec3 vNl; varying float vRuka; uniform float uShr,uUz,uPas,uPred,uBok;')
      .replace('#include <begin_vertex>', `vec3 transformed = position - normal*uShr*smoothstep(.40,.52,position.y); transformed.z+=uPred; transformed.xz*=1.-uBok*smoothstep(.36,.50,position.y); vInfo = info; vP = position; vNl = normal; vRuka=0.;
        if(uUz<1.) transformed.xz*=mix(1.,uUz,smoothstep(uPas-.02,uPas-.16,position.y));
        #ifdef USE_SKINNING
        for(int i=0;i<4;i++){ float b=skinIndex[i]; if(b>3.5&&b<9.5) vRuka+=skinWeight[i]; }
        #endif`);
    if (lt === 7) s.vertexShader = s.vertexShader.replace('#include <project_vertex>', '#include <project_vertex>\n{ vec4 b=projectionMatrix*(mvPosition+vec4(0.,0.,.075,0.)); gl_Position.z=b.z/b.w*gl_Position.w; }');
    let v = '';
    if (VYSKA[lt]) v = `{ vec2 p=plocha(); float dal=1.-smoothstep(.0010,.0042,length(fwidth(p))); if(dal>0.){ float h=(${VYSKA[lt]})*${SILA[lt].toFixed(6)}*dal; vec3 dx=dFdx(-vViewPosition),dy=dFdy(-vViewPosition); vec3 r1=cross(dy,normal),r2=cross(normal,dx); float det=dot(dx,r1); vec3 gr=sign(det)*(dFdx(h)*r1+dFdy(h)*r2); vec3 nn=abs(det)*normal-gr; if(dot(nn,nn)>1e-20) normal=normalize(nn); } }`;
    if (lt === 5) v = '{ vec2 q=plocha()*150.; vec2 c=floor(q); vec3 rr=vec3(nah(c),nah(c+3.),nah(c+9.))-.5; normal=normalize(normal+rr*.75); }';
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nvarying vec2 vInfo; varying vec3 vP; varying vec3 vNl; varying float vRuka; uniform float uCut,uMax,uMer,uRuk; uniform vec2 uDira; uniform vec3 uC2; float lesk=0.;${POMOC}`)
      .replace('#include <color_fragment>', `#include <color_fragment>\nif(vP.y<uCut||vP.y>uMax||vRuka>uRuk||(vP.y>uDira.x&&vP.y<uDira.y&&vRuka<.25)) discard;\n{${VZOR_GLSL[typ] || ''}}\n
        ${kuze ? 'diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*vec3(1.12,.62,.62),min(1.,vInfo.y*1.7));' : ''}
        ${sat && [1, 3, 9, 6].includes(lt) ? `if(abs(vP.y-.72)>.032){ float d=1.-vInfo.y; vec2 p=plocha(); float w=fwidth(vInfo.y); float st=(1.-smoothstep(.03,.05+w,abs(d-.26)))*step(.38,fract((p.x+p.y)*95.)); diffuseColor.rgb*=1.-.16*(1.-smoothstep(.0,.22,d)); diffuseColor.rgb=mix(diffuseColor.rgb,${lt === 3 ? 'vec3(.93,.70,.36)' : 'diffuseColor.rgb*.66'},st*${lt === 3 ? '.45' : '.7'}*(1.-smoothstep(.04,.12,w))); }` : ''}
        ${sat && lt === 2 ? 'if(vInfo.y>.38){ float ze=sin(atan(vP.x-sign(vP.x)*(abs(vP.x)>.2?abs(vP.x):0.),vP.z)*90.+vP.x*260.); diffuseColor.rgb*=.90+.10*ze; }' : ''}
        ${lt === 2 ? '{ vec2 p=plocha(); float zz=abs(sin(p.x*310.)); diffuseColor.rgb*=mix(1.,.80+.26*zz,1.-smoothstep(.0016,.0050,fwidth(p.x))); }' : ''}
        ${lt === 3 ? '{ vec2 p=plocha(); diffuseColor.rgb*=.88+.22*sum2(p*vec2(26.,9.))+.08*sin((p.x+p.y)*900.)*(1.-smoothstep(.0008,.003,fwidth(p.x))); }' : ''}
        ${lt === 4 ? '{ vec2 p=plocha(); diffuseColor.rgb*=.78+.36*sum2(p*vec2(150.,60.)); }' : ''}
        ${lt === 6 ? '{ diffuseColor.rgb*=.86+.24*sum2(plocha()*vec2(18.,7.)); }' : ''}`)
      .replace('#include <opaque_fragment>', `if(!(outgoingLight.r>=0.&&outgoingLight.g>=0.&&outgoingLight.b>=0.)) outgoingLight=diffuseColor.rgb*.4; outgoingLight=min(outgoingLight,vec3(${m.e ? '9.' : kov || lt === 5 ? '3.2' : '1.6'})); #include <opaque_fragment>`.replace('; #include', ';\n#include'))
      .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nroughnessFactor=clamp(roughnessFactor+lesk,.05,1.);')
      .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n' + v)
      .replace('#include <aomap_fragment>', `float ao=vInfo.x; ao=mix(.24,1.,ao*ao*(3.-2.*ao));
        reflectedLight.indirectDiffuse*=ao; reflectedLight.indirectSpecular*=ao*ao; reflectedLight.directDiffuse*=mix(.66,1.,ao);
        ${kuze ? 'reflectedLight.indirectDiffuse+=diffuseColor.rgb*vec3(.13,.04,.025); { float fr=pow(1.-saturate(dot(normalize(vViewPosition),normal)),3.5); reflectedLight.indirectDiffuse+=vec3(1.,.62,.5)*fr*.12*ao; }' : ''}
        ${[1, 2, 3, 4, 6, 10].includes(lt) ? `{ float fr=pow(1.-saturate(dot(normalize(vViewPosition),normal)),${lt === 6 ? '2.2' : '3.'}); reflectedLight.indirectDiffuse+=(diffuseColor.rgb*.6+.05)*fr*${lt === 6 ? '1.25' : lt === 4 ? '.95' : '.5'}*ao; }` : ''}`);
  };
  mat.customProgramCacheKey = () => [typ, lt, kuze, sat].join();
  if (!volby.vlastni) cache.set(klic, mat);
  return mat;
}

/** Statický objekt (nábytek, dekorace) */
export function objekt(id, barvy, stin = true) {
  const g = new THREE.Group();
  for (const p of model(id).parts) {
    const o = new THREE.Mesh(p.geo, material(p.m, barvy));
    o.castShadow = stin && !(p.m.e > .3) && p.m.k !== 'tulle'; o.receiveShadow = true; g.add(o);
  }
  g.userData.id = id;
  return g;
}

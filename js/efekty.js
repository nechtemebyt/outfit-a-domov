// Dodatečné efekty obrazu: kontaktní stíny (AO), záře, jemné rozostření pozadí a barevné ladění
import * as THREE from '../lib/three.module.min.js';

const VS = 'varying vec2 u; void main(){ u=uv; gl_Position=vec4(position.xy,0.,1.); }';
const tri = new THREE.BufferGeometry(); tri.setAttribute('position', new THREE.Float32BufferAttribute([-1, -1, 0, 3, -1, 0, -1, 3, 0], 3)); tri.setAttribute('uv', new THREE.Float32BufferAttribute([0, 0, 2, 0, 0, 2], 2));
const kam = new THREE.Camera(), scena = new THREE.Scene(), plocha = new THREE.Mesh(tri); plocha.frustumCulled = false; scena.add(plocha);
const mat = (fs, un) => new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: 'varying vec2 u;\n' + fs, uniforms: Object.fromEntries(Object.entries(un).map(([k, v]) => [k, { value: v }])), depthTest: false, depthWrite: false, toneMapped: false });
const POZ = 'uniform sampler2D tD; uniform mat4 uInv; vec3 poz(vec2 q){ vec4 c=uInv*vec4(vec3(q,texture2D(tD,q).r)*2.-1.,1.); return c.xyz/c.w; }\n';
const mAO = mat(POZ + `uniform vec2 px; uniform float uPr,uR;
void main(){ float d=texture2D(tD,u).r; if(d>.99999){ gl_FragColor=vec4(1.); return; }
 vec3 P=poz(u), R=poz(u+vec2(px.x,0.))-P, L=P-poz(u-vec2(px.x,0.)), T=poz(u+vec2(0.,px.y))-P, B=P-poz(u-vec2(0.,px.y));
 vec3 N=normalize(cross(abs(R.z)<abs(L.z)?R:L,abs(T.z)<abs(B.z)?T:B));
 float r=clamp(uR*uPr/-P.z*.5,.0,.16), a=6.2832*fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))), s=0.;
 for(int i=0;i<14;i++){ float f=(float(i)+.5)/14.; float an=a+f*15.7; vec3 v=poz(u+vec2(cos(an)*px.x/px.y,sin(an))*r*f)-P; float l=length(v)+1e-5; s+=max(0.,dot(N,v)/l-.10)*(1.-smoothstep(uR*.5,uR*1.4,l)); }
 gl_FragColor=vec4(vec3(clamp(1.-s*2.3/14.,0.,1.)),1.); }`, { tD: null, uInv: new THREE.Matrix4(), px: new THREE.Vector2(), uPr: 1, uR: .30 });
const mRozAO = mat(`uniform sampler2D t,tD; uniform vec2 sm; uniform vec2 nf; float li(float d){ return nf.x*nf.y/(nf.y-d*(nf.y-nf.x)); }
void main(){ float z=li(texture2D(tD,u).r),s=0.,w=0.; for(int i=-3;i<4;i++){ vec2 q=u+sm*float(i); float g=1./(1.+abs(li(texture2D(tD,q).r)-z)*30./z*4.); s+=texture2D(t,q).r*g; w+=g; } gl_FragColor=vec4(vec3(s/w),1.); }`, { t: null, tD: null, sm: new THREE.Vector2(), nf: new THREE.Vector2() });
const mDolu = mat(`uniform sampler2D t; uniform vec2 px; uniform float pr; void main(){ vec3 c=vec3(0.); for(int y=0;y<2;y++)for(int x=0;x<2;x++){ vec3 k=min(texture2D(t,u+(vec2(x,y)-.5)*px).rgb,vec3(6.)); c+=k*.25; } if(pr>0.){ float m=max(c.r,max(c.g,c.b)); c*=smoothstep(pr,pr+.7,m); } gl_FragColor=vec4(c,1.); }`, { t: null, px: new THREE.Vector2(), pr: 0 });
const mGauss = mat(`uniform sampler2D t; uniform vec2 sm; void main(){ vec3 c=texture2D(t,u).rgb*.2270270; c+=(texture2D(t,u+sm*1.3846).rgb+texture2D(t,u-sm*1.3846).rgb)*.3162162; c+=(texture2D(t,u+sm*3.2308).rgb+texture2D(t,u-sm*3.2308).rgb)*.0702703; gl_FragColor=vec4(c,1.); }`, { t: null, sm: new THREE.Vector2() });
const mKonec = mat(`uniform sampler2D tB,tAO,tR,tZ,tD; uniform vec2 nf,uOs; uniform float uZar,uAO,uRoz,uVin,uSyt,uExp; uniform vec3 uTon;
float li(float d){ return nf.x*nf.y/(nf.y-d*(nf.y-nf.x)); }
vec3 neutral(vec3 c){ float x=min(c.r,min(c.g,c.b)); float o=x<.08?x-6.25*x*x:.04; c-=o; float p=max(c.r,max(c.g,c.b)); if(p<.76) return c; float d=.24; float n=1.-d*d/(p+d-.76); c*=n/p; float g=1.-1./(.15*(p-n)+1.); return mix(c,vec3(n),g); }
void main(){ vec3 c=texture2D(tB,u).rgb; float z=li(texture2D(tD,u).r);
 if(uRoz>0.){ float k=smoothstep(uOs.x,uOs.y,z)*uRoz; c=mix(c,texture2D(tR,u).rgb,k); }
 float a=texture2D(tAO,u).r; float sv=max(c.r,max(c.g,c.b)); a=mix(1.,a,uAO*(1.-smoothstep(1.1,1.9,sv))); c*=mix(vec3(a),vec3(1.),vec3(.16,.02,.06)*(1.-a)*2.2+0.);
 c+=texture2D(tZ,u).rgb*uZar; c*=uExp; vec2 q=u-.5; c*=1.-uVin*smoothstep(.18,.85,dot(q,q)*2.);
 c*=uTon; float l=dot(c,vec3(.2126,.7152,.0722)); c=max(vec3(0.),mix(vec3(l),c,uSyt)); c=neutral(c);
 c=mix(c*12.92,1.055*pow(max(c,vec3(1e-5)),vec3(1./2.4))-.055,step(.0031308,c)); c+=(fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584))))-.5)/255.; gl_FragColor=vec4(c,1.); }`,
  { tB: null, tAO: null, tR: null, tZ: null, tD: null, nf: new THREE.Vector2(), uOs: new THREE.Vector2(7, 12), uZar: .5, uAO: .9, uRoz: 0, uVin: .28, uSyt: 1.08, uExp: 1, uTon: new THREE.Vector3(1, 1, 1) });
/** nastavení nálady aktuální scény */
export const nalada = mKonec.uniforms;
let R = {};
export function velikostEfektu(w, h) {
  for (const k in R) { R[k].depthTexture?.dispose(); R[k].dispose(); } const t = (d, o = {}) => new THREE.WebGLRenderTarget(Math.max(1, Math.round(w / d)), Math.max(1, Math.round(h / d)), { depthBuffer: false, type: THREE.HalfFloatType, ...o });
  const dt = new THREE.DepthTexture(w, h, THREE.UnsignedIntType); R = { hl: t(1, { depthBuffer: true, samples: 4, depthTexture: dt }), a1: t(2, { type: THREE.UnsignedByteType }), a2: t(2, { type: THREE.UnsignedByteType }), b1: t(4), b2: t(4), z1: t(8), z2: t(8), y1: t(16), y2: t(16) };
}
const pas = (r, m, c) => { plocha.material = m; r.setRenderTarget(c); r.render(scena, kam); };
export function vykresli(r, sc, k) {
  const U = (m, o) => { for (const i in o) m.uniforms[i].value = o[i]; }, D = R.hl.depthTexture, st = r.shadowMap.autoUpdate;
  r.setRenderTarget(R.hl); r.render(sc, k); r.shadowMap.autoUpdate = false; const nf = mKonec.uniforms.nf.value.set(k.near, k.far);
  mAO.uniforms.tD.value = D; mAO.uniforms.uInv.value.copy(k.projectionMatrixInverse); mAO.uniforms.px.value.set(1 / R.a1.width, 1 / R.a1.height); mAO.uniforms.uPr.value = k.projectionMatrix.elements[5]; pas(r, mAO, R.a1);
  mRozAO.uniforms.nf.value.copy(nf); U(mRozAO, { t: R.a1.texture, tD: D }); mRozAO.uniforms.sm.value.set(1 / R.a1.width, 0); pas(r, mRozAO, R.a2); mRozAO.uniforms.t.value = R.a2.texture; mRozAO.uniforms.sm.value.set(0, 1 / R.a1.height); pas(r, mRozAO, R.a1);
  const roz = (z, a, b, pr) => { U(mDolu, { t: z.texture, pr }); mDolu.uniforms.px.value.set(1 / a.width, 1 / a.height).multiplyScalar(.5); pas(r, mDolu, a); for (let i = 0; i < 2; i++) { mGauss.uniforms.t.value = a.texture; mGauss.uniforms.sm.value.set(1 / a.width, 0); pas(r, mGauss, b); mGauss.uniforms.t.value = b.texture; mGauss.uniforms.sm.value.set(0, 1 / a.height); pas(r, mGauss, a); } };
  roz(R.hl, R.b1, R.b2, 0); roz(R.b1, R.z1, R.z2, 1.02); 
  U(mKonec, { tB: R.hl.texture, tAO: R.a1.texture, tR: R.b1.texture, tZ: R.z1.texture, tD: D }); pas(r, mKonec, null); r.shadowMap.autoUpdate = st;
}

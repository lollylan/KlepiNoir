// Bildausgabe mit Noir-Nachbearbeitung: Überstrahlen, Entsättigung mit Akzentfarbe, Kontrast, Vignette, Filmkorn.
// Bewusst ohne EffectComposer, damit kein weiteres Paket in vendor/ nötig ist.
import * as THREE from 'three';

const VERT = 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }';

const BLUR = `
varying vec2 vUv; uniform sampler2D tex; uniform vec2 dir; uniform float threshold;
void main(){
  vec3 sum = vec3(0.0); float w[5]; w[0]=0.227; w[1]=0.194; w[2]=0.122; w[3]=0.054; w[4]=0.016;
  for (int i = -4; i <= 4; i++) {
    vec3 c = texture2D(tex, vUv + dir * float(i)).rgb;
    c = max(c - threshold, 0.0);
    sum += c * w[i < 0 ? -i : i];
  }
  gl_FragColor = vec4(sum, 1.0);
}`;

const FINAL = `
varying vec2 vUv; uniform sampler2D tScene; uniform sampler2D tBloom;
uniform float bloom, exposure, saturation, accent, contrast, vignette, grain, time, fade;
uniform vec3 shadowTint, highTint;
float hash(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
void main(){
  vec3 c = texture2D(tScene, vUv).rgb + texture2D(tBloom, vUv).rgb * bloom;
  c *= exposure;
  c = clamp((c * (2.51 * c + 0.03)) / (c * (2.43 * c + 0.59) + 0.14), 0.0, 1.0);
  float l = dot(c, vec3(0.2126, 0.7152, 0.0722));
  float warm = clamp((c.r - max(c.g, c.b) * 0.92) * 4.0, 0.0, 1.0); // Rot und Bernstein dürfen Farbe behalten
  c = mix(vec3(l), c, mix(saturation, 1.0, warm * accent));
  c *= mix(shadowTint, highTint, smoothstep(0.0, 0.8, l));
  c = (c - 0.5) * contrast + 0.5;
  vec2 q = vUv - 0.5;
  c *= 1.0 - vignette * smoothstep(0.25, 0.95, length(q * vec2(1.0, 0.8)) * 1.35);
  c = pow(clamp(c, 0.0, 1.0), vec3(1.0 / 2.2));
  float korn = hash(floor(gl_FragCoord.xy / 1.5) + fract(time) * 91.7) - 0.5;
  c += korn * grain * (0.35 + 0.65 * smoothstep(0.02, 0.4, c.g)) * (1.15 - c.g); // Korn erst nach der Tonkurve, in tiefem Schwarz fast weg
  gl_FragColor = vec4(c * (1.0 - fade), 1.0);
}`;

export const DEFAULT_GRADE = {
  bloom: 0.38, exposure: 1.25, saturation: 0.22, accent: 0.9, contrast: 1.12, vignette: 0.55, grain: 0.085,
  shadowTint: [0.9, 0.97, 1.08], highTint: [1.06, 1.0, 0.92],
};

export function createRenderer(canvas, settings) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, powerPreference: 'high-performance' });
  renderer.info.autoReset = false;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFShadowMap;

  const rtScene = new THREE.WebGLRenderTarget(4, 4, { type: THREE.HalfFloatType, samples: 4 });
  const small = () => new THREE.WebGLRenderTarget(4, 4, { type: THREE.HalfFloatType, depthBuffer: false });
  const rtA = small(), rtB = small();

  const quadScene = new THREE.Scene();
  const quadCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  const quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2));
  quad.frustumCulled = false;
  quadScene.add(quad);

  const blur = new THREE.ShaderMaterial({
    vertexShader: VERT, fragmentShader: BLUR, depthTest: false,
    uniforms: { tex: { value: null }, dir: { value: new THREE.Vector2() }, threshold: { value: 0 } },
  });
  const final = new THREE.ShaderMaterial({
    vertexShader: VERT, fragmentShader: FINAL, depthTest: false,
    uniforms: {
      tScene: { value: rtScene.texture }, tBloom: { value: rtB.texture }, time: { value: 0 }, fade: { value: 0 },
      bloom: { value: 0 }, exposure: { value: 1 }, saturation: { value: 1 }, accent: { value: 1 }, contrast: { value: 1 },
      vignette: { value: 0 }, grain: { value: 0 }, shadowTint: { value: new THREE.Vector3(1, 1, 1) }, highTint: { value: new THREE.Vector3(1, 1, 1) },
    },
  });

  function pass(material, target) {
    quad.material = material;
    renderer.setRenderTarget(target);
    renderer.render(quadScene, quadCam);
  }

  // Grafikstufe: fest gewählt oder automatisch nach Bildrate
  settings.stufe = settings.quality === 'auto' ? 'hoch' : settings.quality;
  let w = 0, h = 0, langsam = 0, takt = 0;
  const STUFEN = ['hoch', 'mittel', 'niedrig'];
  function resize(camera) {
    const ratio = Math.min(devicePixelRatio, { hoch: 2, mittel: 1.25, niedrig: 0.85 }[settings.stufe] ?? 1.25);
    const cw = canvas.clientWidth, ch = canvas.clientHeight;
    const nw = Math.round(cw * ratio), nh = Math.round(ch * ratio);
    if (nw === w && nh === h) return;
    w = nw; h = nh;
    renderer.setPixelRatio(1);
    renderer.setSize(w, h, false);
    rtScene.setSize(w, h);
    rtA.setSize(w >> 2, h >> 2); rtB.setSize(w >> 2, h >> 2);
    camera.aspect = cw / ch;
    camera.updateProjectionMatrix();
  }

  return {
    three: renderer,
    setGrade(grade = {}) {
      const g = { ...DEFAULT_GRADE, ...grade };
      for (const k of ['bloom', 'exposure', 'saturation', 'accent', 'contrast', 'vignette', 'grain']) final.uniforms[k].value = g[k];
      final.uniforms.shadowTint.value.fromArray(g.shadowTint);
      final.uniforms.highTint.value.fromArray(g.highTint);
    },
    /** 0 = sichtbar, 1 = schwarz */
    setFade(v) { final.uniforms.fade.value = v; },
    /** Bricht die Bildrate mehrere Sekunden lang ein, geht es eine Stufe hinunter. Gedrosselte Hintergrundfenster zählen nicht. */
    messe(ms) {
      if (settings.quality !== 'auto' || document.hidden || !document.hasFocus() || ms > 400) { langsam = 0; return; }
      takt += (ms - takt) * 0.05;
      langsam = takt > 30 ? langsam + ms : 0;
      const i = STUFEN.indexOf(settings.stufe);
      if (langsam > 5000 && i < 2) { settings.stufe = STUFEN[i + 1]; langsam = 0; takt = 16; w = 0; renderer.shadowMap.enabled = settings.stufe !== 'niedrig'; console.info(`Grafikstufe automatisch auf ${settings.stufe}`); }
    },
    setQuality() { settings.stufe = settings.quality === 'auto' ? 'hoch' : settings.quality; w = 0; renderer.shadowMap.enabled = settings.stufe !== 'niedrig'; },
    render(scene, camera, time, vorher) {
      renderer.info.reset();
      resize(camera);
      vorher?.(camera, time);
      renderer.setRenderTarget(rtScene);
      renderer.render(scene, camera);
      const px = 1 / rtA.width, py = 1 / rtA.height;
      const step = (src, dst, x, y, threshold) => {
        blur.uniforms.tex.value = src.texture; blur.uniforms.dir.value.set(x, y); blur.uniforms.threshold.value = threshold;
        pass(blur, dst);
      };
      step(rtScene, rtA, px * 1.5, 0, 0.9);
      step(rtA, rtB, 0, py * 1.5, 0);
      step(rtB, rtA, px * 3.5, 0, 0);
      step(rtA, rtB, 0, py * 3.5, 0);
      final.uniforms.time.value = time;
      pass(final, null);
    },
  };
}

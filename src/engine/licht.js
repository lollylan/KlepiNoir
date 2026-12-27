// Licht und Oberflächen der Schauplätze: gebackene Lichtkarte, Umgebungsspiegelung, nasser Boden, Lichtkegel, Staub.
import * as THREE from 'three';
import { url } from './assets.js';

// Mit Lichtkarte steckt das gesamte Streulicht schon im Bild. Umgebungs- und Himmelslicht darf dann nicht noch einmal dazukommen;
// Figuren und bewegliche Dinge (ohne Lichtkarte) bekommen es weiterhin.
const OHNE_UMGEBUNG = '#include <lights_fragment_begin>\n#if defined( RE_IndirectDiffuse )\n  irradiance = vec3( 0.0 );\n#endif';
const MAPS = THREE.ShaderChunk.lights_fragment_maps.replace('irradiance += getIBLIrradiance( geometryNormal );', '');

const SPIEGEL_VERT = '#include <project_vertex>\n  vSpiegel = spiegelMatrix * modelMatrix * vec4( transformed, 1.0 );\n  vSpiegelWelt = ( modelMatrix * vec4( transformed, 1.0 ) ).xyz;';
const SPIEGEL_FRAG = `
  {
    vec3 sv = normalize( vViewPosition );
    float gl = 1.0 - clamp( dot( sv, nonPerturbedNormal ), 0.0, 1.0 );
    float pf = spiegelPfuetzen > 0.0 ? smoothstep( 0.35, 0.75, sin( vSpiegelWelt.x * 0.9 + sin( vSpiegelWelt.z * 1.7 ) ) * sin( vSpiegelWelt.z * 1.1 + sin( vSpiegelWelt.x * 0.6 ) * 1.4 ) * 0.5 + 0.55 ) : 0.0;
    float nass = mix( 1.0, mix( 0.45, 1.5, pf ), spiegelPfuetzen );
    vec2 st = ( normal - nonPerturbedNormal ).xy * mix( 0.10, 0.012, pf ) + spiegelWelle * vec2( sin( vSpiegelWelt.z * 40.0 + spiegelZeit * 5.0 ), cos( vSpiegelWelt.x * 40.0 + spiegelZeit * 4.0 ) );
    vec2 uvS = vSpiegel.xy / vSpiegel.w + st;
    float weich = spiegelWeich * mix( 1.0, 0.25, pf );
    vec3 sp = vec3( 0.0 );
    for ( int i = -3; i <= 3; i ++ ) {
      float f = float( i );
      sp += texture2D( tSpiegel, uvS + vec2( f * 0.25, f ) * weich ).rgb * ( i == 0 ? 0.22 : ( abs( f ) < 1.5 ? 0.17 : ( abs( f ) < 2.5 ? 0.13 : 0.09 ) ) );
    }
    outgoingLight += min( sp, vec3( 6.0 ) ) * spiegelStaerke * nass * ( 0.05 + 0.95 * pow( gl, 3.0 ) );
  }
#include <opaque_fragment>`;

export function createSpiegel(renderer) {
  const rt = new THREE.WebGLRenderTarget(4, 4, { type: THREE.HalfFloatType, samples: 0 });
  const cam = new THREE.PerspectiveCamera();
  const uniforms = {
    tSpiegel: { value: rt.texture }, spiegelMatrix: { value: new THREE.Matrix4() }, spiegelStaerke: { value: 0 },
    spiegelWeich: { value: 0.004 }, spiegelPfuetzen: { value: 0 }, spiegelWelle: { value: 0 }, spiegelZeit: { value: 0 },
  };
  const plane = new THREE.Plane(), clip = new THREE.Vector4(), q = new THREE.Vector4(), look = new THREE.Vector3(), size = new THREE.Vector2();
  return {
    uniforms,
    setze(def) {
      uniforms.spiegelStaerke.value = def?.staerke ?? 0;
      uniforms.spiegelWeich.value = def?.weich ?? 0.004;
      uniforms.spiegelPfuetzen.value = def?.pfuetzen ?? 0;
      uniforms.spiegelWelle.value = def?.welle ?? 0;
    },
    render(scene, camera, time, verstecken) {
      if (!uniforms.spiegelStaerke.value) return;
      uniforms.spiegelZeit.value = time;
      renderer.getDrawingBufferSize(size);
      const w = size.x >> 1, h = size.y >> 1;
      if (rt.width !== w || rt.height !== h) rt.setSize(w, h);
      camera.updateMatrixWorld();
      look.set(0, 0, -1).applyQuaternion(camera.quaternion).add(camera.position);
      cam.position.set(camera.position.x, -camera.position.y, camera.position.z);
      cam.up.set(0, 1, 0).applyQuaternion(camera.quaternion); cam.up.y *= -1;
      cam.lookAt(look.x, -look.y, look.z);
      cam.near = camera.near; cam.far = camera.far;
      cam.updateMatrixWorld();
      cam.projectionMatrix.copy(camera.projectionMatrix);
      uniforms.spiegelMatrix.value.set(0.5, 0, 0, 0.5, 0, 0.5, 0, 0.5, 0, 0, 0.5, 0.5, 0, 0, 0, 1).multiply(cam.projectionMatrix).multiply(cam.matrixWorldInverse);
      // Schräge Nahebene: alles unter dem Boden fällt weg
      plane.set(new THREE.Vector3(0, 1, 0), -0.012).applyMatrix4(cam.matrixWorldInverse);
      clip.set(plane.normal.x, plane.normal.y, plane.normal.z, plane.constant);
      const e = cam.projectionMatrix.elements;
      q.set((Math.sign(clip.x) + e[8]) / e[0], (Math.sign(clip.y) + e[9]) / e[5], -1, (1 + e[10]) / e[14]);
      clip.multiplyScalar(2 / clip.dot(q));
      e[2] = clip.x; e[6] = clip.y; e[10] = clip.z + 1; e[14] = clip.w;
      for (const o of verstecken) o.visible = false;
      const auto = renderer.shadowMap.autoUpdate;
      const staerke = uniforms.spiegelStaerke.value;
      uniforms.spiegelStaerke.value = 0; uniforms.tSpiegel.value = null;
      renderer.shadowMap.autoUpdate = false;
      renderer.setRenderTarget(rt); renderer.render(scene, cam);
      renderer.shadowMap.autoUpdate = auto;
      uniforms.spiegelStaerke.value = staerke; uniforms.tSpiegel.value = rt.texture;
      for (const o of verstecken) o.visible = true;
    },
  };
}

/** Material eines Raums mit Lichtkarte und, wenn gewünscht, spiegelndem Boden. */
export function raumMaterial(m, licht, spiegel) {
  const n = m.clone();
  if (licht) { n.lightMap = licht.map; n.lightMapIntensity = licht.scale; }
  n.onBeforeCompile = (s) => {
    if (licht) s.fragmentShader = s.fragmentShader.replace('#include <lights_fragment_begin>', OHNE_UMGEBUNG).replace('#include <lights_fragment_maps>', MAPS);
    if (spiegel) {
      Object.assign(s.uniforms, spiegel.uniforms);
      s.vertexShader = `uniform mat4 spiegelMatrix; varying vec4 vSpiegel; varying vec3 vSpiegelWelt;\n${s.vertexShader.replace('#include <project_vertex>', SPIEGEL_VERT)}`;
      s.fragmentShader = `uniform sampler2D tSpiegel; uniform float spiegelStaerke, spiegelWeich, spiegelPfuetzen, spiegelWelle, spiegelZeit; varying vec4 vSpiegel; varying vec3 vSpiegelWelt;\n${s.fragmentShader.replace('#include <opaque_fragment>', SPIEGEL_FRAG)}`;
    }
  };
  n.customProgramCacheKey = () => `raum-${licht ? 1 : 0}-${spiegel ? 1 : 0}`;
  return n;
}

export async function ladeLichtkarte(path) {
  const t = await new THREE.TextureLoader().loadAsync(url(path));
  t.colorSpace = THREE.SRGBColorSpace; t.flipY = false; t.channel = 1; t.anisotropy = 4;
  return t;
}

/** Sichtbarer Lichtkegel (Lampe im Dunst). */
export function lichtkegel(it) {
  const von = new THREE.Vector3(...it.pos), nach = new THREE.Vector3(...it.target), l = von.distanceTo(nach);
  const r1 = it.r0 ?? 0.06, r2 = Math.tan(THREE.MathUtils.degToRad(it.angle ?? 25)) * l;
  const geo = new THREE.CylinderGeometry(r1, r2, l, 40, 1, true);
  geo.translate(0, -l / 2, 0);
  const mat = new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
    uniforms: { farbe: { value: new THREE.Color(it.color ?? '#ffd9a0') }, staerke: { value: it.staerke ?? 0.12 }, l: { value: l } },
    vertexShader: 'varying float h; varying vec3 n; varying vec3 v; uniform float l; void main(){ h = -position.y / l; n = normalize(normalMatrix * normal); vec4 p = modelViewMatrix * vec4(position, 1.0); v = normalize(-p.xyz); gl_Position = projectionMatrix * p; }',
    fragmentShader: 'varying float h; varying vec3 n; varying vec3 v; uniform vec3 farbe; uniform float staerke; void main(){ float k = pow(abs(dot(normalize(n), normalize(v))), 1.8); gl_FragColor = vec4(farbe * staerke * k * pow(max(0.0, 1.0 - h * 1.06), 1.4), 1.0); }',
  });
  const m = new THREE.Mesh(geo, mat);
  m.position.copy(von);
  m.quaternion.setFromUnitVectors(new THREE.Vector3(0, -1, 0), nach.clone().sub(von).normalize());
  m.renderOrder = 3; m.userData.kegel = mat;
  return m;
}

/** Schwebender Staub in einem Quader. */
export function staub(def, punkt) {
  const n = def.anzahl ?? 180, [x0, y0, z0, x1, y1, z1] = def.raum, pos = new Float32Array(n * 3), rnd = [];
  for (let i = 0; i < n; i++) { pos.set([x0 + Math.random() * (x1 - x0), y0 + Math.random() * (y1 - y0), z0 + Math.random() * (z1 - z0)], i * 3); rnd.push(Math.random() * 6.28); }
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  const p = new THREE.Points(geo, new THREE.PointsMaterial({ size: def.groesse ?? 0.006, map: punkt, color: def.color ?? '#c9b48c', transparent: true, opacity: def.dichte ?? 0.35, blending: THREE.AdditiveBlending, depthWrite: false }));
  p.frustumCulled = false;
  return { p, update(dt, t) {
    for (let i = 0; i < n; i++) {
      const k = i * 3; pos[k] += Math.sin(t * 0.21 + rnd[i]) * 0.02 * dt; pos[k + 1] += (Math.sin(t * 0.17 + rnd[i] * 2) * 0.02 - 0.004) * dt; pos[k + 2] += Math.cos(t * 0.19 + rnd[i]) * 0.02 * dt;
      if (pos[k + 1] < y0) pos[k + 1] = y1; if (pos[k + 1] > y1) pos[k + 1] = y0;
    }
    geo.attributes.position.needsUpdate = true;
  } };
}

const figurMaterialien = new WeakMap();
/** Stoff und Haut einer 3D-Person, im selben Licht wie die Ganzkörperbilder. */
export function figurMaterial(m) {
  if (!figurMaterialien.has(m)) {
    const n = m.clone();
    Object.assign(n, { roughness: 0.9, metalness: 0, envMapIntensity: 1.5, emissiveMap: n.map, emissiveIntensity: 0.08 });
    n.emissive.set('#ffffff'); n.color.setScalar(1.45);
    if (n.map) n.map.anisotropy = 8;
    figurMaterialien.set(m, n); figurMaterialien.set(n, n);
  }
  return figurMaterialien.get(m);
}

/** Freigestelltes Ganzkörperbild. Gebogene Normalen geben der Fläche etwas Körper im Seitenlicht. */
export function figurBild(map, h, aspekt) {
  const w = h * aspekt, geo = new THREE.PlaneGeometry(w, h, 10, 1), n = geo.attributes.normal, p = geo.attributes.position;
  for (let i = 0; i < n.count; i++) { const u = p.getX(i) / (w / 2) * 0.95; n.setXYZ(i, Math.sin(u), 0.12, Math.cos(u)); }
  geo.translate(0, h / 2, 0);
  const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ map, transparent: false, alphaTest: 0.35, alphaToCoverage: true, roughness: 0.95, side: THREE.DoubleSide, envMapIntensity: 1.5, emissive: '#ffffff', emissiveMap: map, emissiveIntensity: 0.08 }));
  m.material.color.setScalar(1.7); // dunkle Mäntel sollen vor dunklen Wänden lesbar bleiben
  m.castShadow = true;
  const g = new THREE.Group(); g.add(m);
  return g;
}

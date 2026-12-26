// Laden von Inhalten und Modellen. Alle Pfade sind relativ zum Projektordner.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { clone as cloneSkinned } from 'three/addons/utils/SkeletonUtils.js';

const cache = new Map();
export const url = (path) => new URL(`../../${path}`, import.meta.url).href;

function once(key, make) {
  if (!cache.has(key)) cache.set(key, make());
  return cache.get(key);
}

async function get(path) {
  const r = await fetch(url(path), { cache: 'no-cache' });
  if (!r.ok) throw new Error(`${path}: ${r.status}`);
  return r;
}

export const loadJSON = (path) => once(`j:${path}`, async () => (await get(path)).json());
export const loadText = (path) => once(`t:${path}`, async () => (await get(path)).text());

/** JSON laden, das fehlen darf. */
export const loadOptionalJSON = (path, fallback) => loadJSON(path).catch(() => fallback);

/** Jeder Aufruf liefert eine eigene Kopie samt Animationen. */
export async function loadModel(path) {
  const gltf = await once(`m:${path}`, () => new GLTFLoader().loadAsync(url(path)));
  return { scene: cloneSkinned(gltf.scene), animations: gltf.animations };
}

export function loadTexture(path) {
  return once(`x:${path}`, () => {
    const t = new THREE.TextureLoader().load(url(path));
    t.colorSpace = THREE.SRGBColorSpace;
    return t;
  });
}

/** Modell auf eine Höhe bringen, Füße auf 0, Mitte auf der Achse. */
export function fitToHeight(model, height, turnDeg = 0) {
  const fit = new THREE.Group();
  fit.add(model);
  fit.rotation.y = THREE.MathUtils.degToRad(turnDeg);
  fit.updateMatrixWorld(true);
  const box = new THREE.Box3().setFromObject(fit, true);
  const size = box.getSize(new THREE.Vector3());
  const center = box.getCenter(new THREE.Vector3());
  const f = size.y > 0 ? height / size.y : 1;
  fit.scale.setScalar(f);
  fit.position.set(-center.x * f, -box.min.y * f, -center.z * f);
  const root = new THREE.Group();
  root.add(fit);
  return root;
}

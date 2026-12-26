// Klepi: Bewegung relativ zur Kamera und die Figur dazu.
import * as THREE from 'three';
import { loadModel, fitToHeight } from '../engine/assets.js';

const lerpAngle = (a, b, t) => a + Math.atan2(Math.sin(b - a), Math.cos(b - a)) * t;

export async function createPlayer(game) {
  const cfg = { height: 0.55, radius: 0.22, speed: 2.4, runSpeed: 4.2, model: 'assets/models/klepi.glb', turn: 0, ...game.data.cfg.player };
  let model;
  try {
    model = (await loadModel(cfg.model)).scene;
  } catch {
    model = new THREE.Mesh(new THREE.CapsuleGeometry(0.3, 0.5), new THREE.MeshStandardMaterial({ color: '#e8e6e0' }));
  }
  model.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
  const head = model.getObjectByName('kopf');
  const antennas = ['fuehler_L', 'fuehler_R'].map((n) => model.getObjectByName(n)).filter(Boolean);
  const lean = fitToHeight(model, cfg.height, cfg.turn);
  const root = new THREE.Group();
  root.add(lean);

  // Kleines Eigenlicht: Klepis Augen sollen im Dunkeln lesbar bleiben
  const glow = new THREE.PointLight('#bfe4ff', 0.5, 2.5, 2);
  glow.position.set(0, cfg.height + 0.25, 0.3);
  root.add(glow);

  const pos = new THREE.Vector3();
  const vel = new THREE.Vector3();
  let heading = 0, walk = 0, idle = 0, sway = 0, swayV = 0;

  return {
    root, pos, cfg,
    get heading() { return heading; },
    place(x, z, dir = 0) { pos.set(x, 0, z); vel.set(0, 0, 0); heading = dir; root.rotation.y = dir; root.position.copy(pos); },
    face(target) { heading = Math.atan2(target.x - pos.x, target.z - pos.z); },
    /** move: Eingabe oder null, wenn Klepi gerade nicht gesteuert wird. */
    update(dt, move, cameraYaw) {
      let tx = 0, tz = 0;
      if (move && (move.x || move.y)) {
        const s = move.run ? cfg.runSpeed : cfg.speed;
        const sin = Math.sin(cameraYaw), cos = Math.cos(cameraYaw);
        // Kamera blickt entlang (-sin, -cos); "hoch" heißt von der Kamera weg
        tx = (-sin * move.y + cos * move.x) * s;
        tz = (-cos * move.y - sin * move.x) * s;
        heading = Math.atan2(tx, tz);
      }
      const k = 1 - Math.exp(-dt * 10);
      const before = vel.x * vel.x + vel.z * vel.z;
      vel.x += (tx - vel.x) * k; vel.z += (tz - vel.z) * k;
      pos.x += vel.x * dt; pos.z += vel.z * dt;
      game.world.resolve(pos, cfg.radius);

      const speed = Math.hypot(vel.x, vel.z);
      const ratio = Math.min(1, speed / cfg.speed);
      root.position.copy(pos);
      root.rotation.y = lerpAngle(root.rotation.y, heading, 1 - Math.exp(-dt * 12));
      walk += speed * dt * 9;
      idle += dt;
      lean.position.y = Math.abs(Math.sin(walk)) * 0.035 * ratio + Math.sin(idle * 1.6) * 0.006;
      lean.rotation.x = 0.12 * ratio;
      lean.rotation.z = Math.sin(walk) * 0.06 * ratio;
      // Fühler federn der Beschleunigung hinterher
      swayV += (-(speed * speed - before) * 0.6 - 140 * sway - 9 * swayV) * dt;
      sway = THREE.MathUtils.clamp(sway + swayV * dt, -0.7, 0.7);
      antennas.forEach((a, i) => a.rotation.set(sway, 0, (i ? 1 : -1) * (0.1 + Math.sin(idle * 1.7 + i) * 0.05)));
      if (head) head.rotation.set(-sway * 0.15, Math.sin(idle * 0.7) * 0.22 * (1 - ratio), 0);
    },
  };
}

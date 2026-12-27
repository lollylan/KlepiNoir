// Kamera: folgt Klepi (frei drehbar), steht fest (Einstellungen je Zone) oder rahmt ein Gespräch.
import * as THREE from 'three';

export function createCamera(game) {
  const camera = new THREE.PerspectiveCamera(42, 16 / 9, 0.05, 120);
  const ray = new THREE.Raycaster();
  const target = new THREE.Vector3(), want = new THREE.Vector3(), look = new THREE.Vector3(), dir = new THREE.Vector3();
  let yaw = 0, pitch = 0.16, dist = 2.6;
  let focus = null; // Gespräch: Punkt, den die Kamera mit ins Bild nimmt
  let shot = null;
  let snap = true;

  return {
    camera,
    get yaw() {
      if (shot) return Math.atan2(camera.position.x - look.x, camera.position.z - look.z);
      return yaw;
    },
    /** Beim Schauplatzwechsel: hinter Klepi, ohne Schwenk. */
    reset(heading) { yaw = heading + Math.PI; pitch = 0.16; focus = null; shot = null; snap = true; },
    setPitch(p) { pitch = p; snap = true; },
    setFocus(point) { focus = point ? point.clone() : null; },
    update(dt, input, player) {
      const def = game.world.def?.camera ?? {};
      const h = player.cfg.height;
      const k = snap ? 1 : 1 - Math.exp(-dt * 6);

      if (def.mode === 'fixed' && !focus) {
        const next = (def.shots ?? []).find((s) => !s.zone || (player.pos.x >= s.zone[0] && player.pos.z >= s.zone[1] && player.pos.x <= s.zone[2] && player.pos.z <= s.zone[3])) ?? def.shots?.[0];
        if (next !== shot) { shot = next; snap = true; } // harter Schnitt wie im Film
        if (shot) {
          camera.position.fromArray(shot.pos);
          const to = shot.track === false ? new THREE.Vector3().fromArray(shot.look) : target.set(player.pos.x, h * 0.7, player.pos.z);
          look.lerp(to, snap ? 1 : 1 - Math.exp(-dt * 4));
          camera.lookAt(look);
          if (camera.fov !== (shot.fov ?? 42)) { camera.fov = shot.fov ?? 42; camera.updateProjectionMatrix(); }
          snap = false;
          return;
        }
      }
      shot = null;

      if (input && !focus) {
        yaw -= input.lookX + input.turn * 2.1 * dt; // Q und E: 120 Grad je Sekunde
        pitch = THREE.MathUtils.clamp(pitch + input.lookY, -0.12, 1.1);
      }
      let d = def.distance ?? dist, p = pitch, y = yaw;
      target.set(player.pos.x, h * 1.12, player.pos.z);
      if (focus) {
        // seitlich neben die Linie Klepi–Gegenüber, etwas tiefer: Blick nach oben zum Gesprächspartner
        const gap = Math.hypot(focus.x - player.pos.x, focus.z - player.pos.z);
        y = Math.atan2(focus.x - player.pos.x, focus.z - player.pos.z) + Math.PI + 0.75;
        target.set((player.pos.x + focus.x) / 2, (h * 0.75 + focus.y) / 2, (player.pos.z + focus.z) / 2);
        d = Math.max(2.2, gap * 1.35 + 0.8);
        p = 0.1;
        yaw += Math.atan2(Math.sin(y - yaw), Math.cos(y - yaw)) * k; // Übergang, danach bleibt die Kamera dort
        y = yaw;
      }
      want.set(target.x + Math.sin(y) * Math.cos(p) * d, target.y + Math.sin(p) * d, target.z + Math.cos(y) * Math.cos(p) * d);

      // Wände zwischen Klepi und Kamera: näher heran
      dir.subVectors(want, target);
      const len = dir.length();
      ray.set(target, dir.normalize()); ray.far = len;
      let weit = 0;
      const hit = ray.intersectObjects(game.world.occluders, false)[0];
      if (hit) {
        const frei = Math.max(0.45, hit.distance - 0.3), eng = THREE.MathUtils.clamp(1 - frei / Math.min(len, 1.9), 0, 1);
        want.copy(target).addScaledVector(dir, frei);
        weit = focus ? 0 : eng * 14;
        want.y += eng * 0.28; // kein Platz hinter Klepi: etwas höher und weitwinkliger
        if (!focus) target.y -= eng * 0.12;
      }
      if (!focus) for (const [x, z] of game.world.figuren()) { // nicht mitten durch eine Figur filmen
        const dx = want.x - x, dz = want.z - z, q = Math.hypot(dx, dz);
        if (q < 0.8 && q > 1e-3) { want.x = x + dx / q * 0.8; want.z = z + dz / q * 0.8; }
      }
      const b = game.world.def?.bounds;
      if (b && !game.world.def.atmo?.rain) { want.x = THREE.MathUtils.clamp(want.x, b[0] + 0.12, b[2] - 0.12); want.z = THREE.MathUtils.clamp(want.z, b[1] + 0.12, b[3] - 0.12); }
      want.y = Math.max(want.y, 0.15);

      camera.position.lerp(want, k);
      look.lerp(target, k);
      camera.lookAt(look);
      const fov = (def.fov ?? 47) + weit;
      if (Math.abs(camera.fov - fov) > 0.05) { camera.fov += (fov - camera.fov) * k; camera.updateProjectionMatrix(); }
      snap = false;
    },
  };
}

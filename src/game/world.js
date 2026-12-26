// Spielwelt: baut einen Schauplatz aus content/scenes/<id>.json (Bauteile und/oder ein GLB aus Blender),
// verwaltet Kollision, Figuren und alles, womit Klepi etwas tun kann.
import * as THREE from 'three';
import { loadJSON, loadModel, loadTexture, fitToHeight } from '../engine/assets.js';
import { evalCond } from './script.js';

const rad = THREE.MathUtils.degToRad;
const v3 = (a, y = 0) => (a.length === 2 ? new THREE.Vector3(a[0], y, a[1]) : new THREE.Vector3(...a));

function canvasTexture(size, draw) {
  const c = document.createElement('canvas');
  c.width = size[0]; c.height = size[1];
  draw(c.getContext('2d'), c);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  return t;
}

const blindsTexture = () => canvasTexture([256, 256], (g) => {
  g.fillStyle = '#000'; g.fillRect(0, 0, 256, 256);
  g.fillStyle = '#fff';
  for (let y = 10; y < 256; y += 26) g.fillRect(0, y, 256, 13);
});

const glintTexture = () => canvasTexture([64, 64], (g) => {
  const r = g.createRadialGradient(32, 32, 0, 32, 32, 32);
  r.addColorStop(0, 'rgba(255,214,140,1)'); r.addColorStop(0.25, 'rgba(255,190,90,.55)'); r.addColorStop(1, 'rgba(255,170,60,0)');
  g.fillStyle = r; g.fillRect(0, 0, 64, 64);
});

/** Platzhalterfigur: Mantel, Kopf, Hut. Wird durch ein Modell oder ein Standbild ersetzt, sobald es eins gibt. */
function placeholderFigure(ch) {
  const g = new THREE.Group();
  const h = ch.height ?? 1.75;
  const mat = new THREE.MeshStandardMaterial({ color: ch.color ?? '#2a2d33', roughness: 0.85 });
  const skin = new THREE.MeshStandardMaterial({ color: '#a8917c', roughness: 0.7 });
  const add = (geo, m, y) => { const o = new THREE.Mesh(geo, m); o.position.y = y; g.add(o); return o; };
  add(new THREE.CylinderGeometry(0.2 * h / 1.75, 0.3 * h / 1.75, h * 0.74, 14), mat, h * 0.37);
  add(new THREE.SphereGeometry(0.24 * h / 1.75, 14, 8), mat, h * 0.76).scale.set(1, 0.45, 0.7);
  add(new THREE.SphereGeometry(0.115 * h / 1.75, 14, 10), skin, h * 0.88);
  if (ch.hat !== false) {
    add(new THREE.CylinderGeometry(0.22 * h / 1.75, 0.22 * h / 1.75, 0.02, 18), mat, h * 0.935);
    add(new THREE.CylinderGeometry(0.12 * h / 1.75, 0.13 * h / 1.75, 0.13 * h / 1.75, 14), mat, h * 0.975);
  }
  return g;
}

export function createWorld(game) {
  const scene = new THREE.Scene();
  const blinds = blindsTexture();
  const glintMat = new THREE.SpriteMaterial({ map: glintTexture(), blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, opacity: 0.45 });
  let cur = null;

  const fresh = (def) => ({
    def, group: new THREE.Group(), colliders: [], occluders: [], targets: [], npcs: {}, flicker: [], mixers: [], billboards: [], rain: null,
  });

  function shadow(o) { o.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return o; }

  function boxCollider(x, z, w, d, rotDeg = 0) { cur.colliders.push({ x, z, hw: w / 2, hd: d / 2, rot: rad(rotDeg) }); }

  const BUILD = {
    floor(it) {
      const [w, d] = it.size;
      const m = new THREE.Mesh(new THREE.PlaneGeometry(w, d), new THREE.MeshStandardMaterial({
        color: it.color ?? '#2b2a28', roughness: it.rough ?? 0.35, metalness: it.metal ?? 0.1,
        map: it.map ? loadTexture(it.map) : null,
      }));
      m.rotation.x = -Math.PI / 2;
      m.position.set(it.pos?.[0] ?? 0, it.y ?? 0, it.pos?.[1] ?? 0);
      m.receiveShadow = true;
      return m;
    },
    wall(it) {
      const [x0, z0] = it.from, [x1, z1] = it.to;
      const len = Math.hypot(x1 - x0, z1 - z0), h = it.h ?? 3, t = it.t ?? 0.15;
      const m = new THREE.Mesh(new THREE.BoxGeometry(len, h, t), new THREE.MeshStandardMaterial({ color: it.color ?? '#3a3733', roughness: 0.9 }));
      const rot = Math.atan2(-(z1 - z0), x1 - x0);
      m.position.set((x0 + x1) / 2, h / 2 + (it.y ?? 0), (z0 + z1) / 2);
      m.rotation.y = rot;
      if (it.collide !== false) cur.colliders.push({ x: m.position.x, z: m.position.z, hw: len / 2, hd: t / 2, rot });
      cur.occluders.push(m);
      return shadow(m);
    },
    box(it) {
      const [w, h, d] = it.size;
      const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), new THREE.MeshStandardMaterial({
        color: it.color ?? '#4a443c', roughness: it.rough ?? 0.7, metalness: it.metal ?? 0,
        emissive: it.emissive ?? '#000', emissiveIntensity: it.glow ?? 1,
      }));
      m.position.copy(v3(it.pos));
      m.rotation.y = rad(it.rot ?? 0);
      if (it.collide !== false && it.pos[1] - h / 2 < 0.6) boxCollider(it.pos[0], it.pos[2], w, d, it.rot);
      return shadow(m);
    },
    cyl(it) {
      const m = new THREE.Mesh(new THREE.CylinderGeometry(it.r, it.r2 ?? it.r, it.h, 20), new THREE.MeshStandardMaterial({
        color: it.color ?? '#4a443c', roughness: it.rough ?? 0.7, emissive: it.emissive ?? '#000',
      }));
      m.position.copy(v3(it.pos));
      if (it.collide !== false && it.pos[1] - it.h / 2 < 0.6) cur.colliders.push({ x: it.pos[0], z: it.pos[2], r: Math.max(it.r, it.r2 ?? 0) });
      return shadow(m);
    },
    light(it) {
      const color = it.color ?? '#ffd9a0';
      let l;
      if (it.kind === 'ambient') return new THREE.AmbientLight(color, it.intensity ?? 0.2);
      if (it.kind === 'hemi') return new THREE.HemisphereLight(color, it.ground ?? '#101014', it.intensity ?? 0.3);
      if (it.kind === 'point') {
        l = new THREE.PointLight(color, it.intensity ?? 8, it.dist ?? 9, 2);
      } else { // spot, blinds
        l = new THREE.SpotLight(color, it.intensity ?? 60, it.dist ?? 18, rad(it.angle ?? 35), it.soft ?? 0.5, 1.6);
        l.target.position.copy(v3(it.target ?? [it.pos[0], 0, it.pos[2]]));
        cur.group.add(l.target);
        if (it.kind === 'blinds') l.map = blinds;
      }
      l.position.copy(v3(it.pos));
      if ((it.shadow ?? it.kind !== 'point') && game.settings.quality !== 'niedrig') {
        l.castShadow = true;
        l.shadow.mapSize.setScalar(game.settings.quality === 'hoch' ? 2048 : 1024);
        l.shadow.bias = -0.0004; l.shadow.normalBias = 0.03;
      }
      if (it.flicker) cur.flicker.push({ l, base: l.intensity, amount: it.flicker, seed: Math.random() * 100 });
      return l;
    },
    neon(it) {
      const [w, h] = it.size ?? [2, 0.5];
      const tex = canvasTexture([512, Math.round(512 * h / w)], (g, c) => {
        g.fillStyle = '#000'; g.fillRect(0, 0, c.width, c.height);
        g.font = `700 ${c.height * 0.62}px Merriweather, serif`;
        g.textAlign = 'center'; g.textBaseline = 'middle';
        g.shadowColor = it.color ?? '#ff3b2f'; g.shadowBlur = c.height * 0.25;
        g.fillStyle = it.color ?? '#ff3b2f';
        g.fillText(it.text, c.width / 2, c.height / 2);
      });
      const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: tex, blending: THREE.AdditiveBlending, transparent: true, depthWrite: false, side: THREE.DoubleSide }));
      m.material.color.setScalar(it.glow ?? 2.5); // heller als 1, damit es überstrahlt
      m.position.copy(v3(it.pos));
      m.rotation.y = rad(it.rot ?? 0);
      const l = new THREE.PointLight(it.color ?? '#ff3b2f', it.intensity ?? 6, 8, 2);
      m.add(l); l.position.z = 0.4;
      if (it.flicker) cur.flicker.push({ l, base: l.intensity, amount: it.flicker, seed: Math.random() * 100, mesh: m, glow: it.glow ?? 2.5 });
      return m;
    },
    async prop(it) {
      const { scene: model, animations } = await loadModel(it.model);
      const root = it.height ? fitToHeight(model, it.height) : model;
      if (it.scale) root.scale.multiplyScalar(it.scale);
      root.position.copy(v3(it.pos));
      root.rotation.y = rad(it.rot ?? 0);
      if (Array.isArray(it.collide)) boxCollider(it.pos[0], it.pos[2], it.collide[0], it.collide[1], it.rot);
      else if (it.collide) cur.colliders.push({ x: it.pos[0], z: it.pos[2], r: it.collide });
      if (animations.length) { const mx = new THREE.AnimationMixer(model); mx.clipAction(animations[0]).play(); cur.mixers.push(mx); }
      return shadow(root);
    },
  };

  /** Namen im GLB aus Blender: col_* = unsichtbare Kollision, hot_<id>/npc_<id>/spawn_<id> = Positionen. */
  function readModelMarkers(root, def) {
    root.updateMatrixWorld(true);
    const box = new THREE.Box3(), p = new THREE.Vector3();
    root.traverse((o) => {
      const [kind, ...rest] = o.name.split('_');
      const id = rest.join('_');
      if (kind === 'col') {
        box.setFromObject(o); const s = box.getSize(new THREE.Vector3()); box.getCenter(p);
        boxCollider(p.x, p.z, s.x, s.z); o.visible = false;
      } else if (kind === 'hot' || kind === 'npc' || kind === 'spawn') {
        o.getWorldPosition(p);
        const list = kind === 'hot' ? def.hotspots : kind === 'npc' ? def.npcs : null;
        const hit = list?.find((h) => h.id === id);
        if (hit) hit.pos = kind === 'hot' ? p.toArray() : [p.x, p.z];
        if (kind === 'spawn') (def.spawns ??= {})[id] = { ...(def.spawns[id] ?? {}), pos: [p.x, p.z] };
      } else if (o.isMesh && !o.name.startsWith('nocam')) {
        if (o.name.startsWith('wand') || o.name.startsWith('wall')) cur.occluders.push(o);
      }
    });
  }

  async function addNpc(n) {
    const ch = game.data.characters[n.character ?? n.id] ?? {};
    let body, billboard = false;
    try {
      if (ch.model) body = shadow(fitToHeight((await loadModel(ch.model)).scene, ch.height ?? 1.75, ch.turn ?? 0));
    } catch (e) { console.info(`Modell für ${n.id} fehlt, Platzhalter.`, e.message); }
    if (!body && ch.billboard) {
      const h = ch.height ?? 1.75;
      body = new THREE.Mesh(new THREE.PlaneGeometry(h * (ch.billboardAspect ?? 0.5), h), new THREE.MeshStandardMaterial({ map: loadTexture(ch.billboard), transparent: true, alphaTest: 0.5, roughness: 1, side: THREE.DoubleSide }));
      body.position.y = h / 2; body.castShadow = true;
      const g = new THREE.Group(); g.add(body); body = g; billboard = true;
    }
    body ??= shadow(placeholderFigure(ch));
    body.position.set(n.pos[0], 0, n.pos[1]);
    body.rotation.y = rad(n.dir ?? 0);
    cur.group.add(body);
    if (billboard) cur.billboards.push(body);
    const collider = { x: n.pos[0], z: n.pos[1], r: 0.35 };
    cur.colliders.push(collider);
    const target = {
      kind: 'npc', id: n.id, def: n, object: body, collider,
      pos: new THREE.Vector3(n.pos[0], (ch.height ?? 1.75) * 0.85, n.pos[1]),
      radius: n.radius ?? 1.8, label: n.label ?? ch.name ?? n.id, verb: n.verb ?? 'Ansprechen', active: true,
    };
    cur.targets.push(target);
    cur.npcs[n.id] = target;
  }

  function addHotspot(h) {
    const pos = v3(h.pos.length === 2 ? [h.pos[0], 0.6, h.pos[1]] : h.pos);
    let glint = null;
    if (h.glint !== false) {
      glint = new THREE.Sprite(glintMat);
      glint.position.copy(pos); glint.scale.setScalar(0.07);
      cur.group.add(glint);
    }
    cur.targets.push({
      kind: 'hotspot', id: h.id, def: h, object: glint, pos, radius: h.radius ?? 1.3,
      label: h.label ?? h.id, verb: h.verb ?? (h.to ? 'Gehen' : 'Ansehen'), active: true,
    });
  }

  function makeRain() {
    const n = 1400, pos = new Float32Array(n * 6), seeds = [];
    for (let i = 0; i < n; i++) seeds.push([Math.random() * 30 - 15, Math.random() * 14, Math.random() * 30 - 15, 9 + Math.random() * 5]);
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    const lines = new THREE.LineSegments(geo, new THREE.LineBasicMaterial({ color: '#9fb0c4', transparent: true, opacity: 0.32 }));
    lines.frustumCulled = false;
    return { lines, seeds, pos };
  }

  function dispose() {
    if (!cur) return;
    scene.remove(cur.group);
    cur.group.traverse((o) => {
      o.geometry?.dispose?.();
      if (o.isLight) o.shadow?.map?.dispose?.();
    });
    cur = null;
  }

  const api = {
    scene,
    get def() { return cur?.def; },
    get occluders() { return cur?.occluders ?? []; },
    async load(id) {
      const def = structuredClone(await loadJSON(`content/scenes/${id}.json`));
      dispose();
      cur = fresh(def);
      const a = def.atmo ?? {};
      scene.background = new THREE.Color(a.sky ?? '#050608');
      scene.fog = a.fog === false ? null : new THREE.FogExp2(a.fogColor ?? a.sky ?? '#050608', a.fog ?? 0.035);
      cur.group.add(new THREE.HemisphereLight(a.ambientSky ?? '#5a6a85', a.ambientGround ?? '#15120e', a.ambient ?? 0.25));
      if (def.model) {
        const { scene: model } = await loadModel(def.model);
        cur.group.add(shadow(model));
        readModelMarkers(model, def);
      }
      for (const it of def.build ?? []) {
        const make = BUILD[it.type];
        if (!make) { console.warn(`Unbekanntes Bauteil "${it.type}" in ${id}`); continue; }
        try { cur.group.add(await make(it)); } catch (e) { console.warn(`Bauteil ${it.type} in ${id}:`, e.message); }
      }
      for (const n of def.npcs ?? []) await addNpc(n);
      for (const h of def.hotspots ?? []) addHotspot(h);
      if (a.rain) { cur.rain = makeRain(); cur.group.add(cur.rain.lines); }
      scene.add(cur.group);
      api.refresh();
      return def;
    },
    /** Nach jeder Änderung am Spielstand: Was die Bedingung nicht erfüllt, verschwindet. */
    refresh() {
      if (!cur) return;
      const st = game.state.get();
      for (const t of cur.targets) {
        t.active = evalCond(t.def.if, st);
        if (t.kind === 'npc') { t.object.visible = t.active; t.collider.off = !t.active; }
      }
    },
    spawn(name) {
      const s = cur.def.spawns?.[name] ?? cur.def.spawns?.default ?? { pos: [0, 0] };
      return { x: s.pos[0], z: s.pos[1], dir: rad(s.dir ?? 0) };
    },
    /** Schiebt einen Kreis aus allen Hindernissen heraus. */
    resolve(p, r) {
      for (let pass = 0; pass < 2; pass++) {
        for (const c of cur.colliders) {
          if (c.off) continue;
          if (c.r !== undefined) {
            const dx = p.x - c.x, dz = p.z - c.z, d = Math.hypot(dx, dz), min = r + c.r;
            if (d < min && d > 1e-6) { p.x = c.x + dx / d * min; p.z = c.z + dz / d * min; }
            continue;
          }
          const cos = Math.cos(c.rot), sin = Math.sin(c.rot);
          const lx = (p.x - c.x) * cos - (p.z - c.z) * sin, lz = (p.x - c.x) * sin + (p.z - c.z) * cos;
          const qx = THREE.MathUtils.clamp(lx, -c.hw, c.hw), qz = THREE.MathUtils.clamp(lz, -c.hd, c.hd);
          let dx = lx - qx, dz = lz - qz;
          const d = Math.hypot(dx, dz);
          if (d >= r) continue;
          let nx, nz;
          if (d > 1e-6) { nx = qx + dx / d * r; nz = qz + dz / d * r; }
          else if (c.hw - Math.abs(lx) < c.hd - Math.abs(lz)) { nx = Math.sign(lx || 1) * (c.hw + r); nz = lz; }
          else { nx = lx; nz = Math.sign(lz || 1) * (c.hd + r); }
          p.x = c.x + nx * cos + nz * sin; p.z = c.z - nx * sin + nz * cos;
        }
      }
      const b = cur.def.bounds;
      if (b) { p.x = THREE.MathUtils.clamp(p.x, b[0] + r, b[2] - r); p.z = THREE.MathUtils.clamp(p.z, b[1] + r, b[3] - r); }
    },
    /** Das nächste Ziel in Reichweite, bevorzugt in Blickrichtung. */
    nearest(p, heading) {
      let best = null, bestScore = Infinity;
      for (const t of cur?.targets ?? []) {
        if (!t.active) continue;
        const dx = t.pos.x - p.x, dz = t.pos.z - p.z, d = Math.hypot(dx, dz);
        if (d > t.radius) continue;
        const facing = Math.cos(Math.atan2(dx, dz) - heading); // 1 = genau davor
        const score = d - facing * 0.4;
        if (score < bestScore) { best = t; bestScore = score; }
      }
      return best;
    },
    npc: (id) => cur?.npcs[id],
    target: (id) => cur?.targets.find((t) => t.id === id),
    update(dt, time, playerPos, camera) {
      if (!cur) return;
      for (const m of cur.mixers) m.update(dt);
      for (const f of cur.flicker) {
        const n = Math.sin(time * 13 + f.seed) * Math.sin(time * 7.3 + f.seed * 2) > 0.55 ? 1 - f.amount : 1;
        f.l.intensity = f.base * n;
        if (f.mesh) f.mesh.material.color.setScalar(f.glow * n);
      }
      for (const t of cur.targets) {
        if (t.kind !== 'hotspot' || !t.object) continue;
        const d = t.pos.distanceTo(playerPos);
        t.object.visible = t.active && d < 5;
        t.object.scale.setScalar(0.07 + Math.sin(time * 2.2 + t.pos.x) * 0.02); // Pulsieren über die Größe
      }
      for (const b of cur.billboards) b.rotation.y = Math.atan2(camera.position.x - b.position.x, camera.position.z - b.position.z);
      if (cur.rain) {
        const { lines, seeds, pos } = cur.rain;
        seeds.forEach((s, i) => {
          s[1] -= s[3] * dt; if (s[1] < 0) s[1] += 14;
          const x = camera.position.x + s[0], z = camera.position.z + s[2];
          pos.set([x, s[1], z, x + 0.04, s[1] + 0.45, z], i * 6);
        });
        lines.geometry.attributes.position.needsUpdate = true;
      }
    },
  };
  return api;
}

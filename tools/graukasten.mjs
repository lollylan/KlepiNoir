// Erzeugt alle Graukasten-Szenen: node tools/graukasten.mjs
// Überschreibt content/scenes/*.json der unten aufgeführten Schauplätze.
// Nur für den Blockout. Sobald Opus einen Schauplatz in Blender gebaut hat, hier herausnehmen
// (oder nur noch hotspots/npcs/spawns von hier übernehmen): Die ids bleiben, die Geometrie wird ersetzt.
import { writeFileSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const out = process.argv.filter((a) => a !== '--graukasten')[2] ?? join(dirname(fileURLToPath(import.meta.url)), '..', 'content', 'scenes');
const W = '#55504a', WOOD = '#4a3324', DARK = '#2b2622', LINO = '#5a5a52';
const room = (x0, z0, x1, z1, floor = LINO, wall = W) => [
  { type: 'floor', size: [x1 - x0, z1 - z0], pos: [(x0 + x1) / 2, (z0 + z1) / 2], color: floor, rough: 0.35 },
  { type: 'wall', from: [x0, z0], to: [x1, z0], color: wall },
  { type: 'wall', from: [x0, z1], to: [x1, z1], color: wall },
  { type: 'wall', from: [x0, z0], to: [x0, z1], color: wall },
  { type: 'wall', from: [x1, z0], to: [x1, z1], color: wall },
];
const door = (x, z, alongX) => ({ type: 'box', pos: [x, 1.05, z], size: alongX ? [1.0, 2.1, 0.08] : [0.08, 2.1, 1.0], color: '#8a7358', emissive: '#2a2016', collide: false });
const box = (pos, size, color, extra = {}) => ({ type: 'box', pos, size, color, ...extra });
const cyl = (pos, r, h, color, extra = {}) => ({ type: 'cyl', pos, r, h, color, ...extra });
const point = (pos, color, intensity, dist = 8, extra = {}) => ({ type: 'light', kind: 'point', pos, color, intensity, dist, ...extra });
const amb = (intensity, color = '#e8ecf0') => ({ type: 'light', kind: 'ambient', color, intensity });
const hemi = (intensity, color = '#e8ecf0') => ({ type: 'light', kind: 'hemi', color, intensity });
const H = (id, pos, label, verb, extra = {}) => ({ id, pos, label, ...(verb ? { verb } : {}), ...extra });
const N = (id, pos, dir, cond, extra = {}) => ({ id, pos, dir, ...(cond ? { if: cond } : {}), ...extra });
const DAY = { saturation: 0.28, contrast: 1.08 }, NIGHT = { saturation: 0.15, contrast: 1.08 };
const WAGEN = { run: 'fahrt#ziele', radius: 1.7 };

// ---------- Sprechzimmer eins (6 x 5 m) ----------
const szGeo = [
  ...room(-3, -2.5, 3, 2.5),
  box([-0.5, 0.74, -1.5], [1.8, 0.08, 0.9], WOOD),               // Schreibtisch
  box([-1.2, 0.36, -1.5], [0.4, 0.7, 0.8], DARK),
  box([0.2, 0.36, -1.5], [0.4, 0.7, 0.8], DARK),
  box([1.0, 0.25, -1.0], [0.5, 0.5, 0.5], '#3b4650'),           // Patientenstuhl
  box([-2.55, 0.35, 0.9], [0.7, 0.7, 1.9], '#6b6f73'),          // Liege
  box([-2.3, 0.04, -1.2], [0.6, 0.08, 0.6], '#2a5d78', { collide: false, emissive: '#3fb6ff' }), // Ladestation
  point([-2.3, 0.5, -1.2], '#6fc8ff', 6, 4),
  box([2.2, 1.0, -2.3], [1.2, 2.0, 0.4], '#3a3632'),            // Schrank
  door(2.96, 1.5, false),
];
const sz = (night) => ({
  id: night ? 'sprechzimmer_nacht' : 'sprechzimmer',
  name: night ? 'Sprechzimmer eins, bei Nacht' : 'Sprechzimmer eins',
  bounds: [-3, -2.5, 3, 2.5],
  atmo: night
    ? { sky: '#04050a', fog: 0.03, ambient: 1.1, music: 'praxis_nacht', ambience: 'regen_innen', grade: NIGHT }
    : { sky: '#8a8f96', fog: 0.01, ambient: 0.9, music: 'praxis_tag', ambience: 'praxis_betrieb', grade: DAY },
  camera: { mode: 'follow', distance: 2.8 },
  spawns: { default: { pos: [-1.7, -0.6], dir: 60 }, empfang: { pos: [2.2, 1.5], dir: -90 } },
  onEnter: night ? { run: 'betreten', if: '!war_sz_nacht | neu_sz_nacht' } : { run: 'betreten', if: 'neu_sz' },
  build: [
    ...szGeo,
    { type: 'light', kind: 'blinds', pos: [0, 2.7, -2.4], target: [0.5, 0, 0.8], color: night ? '#aebfe6' : '#fff1d6', intensity: night ? 240 : 420, dist: 14, angle: 40 },
    point([-0.2, 0.95, -1.5], '#ffc070', night ? 22 : 6, 7, { flicker: night ? 0.15 : 0 }),
    ...(night ? [amb(0.9, '#8ea0c8')] : [amb(1.4), hemi(1.8), point([0.5, 2.6, 0.3], '#f4f6ff', 40, 10)]),
  ],
  hotspots: night ? [
    H('ladestation', [-2.3, 0.3, -1.2], 'Ladestation', 'Andocken', { radius: 1.9 }),
    H('schreibtisch', [-0.5, 0.6, -0.95], 'Schreibtisch', 'Ansehen'),
    H('liege', [-2.1, 0.5, 0.9], 'Untersuchungsliege', 'Ansehen'),
    H('fenster', [0.6, 1.0, -2.35], 'Fenster', 'Ansehen'),
    H('tuer', [2.75, 0.6, 1.5], 'Empfang', null, { radius: 1.7, to: 'empfang_nacht', spawn: 'sprechzimmer', if: 'kapitel == 0 | kapitel == 5' }),
  ] : [
    H('akte', [-2.3, 0.3, -1.2], 'Aktenzugang an der Ladestation', 'Öffnen', { radius: 1.9 }),
    H('schreibtisch', [-0.5, 0.6, -0.95], 'Schreibtisch', 'Ansehen'),
    H('liege', [-2.1, 0.5, 0.1], 'Untersuchungsliege', 'Ansehen'),
    H('kittel', [0.4, 0.6, -2.2], 'Kittel über der Stuhllehne', 'Ansehen', { if: 'kapitel == 4' }),
    H('tuer', [2.75, 0.6, 1.5], 'Empfang', null, { radius: 1.7, to: 'empfang', spawn: 'sprechzimmer' }),
  ],
  npcs: night ? [] : [
    N('brandis', [-0.5, -2.1], 0, 'kapitel == 1 & !bogen_gelesen | kapitel == 6'),
    N('engelhardt', [1.0, -0.4], -120, 'kapitel == 1 & bogen_gelesen & k1_wenning & !k1_engelhardt'),
  ],
});

// ---------- Empfang und Wartezimmer (9 x 7 m) ----------
const emGeo = [
  ...room(-4.5, -3.5, 4.5, 3.5),
  box([-1.6, 0.55, -1.6], [2.8, 1.1, 0.7], WOOD),               // Tresen
  box([-0.9, 1.18, -1.5], [0.35, 0.12, 0.25], '#1b1d20', { collide: false }), // Telefonanlage
  ...[2.0, 2.7, 3.4].map((x) => box([x, 0.25, 3.05], [0.5, 0.5, 0.5], '#3b4650')),
  ...[0.6, 1.4, 2.2].map((z) => box([4.05, 0.25, z], [0.5, 0.5, 0.5], '#3b4650')),
  box([2.8, 0.2, 1.6], [0.8, 0.4, 0.8], WOOD),                  // Zeitschriftentisch
  cyl([0.9, 0.3, 3.1], 0.16, 0.6, '#2b2b2e'),                   // Schirmständer
  box([-3.6, 1.3, -3.44], [0.7, 0.9, 0.04], '#d8d2c2', { collide: false }),   // Dienstplan
  door(-4.46, 1.5, false), door(4.46, -1.2, false), door(2.5, -3.46, true), door(0, 3.46, true),
  box([4.46, 1.6, 1.4], [0.04, 1.4, 2.4], '#1a1f2a', { collide: false, emissive: '#1a0c0c' }), // Fenster
];
const em = (night) => ({
  id: night ? 'empfang_nacht' : 'empfang',
  name: night ? 'Empfang, bei Nacht' : 'Empfang und Wartezimmer',
  bounds: [-4.5, -3.5, 4.5, 3.5],
  atmo: night
    ? { sky: '#04050a', fog: 0.03, ambient: 1.0, music: 'praxis_nacht', ambience: 'regen_innen', grade: { ...NIGHT, accent: 1 } }
    : { sky: '#8a8f96', fog: 0.01, ambient: 0.95, music: 'praxis_tag', ambience: 'praxis_betrieb', grade: DAY },
  camera: { mode: 'follow', distance: 3.2 },
  spawns: {
    default: { pos: [0, 2.3], dir: 180 }, sprechzimmer: { pos: [-3.7, 1.5], dir: 90 },
    labor: { pos: [3.7, -1.2], dir: -90 }, wenning_zimmer: { pos: [2.5, -2.7], dir: 180 },
  },
  onEnter: night ? { run: 'betreten', if: '!war_empfang_nacht | neu_empfang_nacht' } : { run: 'betreten', if: '!war_empfang | neu_empfang' },
  build: [
    ...emGeo,
    { type: 'neon', text: 'A', pos: [4.4, 2.0, 1.4], rot: -90, size: [0.8, 0.9], color: '#ff3b2f', intensity: night ? 4 : 1, flicker: night ? 0.3 : 0 },
    point([3.8, 1.8, 1.4], '#ff4a3a', night ? 60 : 4, 11),
    ...(night
      ? [amb(0.9, '#8ea0c8'), point([-0.9, 1.4, -1.4], '#9fc4ff', 12, 5), point([2.5, 0.1, -3.2], '#ffd9a0', 14, 4)]
      : [amb(1.4), hemi(1.8), point([-2, 2.6, 0], '#f4f6ff', 50, 12), point([2, 2.6, 0], '#f4f6ff', 50, 12)]),
  ],
  hotspots: night ? [
    H('fenster', [4.2, 1.0, 1.4], 'Fenster', 'Prüfen'),
    H('haustuer', [0, 0.6, 3.25], 'Haustür', 'Prüfen'),
    H('anlage', [-0.9, 1.0, -1.15], 'Telefonanlage', 'Prüfen'),
    H('tuer_alt', [2.5, 0.6, -3.25], 'Altes Sprechzimmer', 'Ansehen', { radius: 1.7 }),
    H('dienstplan', [-3.6, 1.0, -3.3], 'Dienstplan', 'Ansehen'),
    H('schirmstaender', [0.9, 0.5, 3.1], 'Schirmständer', 'Ansehen'),
    H('stuehle', [2.8, 0.5, 2.4], 'Wartezimmer', 'Ansehen'),
    H('tuer_sprechzimmer', [-4.25, 0.6, 1.5], 'Sprechzimmer eins', null, { radius: 1.7, to: 'sprechzimmer_nacht', spawn: 'empfang' }),
  ] : [
    H('anlage', [-0.9, 1.0, -1.15], 'Telefonanlage', 'Ansehen'),
    H('dienstplan', [-3.6, 1.0, -3.3], 'Dienstplan', 'Ansehen'),
    H('schirmstaender', [0.9, 0.5, 3.1], 'Schirmständer', 'Ansehen'),
    H('stuehle', [2.8, 0.5, 2.4], 'Wartezimmer', 'Ansehen'),
    H('karte', [-2.6, 0.8, -1.15], 'Karte am Tresen', 'Lesen', { if: 'kapitel == 6' }),
    H('haustuer', [0, 0.6, 3.25], 'Treppenhaus', 'Ansehen', { radius: 1.7 }),
    H('tuer_sprechzimmer', [-4.25, 0.6, 1.5], 'Sprechzimmer eins', null, { radius: 1.7, to: 'sprechzimmer', spawn: 'empfang' }),
    H('tuer_labor', [4.25, 0.6, -1.2], 'Labor', null, { radius: 1.7, to: 'labor', spawn: 'empfang' }),
    H('tuer_alt', [2.5, 0.6, -3.25], 'Altes Sprechzimmer', null, { radius: 1.7, to: 'wenning_zimmer', spawn: 'empfang' }),
  ],
  npcs: night ? [] : [
    N('henneberger', [-1.6, -2.4], 0, 'kapitel == 1 | kapitel == 4 | kapitel == 6'),
    N('mila', [-3.3, -0.4], 60, 'kapitel == 1 | kapitel == 4 | kapitel == 6'),
    N('engelhardt', [3.3, 2.2], -90, 'kapitel == 6'),
  ],
});

// ---------- Labor (4 x 4 m) ----------
const labor = {
  id: 'labor', name: 'Labor', bounds: [-2, -2, 2, 2],
  atmo: { sky: '#8a8f96', fog: 0.01, ambient: 0.8, music: 'praxis_tag', ambience: 'praxis_betrieb', grade: DAY },
  camera: { mode: 'follow', distance: 2.4 },
  spawns: { default: { pos: [-1.3, 0], dir: 90 }, empfang: { pos: [-1.3, 0], dir: 90 } },
  onEnter: { run: 'betreten', if: '!war_labor | neu_labor' },
  build: [
    ...room(-2, -2, 2, 2, '#62665f', '#5d6062'),
    box([0, 0.45, -1.68], [2.2, 0.9, 0.6], '#74787a'),            // Arbeitsplatte
    box([1.55, 0.9, -1.55], [0.7, 1.8, 0.7], '#d9dde0'),          // Kühlschrank
    box([1.6, 0.4, 1.2], [0.6, 0.8, 0.7], '#3a3d40'),             // Drucker
    box([-0.8, 0.55, 1.96], [0.3, 0.4, 0.03], '#d8d2c2', { collide: false }), // Klemmbrett
    door(-1.96, 0, false),
    point([1.1, 0.5, -1.2], '#dff2ff', 20, 5), amb(1.2), hemi(1.5), point([0, 2.5, 0], '#f4f6ff', 30, 8),
  ],
  hotspots: [
    H('kuehlschrank', [1.25, 0.5, -1.1], 'Medikamentenkühlschrank', 'Ansehen'),
    H('liste', [-0.8, 0.55, 1.8], 'Klemmbrett', 'Lesen'),
    H('drucker', [1.25, 0.5, 1.2], 'Drucker', 'Ansehen'),
    H('arbeitsplatte', [-0.3, 0.6, -1.3], 'Arbeitsplatte', 'Ansehen'),
    H('tuer', [-1.8, 0.6, 0], 'Empfang', null, { radius: 1.7, to: 'empfang', spawn: 'labor', if: 'kapitel != 2' }),
  ],
  npcs: [N('mila', [-0.6, 0.9], 120, 'kapitel == 2')],
};

// ---------- Das alte Sprechzimmer (5 x 5 m) ----------
const alt = {
  id: 'wenning_zimmer', name: 'Das alte Sprechzimmer', bounds: [-2.5, -2.5, 2.5, 2.5],
  atmo: { sky: '#8a8f96', fog: 0.02, ambient: 1.6, music: 'altes_zimmer', ambience: 'praxis_betrieb', grade: { saturation: 0.3, contrast: 1.12 } },
  camera: { mode: 'follow', distance: 2.6 },
  spawns: { default: { pos: [0, 1.7], dir: 180 }, empfang: { pos: [0, 1.7], dir: 180 } },
  onEnter: { run: 'ankunft', once: true },
  build: [
    ...room(-2.5, -2.5, 2.5, 2.5, '#3f3024', '#4a382a'),
    box([0, 0.74, -1.2], [1.8, 0.08, 0.9], '#3a2618'),            // Schreibtisch
    box([-0.7, 0.36, -1.2], [0.4, 0.7, 0.8], '#2e1e14'),
    box([0.7, 0.36, -1.2], [0.4, 0.7, 0.8], '#2e1e14'),
    box([2.2, 1.1, 0], [0.5, 2.2, 3.0], '#33241a'),               // Regal mit Dankeskarten
    box([-2.44, 1.5, -0.5], [0.06, 0.6, 0.9], '#eef4ff', { collide: false, emissive: '#cfe0ff' }), // Röntgenbetrachter
    box([-1.0, 0.18, -0.4], [0.45, 0.36, 0.25], '#5a3a22'),       // Arzttasche
    cyl([0.6, 0.98, -1.3], 0.16, 0.14, '#1d5a44', { r2: 0.1, emissive: '#0e3a2b', collide: false }),
    point([0.6, 0.95, -1.15], '#ffc070', 30, 8), point([-2.0, 1.5, -0.5], '#cfe0ff', 25, 6),
    door(0, 2.46, true),
  ],
  hotspots: [
    H('roentgen', [-2.2, 1.0, -0.5], 'Röntgenbetrachter', 'Ansehen'),
    H('regal', [1.8, 0.5, 0.3], 'Dankeskarten', 'Lesen'),
    H('tasche', [-1.0, 0.3, -0.1], 'Arzttasche', 'Ansehen', { if: 'kapitel == 1 & clue:protokoll' }),
    H('foto', [0.2, 0.6, -0.65], 'Foto auf dem Schreibtisch', 'Ansehen', { if: 'kapitel == 5' }),
    H('tuer', [0, 0.6, 2.25], 'Empfang', null, { radius: 1.7, to: 'empfang', spawn: 'wenning_zimmer', if: 'kapitel != 5' }),
    H('tuer_nacht', [0, 0.6, 2.25], 'Empfang', null, { radius: 1.7, to: 'empfang_nacht', spawn: 'wenning_zimmer', if: 'kapitel == 5' }),
  ],
  npcs: [N('wenning', [0.9, -0.3], 150, 'kapitel == 1 & clue:protokoll')],
};

// ---------- Keller: Archiv (6 x 5 m) ----------
const keller = {
  id: 'keller', name: 'Archiv im Keller', bounds: [-3, -2.5, 3, 2.5],
  atmo: { sky: '#030303', fog: 0.05, ambient: 0.7, music: 'keller', ambience: 'keller_tropfen', grade: { saturation: 0.12, contrast: 1.1 } },
  camera: { mode: 'follow', distance: 2.6 },
  spawns: { default: { pos: [0, 1.7], dir: 180 } },
  onEnter: { run: 'ankunft', once: true },
  build: [
    ...room(-3, -2.5, 3, 2.5, '#3b3a37', '#4a4743'),
    box([-2.6, 1.0, -0.5], [0.5, 2.0, 3.6], '#5b4a36'), box([2.6, 1.0, -0.5], [0.5, 2.0, 3.6], '#5b4a36'),
    box([0, 1.0, -2.2], [3.0, 2.0, 0.5], '#5b4a36'),
    box([0.4, 0.3, 0.2], [0.6, 0.6, 0.6], '#6a5a44'),             // Karteikasten am Boden
    point([0, 2.2, 0], '#ffd9a0', 45, 9, { flicker: 0.1 }), amb(0.7, '#b8b0a0'),
    door(0, 2.46, true),
  ],
  hotspots: [
    H('karteikarten', [0.4, 0.5, 0.7], 'Karteikasten K bis S', 'Durchsehen', { radius: 1.6 }),
    H('regal', [-2.2, 0.6, -0.5], 'Regale', 'Ansehen'),
    H('birne', [0, 1.6, -0.6], 'Glühbirne', 'Ansehen'),
    H('ausgang', [0, 0.6, 2.25], 'Aufzug', 'Rufen lassen', WAGEN),
  ],
  npcs: [N('mila', [-1.2, 1.2], 140, null, { run: 'fahrt#mila_tipp' })],
};

// ---------- Wohnung Frau Sommer (8 x 6 m) ----------
const wohnung = {
  id: 'wohnung_sommer', name: 'Wohnung von Frau Sommer', bounds: [-4, -3, 4, 3],
  atmo: { sky: '#04050a', fog: 0.02, ambient: 0.9, music: 'wohnung', ambience: 'regen_innen', grade: { saturation: 0.25, contrast: 1.1 } },
  camera: { mode: 'follow', distance: 3.0 },
  spawns: { default: { pos: [0, 1.9], dir: 180 } },
  onEnter: { run: 'betreten', if: '!war_wohnung | neu_wohnung' },
  build: [
    ...room(-4, -3, 4, 3, '#5a4a38', '#6a6258'),
    box([-2.5, 0.45, -2.68], [2.6, 0.9, 0.6], '#8a8478'),         // Küchenzeile
    box([-2.2, 0.36, -0.8], [1.0, 0.72, 1.0], WOOD),              // Küchentisch
    box([-3.94, 1.3, -1.6], [0.04, 0.5, 0.35], '#e8e0cc', { collide: false }),  // Kalender
    box([-0.6, 1.4, -2.94], [0.5, 0.4, 0.04], '#c8b890', { collide: false }),   // Foto
    box([0.4, 0.3, -2.6], [0.5, 0.6, 0.4], WOOD),                 // Telefontischchen
    box([2.8, 0.3, -1.2], [1.6, 0.6, 2.2], '#8a7f88'),            // Bett
    cyl([1.5, 0.75, -2.6], 0.05, 1.5, '#3a3028', { collide: false }),
    point([1.5, 1.5, -2.5], '#ffcf90', 35, 8), point([-2.5, 2.2, -1.5], '#fff0d0', 25, 7), amb(0.8, '#c8c0b0'),
    door(0, 2.96, true),
  ],
  hotspots: [
    H('kalender', [-3.7, 0.8, -1.6], 'Küchenkalender', 'Ansehen', { if: 'kapitel == 2' }),
    H('kuechentisch', [-2.2, 0.6, -0.1], 'Küchentisch', 'Ansehen', { if: 'kapitel == 2' }),
    H('foto', [-0.6, 0.9, -2.7], 'Foto an der Wand', 'Ansehen'),
    H('telefon', [0.4, 0.5, -2.2], 'Telefon und Heft', 'Lesen', { if: 'kapitel == 2' }),
    H('bett', [1.9, 0.5, -1.2], 'Bett', 'Ansehen'),
    H('kisten', [0, 0.4, -0.3], 'Umzugskisten', 'Ansehen', { if: 'kapitel == 4' }),
    H('ausgang', [0, 0.6, 2.75], 'Milas Wagen', 'Aufbrechen', WAGEN),
  ],
  npcs: [
    N('dana', [1.5, 0.3], -90, 'kapitel == 2'),
    N('brueckner', [1.2, 2.4], 200, 'kapitel == 2'),
    N('mila', [-1.0, 1.7], 150, null, { run: 'fahrt#mila_tipp' }),
  ],
};

// ---------- Pflegedienst (6 x 5 m) ----------
const pflege = {
  id: 'pflegedienst', name: 'Pflegedienst Sanderau', bounds: [-3, -2.5, 3, 2.5],
  atmo: { sky: '#6a6f76', fog: 0.01, ambient: 0.9, music: 'pflegedienst', ambience: 'strasse_innen', grade: { saturation: 0.22, contrast: 1.1 } },
  camera: { mode: 'follow', distance: 2.8 },
  spawns: { default: { pos: [0, 1.7], dir: 180 } },
  onEnter: { run: 'betreten', if: '!war_pflege | neu_pflege' },
  build: [
    ...room(-3, -2.5, 3, 2.5, '#6a6a64', '#70706c'),
    box([0, 0.74, -1.2], [1.8, 0.08, 0.9], '#8a8a84'), box([-0.7, 0.36, -1.2], [0.3, 0.7, 0.8], '#6a6a66'), box([0.7, 0.36, -1.2], [0.3, 0.7, 0.8], '#6a6a66'),
    box([-2.94, 1.3, -0.5], [0.04, 0.9, 1.4], '#e0dccc', { collide: false }),  // Tourenplan
    box([2.9, 1.2, -1.0], [0.12, 0.7, 0.9], '#3a3d40', { collide: false }),    // Schlüsselkasten
    box([2.5, 0.9, 1.0], [0.5, 1.8, 1.4], '#8a8478'),             // Ordnerregal
    cyl([-1.3, 0.2, -1.0], 0.18, 0.4, '#2b2b2e'),                 // Papierkorb
    point([0, 2.4, 0], '#e8f4ff', 45, 9, { flicker: 0.25 }), amb(1.0), hemi(1.0),
    door(0, 2.46, true),
  ],
  hotspots: [
    H('tourenplan', [-2.7, 0.9, -0.5], 'Tourenplan', 'Lesen'),
    H('schluesselkasten', [2.6, 0.9, -1.0], 'Schlüsselkasten', 'Ansehen'),
    H('ordner', [2.0, 0.5, 1.0], 'Ordner „Abgänge“', 'Lesen', { if: 'kapitel == 2' }),
    H('papierkorb', [-1.3, 0.4, -0.6], 'Papierkorb', 'Ansehen', { if: 'kapitel == 2' }),
    H('tassen', [-0.5, 0.7, -0.6], 'Schreibtisch', 'Ansehen', { if: 'kapitel == 4' }),
    H('telefon_dana', [0.9, 0.3, 0.1], 'Danas Telefon am Boden', 'Ansehen', { if: 'kapitel == 4' }),
    H('ausgang', [0, 0.6, 2.25], 'Milas Wagen', 'Aufbrechen', WAGEN),
  ],
  npcs: [
    N('dana', [0, -1.9], 0, 'kapitel == 2'),
    N('mila', [-1.6, 1.3], 140, null, { run: 'fahrt#mila_tipp' }),
  ],
};

// ---------- Mainkai am Alten Kranen (16 x 8 m, außen) ----------
const mainkai = {
  id: 'mainkai', name: 'Mainkai am Alten Kranen', bounds: [-8, -4, 8, 4],
  atmo: { sky: '#03040a', fog: 0.035, ambient: 0.8, rain: true, music: 'mainkai', ambience: 'regen_aussen', grade: { saturation: 0.15, contrast: 1.12, accent: 1 } },
  camera: { mode: 'follow', distance: 3.4 },
  spawns: { default: { pos: [5.5, 2.5], dir: -90 } },
  onEnter: { run: 'ankunft', once: true },
  build: [
    { type: 'floor', size: [16, 8], pos: [0, 0], color: '#2a2c30', rough: 0.12 },
    { type: 'wall', from: [-8, -4], to: [8, -4], h: 0.5, color: '#3a3a3c' },                 // Kaimauer
    box([4.5, 2.2, -2.2], [2.2, 4.4, 2.2], '#4a443c'), box([4.5, 5.2, -3.4], [0.5, 0.5, 4.5], '#3a342c', { collide: false }), // Kranen
    cyl([-2, 1.6, 0.2], 0.06, 3.2, '#22242a'), point([-2, 3.1, 0.2], '#ffc070', 60, 10, { flicker: 0.08 }),
    cyl([-6.5, 1.6, 0.2], 0.06, 3.2, '#22242a'), point([-6.5, 3.1, 0.2], '#ffc070', 40, 9),
    box([-5, 0.25, 1.4], [1.6, 0.5, 0.5], '#3a3a3c'),                                        // Bank
    box([0, 6, -14], [9, 1.6, 0.6], '#ffb060', { collide: false, emissive: '#ffb060' }),     // Festung, angestrahlt
    amb(0.7, '#8ea0c8'),
  ],
  hotspots: [
    H('kranen', [3.4, 0.6, -1.0], 'Alter Kranen', 'Ansehen'),
    H('wasser', [0, 0.4, -3.5], 'Main', 'Ansehen'),
    H('bank', [-5, 0.5, 1.9], 'Bank', 'Ansehen'),
    H('ausgang', [6.6, 0.6, 3.2], 'Milas Wagen', 'Aufbrechen', WAGEN),
  ],
  npcs: [N('dana', [-1.4, 0.6], 90, 'kapitel == 2')],
};

// ---------- Hauptfriedhof (14 x 10 m, außen) ----------
const friedhof = {
  id: 'friedhof', name: 'Hauptfriedhof', bounds: [-7, -5, 7, 5],
  atmo: { sky: '#7a7e84', fog: 0.03, ambient: 1.3, rain: true, music: 'friedhof', ambience: 'regen_aussen', grade: { saturation: 0.1, contrast: 1.05 } },
  camera: { mode: 'follow', distance: 3.4 },
  spawns: { default: { pos: [0, 3.6], dir: 180 } },
  onEnter: { run: 'ankunft', once: true },
  build: [
    { type: 'floor', size: [14, 10], pos: [0, 0], color: '#6a6a60', rough: 0.5 },
    box([0, 0.35, -2.2], [2.1, 0.7, 0.8], '#3a2a1e'),                                        // Sarg
    box([-1.6, 0.3, -2.9], [0.9, 0.6, 0.3], '#2f4a34'), box([1.6, 0.3, -2.9], [0.9, 0.6, 0.3], '#2f4a34'), // Kränze
    cyl([-5.5, 2.5, -3.5], 0.3, 5, '#2a2622'), cyl([5.5, 2.5, -3.5], 0.3, 5, '#2a2622'), cyl([6, 2.5, 3], 0.3, 5, '#2a2622'),
    box([-3.5, 0.5, -4.2], [0.6, 1.0, 0.2], '#8a8a84'), box([3.5, 0.5, -4.2], [0.6, 1.0, 0.2], '#8a8a84'), // Grabsteine
    amb(2.0, '#d8dce0'), hemi(1.5, '#d8dce0'),
  ],
  hotspots: [
    H('sarg', [0, 0.5, -1.5], 'Sarg', 'Ansehen'),
    H('kraenze', [-1.6, 0.4, -2.3], 'Kränze', 'Lesen'),
    H('ausgang', [0, 0.6, 4.6], 'Milas Wagen', 'Aufbrechen', WAGEN),
  ],
  npcs: [
    N('wenning', [-2.6, -0.8], 60, 'kapitel == 3'),
    N('brandis', [2.6, -0.6], -60, 'kapitel == 3'),
    N('rottmann', [4.6, 1.6], -100, 'kapitel == 3'),
    N('engelhardt', [-5.2, 2.2], 90, 'kapitel == 3'),
    N('dana', [1.2, 2.0], 180, 'kapitel == 3'),
    N('mila', [-0.9, 3.4], 160, 'kapitel == 3', { run: 'fahrt#mila_tipp' }),
  ],
};

// ---------- Büro Rottmann (8 x 6 m) ----------
const rott = {
  id: 'rottmann', name: 'Mainblick Wohnwert, oberstes Stockwerk', bounds: [-4, -3, 4, 3],
  atmo: { sky: '#05070c', fog: 0.015, ambient: 0.9, music: 'rottmann', ambience: 'buero_hoch', grade: { saturation: 0.18, contrast: 1.12, accent: 1 } },
  camera: { mode: 'follow', distance: 3.0 },
  spawns: { default: { pos: [0, 2.0], dir: 180 }, tisch: { pos: [0.3, -1.4], dir: 0 } },
  onEnter: { run: 'betreten', if: '!war_rottmann | neu_rottmann' },
  build: [
    ...room(-4, -3, 4, 3, '#2e2e32', '#3a3c42'),
    box([0, 0.76, -1.6], [2.4, 0.08, 1.1], '#1e1e22'), box([-1.0, 0.36, -1.6], [0.3, 0.72, 1.0], '#18181c'), box([1.0, 0.36, -1.6], [0.3, 0.72, 1.0], '#18181c'),
    box([-2.6, 0.45, 0.6], [1.6, 0.9, 1.2], '#2a2a2e'), box([-2.6, 1.0, 0.6], [1.2, 0.2, 0.8], '#e8f0ff', { collide: false, emissive: '#9fb8e8' }), // Modell
    point([-2.6, 1.5, 0.6], '#cfe0ff', 25, 6),
    box([3.94, 0.5, -1.5], [0.08, 0.6, 0.6], '#55585e', { collide: false }),                 // Tresor
    box([0, 1.6, -2.96], [7.6, 2.4, 0.04], '#1a2434', { collide: false, emissive: '#101a2c' }), // Glasfront
    box([0, 2.0, -9], [5, 1, 0.5], '#ffb060', { collide: false, emissive: '#ffb060' }),      // Festung hinter dem Glas
    point([0.6, 1.1, -1.5], '#ffc070', 28, 7), amb(0.9, '#8ea0c8'),
    door(0, 2.96, true),
  ],
  hotspots: [
    H('modell', [-2.6, 0.8, 1.5], 'Modell des Karrees', 'Ansehen'),
    H('pen', [0.7, 0.8, -0.95], 'Schreibtisch', 'Ansehen', { if: 'kapitel == 3' }),
    H('tresor', [3.6, 0.5, -1.5], 'Tresor', 'Ansehen'),
    H('fenster', [2.0, 1.0, -2.7], 'Glasfront', 'Ansehen'),
    H('rottmann_tot', [0, 0.6, -2.3], 'Rottmann', 'Ansprechen', { if: 'kapitel == 4 & !clue:schuhe_schreibtisch' }),
    H('glaeser', [-0.7, 0.8, -0.95], 'Zwei Gläser', 'Ansehen', { if: 'kapitel == 4' }),
    H('papier', [1.6, 0.2, -0.7], 'Blatt am Boden', 'Lesen', { if: 'kapitel == 4' }),
    H('ausgang', [0, 0.6, 2.75], 'Aufzug', 'Gehen', { ...WAGEN, if: 'kapitel == 3 | clue:schuhe_schreibtisch' }),
  ],
  npcs: [
    N('rottmann', [0, -2.3], 0, 'kapitel == 3'),
    N('mila', [-1.2, 2.0], 150, 'kapitel == 3 | clue:schuhe_schreibtisch', { run: 'fahrt#mila_tipp' }),
  ],
};

// ---------- Seniorenresidenz, Zimmer von Helga Wenning (5 x 4 m) ----------
const residenz = {
  id: 'residenz', name: 'Haus Marienhöhe, Zimmer vierzehn', bounds: [-2.5, -2, 2.5, 2],
  atmo: { sky: '#05060a', fog: 0.02, ambient: 0.8, music: 'residenz', ambience: 'heim_flur', grade: { saturation: 0.25, contrast: 1.08 } },
  camera: { mode: 'follow', distance: 2.5 },
  spawns: { default: { pos: [0, 1.3], dir: 180 } },
  onEnter: { run: 'ankunft', once: true },
  build: [
    ...room(-2.5, -2, 2.5, 2, '#6a5e50', '#7a746a'),
    box([1.5, 0.3, -1.0], [1.0, 0.6, 2.0], '#9a9aa0'),            // Bett
    box([0.6, 0.3, -1.7], [0.4, 0.6, 0.4], WOOD),                 // Nachttisch
    box([-1.2, 0.3, -0.9], [0.7, 0.6, 0.7], '#6a4a3a', { collide: false }),  // Sessel
    box([-2.44, 1.3, 0.3], [0.04, 0.5, 0.4], '#c8b890', { collide: false }), // Hochzeitsfoto
    point([0.6, 0.9, -1.6], '#ffcf90', 14, 5), point([0, 0.1, 1.9], '#fff4d8', 8, 3), amb(0.7, '#b8b0c0'),
    door(0, 1.96, true),
  ],
  hotspots: [
    H('nachttisch', [0.5, 0.5, -1.2], 'Nachttisch', 'Ansehen'),
    H('hochzeitsfoto', [-2.2, 0.8, 0.3], 'Foto an der Wand', 'Ansehen'),
    H('ausgang', [0, 0.6, 1.75], 'Milas Wagen', 'Aufbrechen', WAGEN),
  ],
  npcs: [
    N('helga', [-1.2, -0.9], 90, null, { fixed: true }),
    N('mila', [1.2, 1.2], 200, null, { run: 'fahrt#mila_tipp' }),
  ],
};

// Seit dem 27.12.2026 sind alle Schauplätze in Blender gebaut. Ohne --graukasten schreibt dieses Skript nichts, damit es sie nicht überschreibt.
const alle = [sz(false), sz(true), em(false), em(true), labor, alt, keller, wohnung, pflege, mainkai, friedhof, rott, residenz];
if (!process.argv.includes('--graukasten')) console.log('Überholt: Die Räume kommen aus tools/blender/. Mit --graukasten <ordner> gibt es die alten Fassungen.');
else for (const s of alle) {
  const lines = ['{'];
  const keys = Object.keys(s);
  keys.forEach((k, i) => {
    const v = s[k], end = i < keys.length - 1 ? ',' : '';
    if (Array.isArray(v) && v.length && typeof v[0] === 'object') lines.push(`  "${k}": [\n${v.map((x) => `    ${JSON.stringify(x)}`).join(',\n')}\n  ]${end}`);
    else lines.push(`  "${k}": ${JSON.stringify(v)}${end}`);
  });
  lines.push('}');
  writeFileSync(join(out, `${s.id}.json`), lines.join('\n') + '\n');
  console.log(s.id);
}

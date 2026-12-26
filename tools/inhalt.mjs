// Gemeinsames Einlesen aller Inhalte für die Werkzeuge (Prüfung, Sprachliste).
import { readFileSync, readdirSync, existsSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { parseScript, voicePath } from '../src/game/script.js';

export const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
export const at = (...p) => join(ROOT, ...p);
const json = (p, fallback) => (existsSync(at(p)) ? JSON.parse(readFileSync(at(p), 'utf8')) : fallback);
const dir = (p, ext) => (existsSync(at(p)) ? readdirSync(at(p)).filter((f) => f.endsWith(ext)).map((f) => f.slice(0, -ext.length)) : []);

export function loadContent() {
  const c = {
    cfg: json('content/game.json', {}),
    characters: json('content/characters.json', {}),
    clues: json('content/clues.json', {}),
    deductions: json('content/deductions.json', []),
    scenes: {}, scripts: {}, cutscenes: {},
  };
  for (const id of dir('content/scenes', '.json')) c.scenes[id] = json(`content/scenes/${id}.json`);
  for (const id of dir('content/cutscenes', '.json')) c.cutscenes[id] = json(`content/cutscenes/${id}.json`);
  for (const id of dir('content/scripts', '.noir')) c.scripts[id] = parseScript(readFileSync(at(`content/scripts/${id}.noir`), 'utf8'), id);
  return c;
}

/** Alle Sprechzeilen aus Drehbüchern und Zwischensequenzen, jede nur einmal. */
export function allLines(c) {
  const seen = new Map();
  const add = (speaker, text, mood, where) => {
    const key = voicePath(speaker, text);
    if (!seen.has(key)) seen.set(key, { key, speaker, text, mood: mood ?? null, where });
  };
  for (const s of Object.values(c.scripts)) for (const n of Object.values(s.nodes)) for (const st of n.steps) if (st.t === 'say') add(st.speaker, st.text, st.mood, st.where);
  for (const [id, cs] of Object.entries(c.cutscenes)) for (const shot of cs.shots ?? []) for (const l of shot.lines ?? []) add(l.speaker, l.text, l.mood, `cutscene ${id}`);
  return [...seen.values()];
}

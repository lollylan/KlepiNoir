// Prüft alle Inhalte auf tote Verweise und Tippfehler: node tools/pruefe.mjs
// Fehler = das Spiel würde an der Stelle hängen. Hinweis = fehlt noch, läuft aber (Bilder, Ton, Modelle).
import { existsSync, readFileSync } from 'node:fs';
import { loadContent, allLines, at } from './inhalt.mjs';
import { COMMANDS } from '../src/game/script.js';

const c = loadContent();
const errors = [], notes = [];
const koerper = existsSync(at('assets/img/figuren/koerper.json')) ? JSON.parse(readFileSync(at('assets/img/figuren/koerper.json'), 'utf8')) : {};
const err = (m) => errors.push(m), note = (m) => notes.push(m);
const used = new Set();

function nodeExists(ref, base) {
  if (ref === 'END') return true;
  const [file, node] = ref.includes('#') ? ref.split('#') : [base, ref];
  used.add(`${file}#${node}`);
  return Boolean(c.scripts[file]?.nodes[node]);
}
const needNode = (ref, base, where) => { if (!nodeExists(ref, base)) err(`${where}: Knoten "${ref}" gibt es nicht`); };
const needClue = (id, where) => { if (id !== '*' && !c.clues[id]) err(`${where}: Hinweis "${id}" fehlt in clues.json`); };
const needChar = (sp, where) => { if (!c.characters[sp.toLowerCase()]) err(`${where}: Figur "${sp}" fehlt in characters.json`); };
const condClues = (cond, where) => { if (/[()]/.test(cond ?? '')) err(`${where}: Klammern in der Bedingung "${cond}" kennt das Format nicht`); for (const m of (cond ?? '').matchAll(/clue:([\w-]+)/g)) needClue(m[1], where); };

for (const [name, s] of Object.entries(c.scripts)) {
  s.errors.forEach((e) => err(e));
  for (const n of Object.values(s.nodes)) {
    for (const st of n.steps) {
      condClues(st.if, st.where);
      if (st.t === 'say') { needChar(st.speaker, st.where); continue; }
      if (!COMMANDS.includes(st.cmd) && st.cmd !== 'ambience') err(`${st.where}: unbekannter Befehl @${st.cmd}`);
      if (st.cmd === 'goto') needNode(st.args, name, st.where);
      if (st.cmd === 'if') { const m = st.args.match(/->\s*(\S+)$/); if (!m) err(`${st.where}: @if braucht "-> ziel"`); else needNode(m[1], name, st.where); condClues(st.args, st.where); }
      if (st.cmd === 'clue') needClue(st.args, st.where);
      if (st.cmd === 'person' && !c.characters[st.args]) err(`${st.where}: Figur "${st.args}" fehlt`);
      if (st.cmd === 'cutscene' && !c.cutscenes[st.args]) err(`${st.where}: Zwischensequenz "${st.args}" fehlt`);
      if (st.cmd === 'chapter' && !c.cfg.chapters?.[st.args]) err(`${st.where}: Kapitel "${st.args}" fehlt in game.json`);
      if (st.cmd === 'scene') {
        const [id, spawn] = st.args.split(/\s+/);
        if (!c.scenes[id]) err(`${st.where}: Schauplatz "${id}" fehlt`);
        else if (spawn && !c.scenes[id].spawns?.[spawn] && !c.scenes[id].model) err(`${st.where}: Startpunkt "${spawn}" fehlt in ${id}`);
      }
    }
    for (const ch of n.choices) { needNode(ch.to, name, `${name}#${n.id}`); condClues(ch.if, `${name}#${n.id}`); }
    for (const p of n.present) { needNode(p.to, name, `${name}#${n.id}`); needClue(p.clue, `${name}#${n.id}`); }
  }
}

for (const [id, sc] of Object.entries(c.scenes)) {
  const w = `Schauplatz ${id}`;
  if (!c.scripts[id] && (sc.hotspots?.length || sc.npcs?.length)) err(`${w}: content/scripts/${id}.noir fehlt`);
  const enter = typeof sc.onEnter === 'string' ? sc.onEnter : sc.onEnter?.run;
  if (enter) needNode(enter, id, w);
  for (const h of sc.hotspots ?? []) {
    if (h.to && !h.run) { if (!c.scenes[h.to]) err(`${w}: Ziel "${h.to}" von ${h.id} fehlt`); } else needNode(h.run ?? h.id, id, `${w}, ${h.id}`);
    condClues(h.if, w);
  }
  if (sc.lightmap && !existsSync(at(sc.lightmap.map))) note(`${w}: Lichtkarte ${sc.lightmap.map} fehlt noch`);
  if (sc.model && !sc.lightmap) note(`${w}: keine Lichtkarte gebacken`);
  for (const it of [...(sc.build ?? []), ...(sc.npcs ?? []), ...(sc.zones ?? []), ...(sc.varianten ?? [])]) condClues(it.if, w);
  for (const c0 of Object.values(sc.parts ?? {})) condClues(c0, w);
  for (const z of sc.zones ?? []) needNode(z.run, id, w);
  for (const it of [...(sc.build ?? []).filter((x) => x.type === 'figur'), ...(sc.npcs ?? [])]) { const k = it.look ?? it.id; if (!koerper[k]) note(`${w}: Ganzkörperbild "${k}" fehlt noch`); }
  for (const n of sc.npcs ?? []) {
    needNode(n.run ?? n.id, id, `${w}, ${n.id}`);
    if (!c.characters[n.character ?? n.id]) err(`${w}: Figur "${n.character ?? n.id}" fehlt`);
  }
  if (sc.model && !existsSync(at(sc.model))) note(`${w}: Modell ${sc.model} fehlt noch`);
  for (const it of sc.build ?? []) if (it.type === 'prop' && !existsSync(at(it.model))) note(`${w}: Modell ${it.model} fehlt noch`);
  for (const kind of ['music', 'ambience']) if (sc.atmo?.[kind] && !existsSync(at(`assets/${kind}/${sc.atmo[kind]}.mp3`))) note(`${w}: ${kind} "${sc.atmo[kind]}" fehlt noch`);
}

for (const d of c.deductions) {
  d.from.forEach((id) => needClue(id, `Schluss ${d.id}`));
  if (d.clue) needClue(d.clue, `Schluss ${d.id}`);
  if (!d.tip) note(`Schluss ${d.id}: Tipp fehlt noch`);
  if (d.run) needNode(d.run, null, `Schluss ${d.id}`);
}
for (const [id, cs] of Object.entries(c.cutscenes)) {
  for (const shot of cs.shots ?? []) {
    for (const l of shot.lines ?? []) needChar(l.speaker, `Zwischensequenz ${id}`);
    const media = shot.video ?? shot.image;
    if (media && !existsSync(at(media))) note(`Zwischensequenz ${id}: ${media} fehlt noch`);
  }
}
const st = c.cfg.start ?? {};
if (!c.scenes[st.scene]) err(`game.json: Startschauplatz "${st.scene}" fehlt`);
if (st.cutscene && !c.cutscenes[st.cutscene]) err(`game.json: Start-Zwischensequenz "${st.cutscene}" fehlt`);
for (const [id, cl] of Object.entries(c.clues)) if (cl.image && !existsSync(at(cl.image))) note(`Hinweis ${id}: ${cl.image} fehlt noch`);
for (const [id, ch] of Object.entries(c.characters)) {
  for (const p of [ch.portrait, ch.model, ch.billboard, ...Object.values(ch.portraits ?? {})]) if (p && !existsSync(at(p))) note(`Figur ${id}: ${p} fehlt noch`);
}

// Knoten, auf die nichts zeigt (häufig ein Tippfehler im Namen)
for (const [name, s] of Object.entries(c.scripts)) for (const id of Object.keys(s.nodes)) if (!used.has(`${name}#${id}`)) note(`Drehbuch ${name}: Knoten "${id}" wird nirgends aufgerufen`);

const lines = allLines(c);
const words = lines.reduce((n, l) => n + l.text.split(/\s+/).length, 0);
const voiced = lines.filter((l) => existsSync(at(`assets/voice/${l.key}.mp3`))).length;
const per = {};
for (const l of lines) per[l.speaker] = (per[l.speaker] ?? 0) + 1;

console.log(`${Object.keys(c.scenes).length} Schauplätze, ${Object.keys(c.scripts).length} Drehbücher, ${Object.keys(c.cutscenes).length} Zwischensequenzen, ${Object.keys(c.clues).length} Hinweise, ${c.deductions.length} Schlüsse`);
console.log(`${lines.length} Sprechzeilen, ${words} Wörter (gesprochen etwa ${Math.round(words / 140)} min), vertont: ${voiced}`);
console.log(`Zeilen je Figur: ${Object.entries(per).map(([k, v]) => `${k} ${v}`).join(', ')}`);
if (notes.length) console.log(`\nHinweise (${notes.length}):\n  ${notes.join('\n  ')}`);
if (errors.length) { console.error(`\nFehler (${errors.length}):\n  ${errors.join('\n  ')}`); process.exit(1); }
console.log('\nKeine Fehler.');

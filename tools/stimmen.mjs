// Sprachliste: node tools/stimmen.mjs
// Schreibt produktion/stimmen/offen.json (Zeilen ohne Aufnahme, für tools/tts.py) und
// assets/voice/index.json (welche Aufnahmen es gibt; das liest das Spiel). Nennt verwaiste Aufnahmen.
import { existsSync, mkdirSync, readdirSync, writeFileSync } from 'node:fs';
import { loadContent, allLines, at } from './inhalt.mjs';

const c = loadContent();
const lines = allLines(c);
const wanted = new Set(lines.map((l) => l.key));
const have = [];
if (existsSync(at('assets/voice'))) {
  for (const sp of readdirSync(at('assets/voice'), { withFileTypes: true })) {
    if (!sp.isDirectory()) continue;
    for (const f of readdirSync(at('assets/voice', sp.name))) if (f.endsWith('.mp3')) have.push(`${sp.name}/${f.slice(0, -4)}`);
  }
}
const haveSet = new Set(have);
const open = lines.filter((l) => !haveSet.has(l.key)).map((l) => ({ ...l, voice: c.characters[l.speaker.toLowerCase()]?.voice ?? l.speaker.toLowerCase() }));
const orphans = have.filter((k) => !wanted.has(k));

mkdirSync(at('produktion/stimmen'), { recursive: true });
writeFileSync(at('produktion/stimmen/offen.json'), JSON.stringify(open, null, 1));
writeFileSync(at('assets/voice/index.json'), JSON.stringify(have.filter((k) => wanted.has(k)).sort()));

console.log(`${lines.length} Zeilen, ${lines.length - open.length} vertont, ${open.length} offen.`);
const per = {};
for (const l of open) per[l.voice] = (per[l.voice] ?? 0) + 1;
if (open.length) console.log(`Offen je Stimme: ${Object.entries(per).map(([k, v]) => `${k} ${v}`).join(', ')}`);
if (orphans.length) console.log(`Verwaist (Text geändert oder gestrichen, kann weg):\n  ${orphans.map((k) => `assets/voice/${k}.mp3`).join('\n  ')}`);

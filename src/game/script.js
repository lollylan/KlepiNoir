// Parser für die .noir-Drehbücher (Dialoge, Untersuchungen, Ereignisse) und Auswertung von Bedingungen.
// Läuft im Browser und in Node (tools/), deshalb ohne DOM und ohne Importe.
// Format: siehe docs/INHALT-FORMAT.md

/** Stabiler Schlüssel einer Sprechzeile. Aus Sprecher und Text, damit Umsortieren keine Aufnahme entwertet. */
export function lineId(speaker, text) {
  const s = `${speaker}|${text.replace(/\s+/g, ' ').trim()}`;
  let h1 = 0xdeadbeef, h2 = 0x41c6ce57;
  for (let i = 0; i < s.length; i++) {
    const c = s.charCodeAt(i);
    h1 = Math.imul(h1 ^ c, 2654435761);
    h2 = Math.imul(h2 ^ c, 1597334677);
  }
  h1 = Math.imul(h1 ^ (h1 >>> 16), 2246822507) ^ Math.imul(h2 ^ (h2 >>> 13), 3266489909);
  h2 = Math.imul(h2 ^ (h2 >>> 16), 2246822507) ^ Math.imul(h1 ^ (h1 >>> 13), 3266489909);
  return (h2 >>> 0).toString(16).padStart(8, '0') + (h1 >>> 0).toString(16).padStart(8, '0');
}

export const voicePath = (speaker, text) => `${speaker.toLowerCase()}/${lineId(speaker, text)}`;

const SAY = /^([A-ZÄÖÜ][A-ZÄÖÜ0-9_]*)(?:\s*\[([^\]]+)\])?:\s*(.+)$/;
const OPTS = /\{([^}]*)\}/g;

function takeOptions(line) {
  const o = {};
  const rest = line.replace(OPTS, (_, body) => {
    const b = body.trim();
    if (b === 'once') o.once = true;
    else if (b.startsWith('if ')) o.if = b.slice(3).trim();
    else throw new Error(`Unbekannte Option {${b}}`);
    return '';
  }).trim();
  return [rest, o];
}

/** @returns {{name:string, nodes:Record<string, any>, errors:string[]}} */
export function parseScript(src, name = '?') {
  const nodes = {};
  const errors = [];
  let node = null;
  let lastSay = null;
  src.split(/\r?\n/).forEach((raw, i) => {
    const where = `${name}:${i + 1}`;
    let line = raw.trim();
    if (!line || line.startsWith('#')) { lastSay = null; return; }
    try {
      if (line.startsWith('===')) {
        const id = line.replace(/=/g, '').trim();
        if (!id) throw new Error('Knoten ohne Namen');
        if (nodes[id]) throw new Error(`Knoten "${id}" doppelt`);
        node = nodes[id] = { id, steps: [], choices: [], present: [] };
        lastSay = null;
        return;
      }
      if (!node) throw new Error('Zeile vor dem ersten Knoten (=== name)');
      let o;
      [line, o] = takeOptions(line);
      if (line.startsWith('*')) {
        const m = line.slice(1).match(/^(.*?)\s*->\s*(\S+)$/);
        if (!m) throw new Error('Auswahl braucht "* Text -> ziel"');
        node.choices.push({ text: m[1].trim(), to: m[2], ...o });
        lastSay = null;
      } else if (line.startsWith('?')) {
        const m = line.slice(1).match(/^\s*(\S+)\s*->\s*(\S+)$/);
        if (!m) throw new Error('Beweis braucht "? hinweis -> ziel"');
        node.present.push({ clue: m[1], to: m[2], ...o });
        lastSay = null;
      } else if (line.startsWith('@')) {
        const [cmd, ...rest] = line.slice(1).split(/\s+/);
        node.steps.push({ t: 'cmd', cmd, args: rest.join(' '), ...o, where });
        lastSay = null;
      } else {
        const m = line.match(SAY);
        if (m) {
          lastSay = { t: 'say', speaker: m[1], mood: m[2] ?? null, text: m[3].trim(), ...o, where };
          node.steps.push(lastSay);
        } else if (lastSay) {
          lastSay.text += ` ${line}`; // Fortsetzungszeile
        } else {
          throw new Error(`Nicht verstanden: "${line}"`);
        }
      }
    } catch (e) {
      errors.push(`${where}: ${e.message}`);
    }
  });
  return { name, nodes, errors };
}

const CMP = /^([\w.:-]+)\s*(>=|<=|==|!=|>|<)\s*(-?\d+)$/;

/** Bedingung auswerten: "a & !b | clue:zettel & zaehler >= 2". "|" bindet schwächer als "&". */
export function evalCond(cond, state) {
  if (!cond) return true;
  const term = (t) => {
    t = t.trim();
    if (t.startsWith('!')) return !term(t.slice(1));
    const m = t.match(CMP);
    if (m) {
      const a = Number(state.flags[m[1]] ?? 0), b = Number(m[3]);
      return { '>=': a >= b, '<=': a <= b, '==': a === b, '!=': a !== b, '>': a > b, '<': a < b }[m[2]];
    }
    if (t.startsWith('clue:')) return state.clues.includes(t.slice(5));
    if (t.startsWith('seen:')) return state.seen.includes(t.slice(5));
    return Boolean(state.flags[t]);
  };
  return cond.split('|').some((part) => part.split('&').every(term));
}

/** "@set name", "@set name = 3", "@set name += 1" */
export function applySet(args, state) {
  const m = args.match(/^([\w.:-]+)\s*(?:(=|\+=|-=)\s*(.+))?$/);
  if (!m) throw new Error(`@set ${args}`);
  const [, key, op, val] = m;
  const num = (v) => (v === 'true' ? true : v === 'false' ? false : Number.isNaN(Number(v)) ? v : Number(v));
  if (!op) state.flags[key] = true;
  else if (op === '=') state.flags[key] = num(val.trim());
  else state.flags[key] = Number(state.flags[key] ?? 0) + (op === '+=' ? 1 : -1) * Number(val);
}

export const COMMANDS = ['set', 'clue', 'person', 'goal', 'goto', 'end', 'if', 'scene', 'cutscene', 'music', 'sfx', 'wait', 'chapter', 'save', 'credits', 'fade', 'look'];

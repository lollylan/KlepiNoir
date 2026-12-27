// Notizbuch: Hinweise, Personen, Schlussfolgerungen. Zwei Hinweise lassen sich zu einem Schluss verknüpfen.
import { url } from '../engine/assets.js';
import { evalCond } from './script.js';

const $ = (id) => document.getElementById(id);
const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text !== undefined) e.textContent = text; return e; };

export function createNotebook(game) {
  const root = $('notebook'), list = $('nb-list'), detail = $('nb-detail'), tabs = $('nb-tabs'), hint = $('nb-hint'), tipBtn = $('nb-tip');
  let tab = 'clues', selected = null, linking = null, picking = null, prevMode = 'play', marked = [];

  const TABS = [['clues', 'Hinweise'], ['persons', 'Personen'], ['deductions', 'Schlüsse']];
  tabs.replaceChildren(...TABS.map(([id, label]) => {
    const b = el('button', '', label);
    b.type = 'button'; b.dataset.tab = id;
    b.addEventListener('click', () => { tab = id; selected = null; linking = null; marked = []; say(''); render(); });
    return b;
  }));
  $('nb-close').addEventListener('click', () => close(null));
  tipBtn.addEventListener('click', giveTip);

  const isConclusion = (id) => game.data.deductions.some((x) => x.clue === id);
  const nameOf = (id) => `„${(game.data.clues[id]?.name ?? id).replace(/[„“]/g, '')}“`;

  /** Schlüsse, die mit den vorhandenen Hinweisen jetzt möglich sind; was die Handlung weiterbringt, zuerst. */
  function openLinks() {
    const st = game.state.get();
    const open = game.data.deductions.filter((x) => !st.deductions.includes(x.id) && x.from.every((id) => st.clues.includes(id)) && evalCond(x.if, st));
    const first = (x) => Boolean(x.wichtig && evalCond(x.wichtig, st));
    return [...open.filter(first), ...open.filter((x) => !first(x))];
  }

  /** Fußzeile: Meldung, oder in Ruhe der Stand der offenen Verknüpfungen. */
  function say(text) {
    const n = openLinks().length;
    hint.classList.toggle('ruhig', !text);
    hint.textContent = text || (picking ? '' : n === 0 ? 'Im Moment lässt sich nichts verknüpfen.' : n === 1 ? 'Eine Verknüpfung ist gerade möglich.' : `${n} Verknüpfungen sind gerade möglich.`);
  }

  /** Drei Stufen je Schluss: Denkanstoß, ein Hinweis, beide Hinweise. Der Stand liegt im Spielstand. */
  function giveTip() {
    const st = game.state.get(), next = openLinks()[0];
    linking = null; marked = [];
    if (!next) { say('Dir fehlt noch ein Hinweis. Sieh dich weiter um und sprich mit den Leuten.'); render(); return; }
    const step = st.tips[next.id] = Math.min((st.tips[next.id] ?? 0) + 1, 3);
    const [a, b] = next.from;
    tab = 'clues';
    if (step === 1) say(next.tip ?? 'Zwei deiner Hinweise gehören zusammen.');
    else {
      selected = a; marked = step === 2 ? [a] : [a, b];
      if (step === 3) linking = a;
      say(step === 2 ? `${nameOf(a)} gehört dazu. Was passt dazu?` : `Verknüpfe ${nameOf(a)} mit ${nameOf(b)}. Wähle in der Liste den markierten Hinweis.`);
    }
    game.state.save();
    render();
    list.querySelector(step === 3 ? '.tipp:not(.sel)' : '.sel')?.scrollIntoView({ block: 'nearest' });
  }

  function entries() {
    const st = game.state.get(), d = game.data;
    if (tab === 'clues') return [...st.clues.filter(isConclusion), ...st.clues.filter((id) => !isConclusion(id))].map((id) => ({ id, ...(d.clues[id] ?? { name: id, text: '' }) }));
    if (tab === 'persons') return st.persons.filter((id) => d.characters[id] && !d.characters[id].hidden).map((id) => ({ id, ...d.characters[id], image: d.characters[id].portrait }));
    return st.deductions.map((id) => ({ id, ...(d.deductions.find((x) => x.id === id) ?? { name: id }) }));
  }

  function tryLink(a, b) {
    const st = game.state.get();
    const pair = game.data.deductions.find((x) => x.from.includes(a) && x.from.includes(b) && a !== b);
    const hit = pair && evalCond(pair.if, st) ? pair : null;
    linking = null; marked = [];
    if (!hit) {
      game.audio.sfx('deny');
      const partner = [a, b].find((id) => openLinks().some((x) => x.from.includes(id)));
      say(pair ? 'Da ist etwas dran. Aber noch weißt du nicht, was es bedeutet.'
        : partner ? `Das passt nicht zusammen. ${nameOf(partner)} gehört aber zu einem anderen Hinweis.`
          : 'Das passt nicht zusammen. Für beide gibt es im Moment kein Gegenstück.');
      return;
    }
    if (st.deductions.includes(hit.id)) { say('Diesen Schluss hast du schon gezogen.'); return; }
    st.deductions.push(hit.id);
    if (hit.set) st.flags[hit.set] = true;
    if (hit.clue) game.state.addClue(hit.clue);
    game.audio.sfx('clue');
    game.state.save();
    game.world.refresh();
    if (hit.run) { close(null); game.dialogue.run(hit.run); return; }
    tab = 'deductions'; selected = hit.id; render();
    say('Neuer Schluss.');
  }

  function render() {
    const st = game.state.get();
    [...tabs.children].forEach((b) => b.setAttribute('aria-selected', b.dataset.tab === tab));
    tabs.hidden = Boolean(picking);
    const items = entries();
    if (!items.some((i) => i.id === selected)) selected = items[0]?.id ?? null;
    tipBtn.hidden = Boolean(picking) || tab === 'persons';
    const step = st.tips[openLinks()[0]?.id] ?? 0;
    tipBtn.textContent = ['Tipp', 'Genauerer Tipp', 'Lösung zeigen', 'Lösung zeigen'][step];
    const split = tab === 'clues' && items.some((i) => isConclusion(i.id));
    list.replaceChildren(...items.flatMap((it, i) => {
      const b = el('button', it.id === selected ? 'sel' : '', it.name);
      b.type = 'button';
      if (linking === it.id) b.classList.add('linking');
      if (marked.includes(it.id)) b.classList.add('tipp');
      b.addEventListener('click', () => {
        if (linking && linking !== it.id) return tryLink(linking, it.id), render();
        selected = it.id; marked = []; say(''); render();
      });
      const head = split && (i === 0 || isConclusion(items[i - 1].id) !== isConclusion(it.id));
      return head ? [el('h3', '', isConclusion(it.id) ? 'Eigene Schlüsse' : 'Hinweise'), b] : [b];
    }));
    const it = items.find((i) => i.id === selected);
    detail.replaceChildren();
    if (!it) {
      detail.append(el('p', 'empty', { clues: 'Noch keine Hinweise. Sieh dich um.', persons: 'Noch niemandem begegnet.', deductions: 'Noch keine Schlüsse. Verknüpfe unter „Hinweise“ zwei, die zusammengehören.' }[tab]));
    } else {
      detail.append(el('h3', '', it.name));
      if (it.role) detail.append(el('p', 'role', it.role));
      if (it.image) { const img = el('img'); img.src = url(it.image); img.alt = ''; img.addEventListener('error', () => img.remove()); detail.append(img); }
      detail.append(el('p', '', it.text ?? it.about ?? ''));
      for (const f of it.facts ?? []) if (evalCond(f.if, st)) detail.append(el('p', 'fact', f.text));
      if (tab === 'clues') {
        const b = el('button', 'action', picking ? 'Diesen Hinweis vorlegen' : linking === it.id ? 'Verknüpfen abbrechen' : 'Mit einem anderen Hinweis verknüpfen');
        b.type = 'button';
        b.addEventListener('click', () => {
          if (picking) return close(it.id);
          linking = linking === it.id ? null : it.id;
          marked = [];
          say(linking ? 'Wähle in der Liste den zweiten Hinweis. Auch eigene Schlüsse lassen sich verknüpfen.' : '');
          render();
        });
        detail.append(b);
      }
    }
  }

  function open() {
    if (!root.hidden) return;
    prevMode = game.setMode('notebook');
    root.hidden = false; marked = []; say(picking ? 'Welchen Hinweis legst du vor?' : '');
    render();
  }
  function close(result) {
    if (root.hidden) return;
    root.hidden = true; linking = null;
    game.setMode(prevMode);
    if (picking) { const p = picking; picking = null; p(result); }
  }

  return {
    open, close: () => close(null),
    get isOpen() { return !root.hidden; },
    /** Für "Beweis vorlegen": liefert die id des gewählten Hinweises oder null. */
    pickClue() {
      return new Promise((resolve) => { picking = resolve; tab = 'clues'; open(); });
    },
  };
}

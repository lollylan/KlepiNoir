// Notizbuch: Hinweise, Personen, Schlussfolgerungen. Zwei Hinweise lassen sich zu einem Schluss verknüpfen.
import { url } from '../engine/assets.js';
import { evalCond } from './script.js';

const $ = (id) => document.getElementById(id);
const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text !== undefined) e.textContent = text; return e; };

export function createNotebook(game) {
  const root = $('notebook'), list = $('nb-list'), detail = $('nb-detail'), tabs = $('nb-tabs'), hint = $('nb-hint');
  let tab = 'clues', selected = null, linking = null, picking = null, prevMode = 'play';

  const TABS = [['clues', 'Hinweise'], ['persons', 'Personen'], ['deductions', 'Schlüsse']];
  tabs.replaceChildren(...TABS.map(([id, label]) => {
    const b = el('button', '', label);
    b.type = 'button'; b.dataset.tab = id;
    b.addEventListener('click', () => { tab = id; selected = null; linking = null; render(); });
    return b;
  }));
  $('nb-close').addEventListener('click', () => close(null));

  function entries() {
    const st = game.state.get(), d = game.data;
    if (tab === 'clues') return st.clues.map((id) => ({ id, ...(d.clues[id] ?? { name: id, text: '' }) }));
    if (tab === 'persons') return st.persons.filter((id) => d.characters[id] && !d.characters[id].hidden).map((id) => ({ id, ...d.characters[id], image: d.characters[id].portrait }));
    return st.deductions.map((id) => ({ id, ...(d.deductions.find((x) => x.id === id) ?? { name: id }) }));
  }

  function tryLink(a, b) {
    const st = game.state.get();
    const hit = game.data.deductions.find((x) => x.from.includes(a) && x.from.includes(b) && a !== b && evalCond(x.if, st));
    linking = null;
    if (!hit) { game.audio.sfx('deny'); hint.textContent = 'Das passt nicht zusammen.'; return; }
    if (st.deductions.includes(hit.id)) { hint.textContent = 'Diesen Schluss hast du schon gezogen.'; return; }
    st.deductions.push(hit.id);
    if (hit.set) st.flags[hit.set] = true;
    if (hit.clue) game.state.addClue(hit.clue);
    game.audio.sfx('clue');
    game.state.save();
    game.world.refresh();
    if (hit.run) { close(null); game.dialogue.run(hit.run); return; }
    tab = 'deductions'; selected = hit.id; render();
    hint.textContent = 'Neuer Schluss.';
  }

  function render() {
    const st = game.state.get();
    [...tabs.children].forEach((b) => b.setAttribute('aria-selected', b.dataset.tab === tab));
    tabs.hidden = Boolean(picking);
    const items = entries();
    if (!items.some((i) => i.id === selected)) selected = items[0]?.id ?? null;
    list.replaceChildren(...items.map((it) => {
      const b = el('button', it.id === selected ? 'sel' : '', it.name);
      b.type = 'button';
      if (linking === it.id) b.classList.add('linking');
      b.addEventListener('click', () => {
        if (linking && linking !== it.id) return tryLink(linking, it.id), render();
        selected = it.id; hint.textContent = ''; render();
      });
      return b;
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
          hint.textContent = linking ? 'Wähle links den zweiten Hinweis.' : '';
          render();
        });
        detail.append(b);
      }
    }
  }

  function open() {
    if (!root.hidden) return;
    prevMode = game.setMode('notebook');
    root.hidden = false; hint.textContent = picking ? 'Welchen Hinweis legst du vor?' : '';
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

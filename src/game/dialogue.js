// Führt .noir-Drehbücher aus: Sprechzeilen mit Stimme, Auswahl, Beweis vorlegen, Befehle.
import { loadText, url } from '../engine/assets.js';
import { parseScript, evalCond, applySet } from './script.js';

const $ = (id) => document.getElementById(id);

export function createDialogue(game) {
  const box = $('dialogue'), nameEl = $('dlg-name'), textEl = $('dlg-text'), listEl = $('dlg-choices'), portrait = $('dlg-portrait'), more = $('dlg-more');
  const scripts = new Map();
  let typing = null;     // { text, shown, voiced }
  let advance = null;    // Auflöser für "weiter"
  let menu = null;       // { items, index, resolve }
  let running = false;
  const verlauf = [];    // gesprochene Zeilen zum Zurückblättern

  function getScript(name) {
    if (!scripts.has(name)) {
      scripts.set(name, loadText(`content/scripts/${name}.noir`).then((src) => {
        const s = parseScript(src, name);
        s.errors.forEach((e) => console.error(`Drehbuch ${e}`));
        return s;
      }));
    }
    return scripts.get(name);
  }

  const wait = (s) => new Promise((r) => setTimeout(r, s * 1000));
  const waitAdvance = () => new Promise((r) => { advance = r; });

  async function say(step) {
    const ch = game.data.characters[step.speaker.toLowerCase()] ?? { name: step.speaker };
    const thought = step.mood === 'gedanke';
    game.state.addPerson(step.speaker.toLowerCase());
    const da = game.world.npc(step.speaker.toLowerCase()); // Wer spricht und im Raum steht, kommt ins Bild
    if (da) game.camera.setFocus(da.pos);
    nameEl.textContent = thought ? `${ch.name} denkt` : ch.name;
    nameEl.style.color = ch.color ?? '';
    box.classList.toggle('thought', thought);
    const img = ch.portraits?.[step.mood] ?? ch.portrait;
    portrait.hidden = !img;
    if (img && portrait.dataset.src !== img) { portrait.dataset.src = img; portrait.src = url(img); }
    box.hidden = false;
    listEl.replaceChildren();
    more.hidden = true;
    textEl.textContent = '';
    const voiced = game.audio.hasVoice(step.speaker, step.text);
    typing = { text: step.text, shown: 0, voiced };
    verlauf.push({ name: thought ? `${ch.name} denkt` : ch.name, text: step.text, thought, color: ch.color });
    if (verlauf.length > 200) verlauf.shift();
    const spoken = voiced ? game.audio.say(step.speaker, step.text, { telefon: step.mood === 'telefon' || game.data.cfg.telefon?.[step.where.split(':')[0]]?.includes(step.speaker) }) : wait(1.2 + step.text.length * 0.055);
    const dran = waitAdvance();
    if (game.settings.auto) spoken.then(() => wait(0.45)).then(() => { if (typing?.text === step.text && advance && game.mode === 'dialogue') { typing.shown = typing.text.length; textEl.textContent = typing.text; press(); } });
    await dran;
    game.audio.stopVoice();
  }

  function choose(choices, canPresent) {
    const items = choices.map((c) => ({ label: c.text, value: c }));
    if (canPresent) items.push({ label: 'Einen Hinweis vorlegen', value: 'present', present: true });
    box.hidden = false; more.hidden = true;
    listEl.replaceChildren(...items.map((it, i) => {
      const li = document.createElement('li');
      const b = document.createElement('button');
      b.type = 'button'; b.textContent = it.label;
      if (it.present) b.classList.add('present');
      b.addEventListener('click', () => pick(i));
      b.addEventListener('pointerenter', () => select(i));
      li.append(b);
      return li;
    }));
    return new Promise((resolve) => { menu = { items, index: 0, resolve }; select(0); });
  }
  function select(i) {
    if (!menu) return;
    menu.index = (i + menu.items.length) % menu.items.length;
    [...listEl.children].forEach((li, k) => li.classList.toggle('sel', k === menu.index));
  }
  function pick(i) {
    if (!menu) return;
    const m = menu; menu = null;
    game.audio.sfx('click');
    m.resolve(m.items[i].value);
  }

  async function exec(step, ctx) {
    const st = game.state.get(), a = step.args;
    switch (step.cmd) {
      case 'set': applySet(a, st); game.world.refresh(); break;
      case 'clue':
        if (game.state.addClue(a)) { game.audio.sfx('clue'); game.hud.toast(`Neuer Hinweis: ${game.data.clues[a]?.name ?? a}`); }
        break;
      case 'person': game.state.addPerson(a); break;
      case 'goal': st.goal = a; game.hud.goal(a); break;
      case 'goto': return { goto: a };
      case 'end': return { end: true };
      case 'if': {
        const m = a.match(/^(.*)->\s*(\S+)$/);
        if (m && evalCond(m[1].trim(), st)) return { goto: m[2] };
        break;
      }
      case 'scene': { const [id, spawn] = a.split(/\s+/); ctx.after = () => { if (ctx.chapter) { st.scene = id; st.spawn = spawn ?? 'default'; game.state.markChapter(ctx.chapter); } return game.gotoScene(id, spawn); }; return { end: true }; }
      case 'credits': ctx.after = () => game.credits(); return { end: true };
      case 'cutscene': box.hidden = true; await game.playCutscene(a, true); box.hidden = false; break;
      case 'chapter': st.chapter = a; ctx.chapter = a; box.hidden = true; await game.hud.chapter(a); box.hidden = false; break;
      case 'music': game.audio.music(a === 'aus' ? null : a); break;
      case 'ambience': game.audio.ambience(a === 'aus' ? null : a); break;
      case 'sfx': game.audio.sfx(a); break;
      case 'wait': await wait(Number(a) || 1); break;
      case 'fade': box.hidden = a === 'aus'; await game.hud.fade(a === 'aus' ? 1 : 0); break;
      case 'look': { const t = game.world.target(a); if (t) game.camera.setFocus(t.pos); break; }
      case 'save': game.state.save(); break;
      default: console.warn(`${step.where}: unbekannter Befehl @${step.cmd}`);
    }
    return null;
  }

  /** ref: "knoten" (im Drehbuch des Schauplatzes) oder "datei#knoten". focus: Punkt für die Gesprächskamera. */
  async function run(ref, { script: base, focus } = {}) {
    if (running) return;
    running = true;
    const ctx = { after: null };
    listEl.replaceChildren(); nameEl.textContent = ''; textEl.textContent = '';
    let [file, node] = ref.includes('#') ? ref.split('#') : [base ?? game.state.get().scene, ref];
    const st = game.state.get();
    const prev = game.setMode('dialogue');
    if (focus) game.camera.setFocus(focus);
    box.hidden = false;
    try {
      outer: for (let guard = 0; guard < 500; guard++) {
        const script = await getScript(file);
        const n = script.nodes[node];
        if (!n) { console.error(`Drehbuch ${file}: Knoten "${node}" fehlt`); break; }
        const key = `${file}#${node}`;
        let jump = null;
        for (const [i, step] of n.steps.entries()) {
          if (!evalCond(step.if, st)) continue;
          if (step.once) { const k = `${key}:${i}`; if (st.seen.includes(k)) continue; game.state.markSeen(k); }
          if (step.t === 'say') { await say(step); continue; }
          const r = await exec(step, ctx);
          if (r?.end) break outer;
          if (r?.goto) { jump = r.goto; break; }
        }
        game.state.markSeen(key);
        while (!jump) {
          const open = n.choices.filter((c) => evalCond(c.if, st) && !(c.once && st.seen.includes(`${key}*${c.text}`)));
          const canPresent = n.present.length > 0 && st.clues.length > 0;
          if (!open.length && !canPresent) break outer;
          const got = await choose(open, canPresent);
          if (got === 'present') {
            const clue = await game.notebook.pickClue();
            if (!clue) continue;
            const hit = n.present.find((p) => p.clue === clue && evalCond(p.if, st)) ?? n.present.find((p) => p.clue === '*');
            if (hit) jump = hit.to;
          } else {
            if (got.once) game.state.markSeen(`${key}*${got.text}`);
            jump = got.to;
          }
        }
        if (jump === 'END') break;
        if (jump.includes('#')) [file, node] = jump.split('#'); else node = jump;
      }
    } finally {
      box.hidden = true; listEl.replaceChildren(); typing = null; menu = null; advance = null; running = false;
      game.camera.setFocus(null);
      game.setMode(prev === 'dialogue' ? 'play' : prev);
      game.world.refresh();
      game.state.save();
    }
    if (ctx.after) await ctx.after();
  }

  $('dlg-next').addEventListener('click', press);
  // Maus: Klick ins Textfeld. Touch: Tippen irgendwo aufs Bild; bei einer Auswahl zählt nur die Antwort selbst.
  addEventListener('click', (e) => {
    if (game.mode !== 'dialogue' || e.target.closest?.('button')) return;
    if (document.body.classList.contains('touch') ? !menu : box.contains(e.target)) press();
  });
  addEventListener('keydown', (e) => {
    if (menu && /^Digit[1-9]$/.test(e.code)) { const i = Number(e.code.slice(5)) - 1; if (i < menu.items.length) pick(i); }
  });

  function press() {
    if (menu) return pick(menu.index);
    if (typing && typing.shown < typing.text.length) { typing.shown = typing.text.length; textEl.textContent = typing.text; more.hidden = false; return; }
    if (advance) { const a = advance; advance = null; a(); }
  }

  return {
    run, getScript, verlauf,
    get running() { return running; },
    update(dt, pressed) {
      if (typing && typing.shown < typing.text.length) {
        const before = Math.floor(typing.shown);
        typing.shown = Math.min(typing.text.length, typing.shown + dt * 48);
        const now = Math.floor(typing.shown);
        if (now !== before) {
          textEl.textContent = typing.text.slice(0, now);
          if (!typing.voiced && now % 3 === 0) game.audio.sfx('tick');
          if (now >= typing.text.length) more.hidden = false;
        }
      }
      if (menu) {
        if (pressed.has('up')) select(menu.index - 1);
        if (pressed.has('down')) select(menu.index + 1);
      }
      if (pressed.has('use')) press();
    },
  };
}

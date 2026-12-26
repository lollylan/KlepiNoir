// Anzeige im Spiel (Hinweis zum Handeln, Ziel, Meldungen, Blenden, Kapiteltafel) und die Menüs.
import { saveSettings } from '../game/state.js';

const $ = (id) => document.getElementById(id);

export function createHud(game) {
  const prompt = $('prompt'), goalEl = $('goal'), toastEl = $('toast'), chapterEl = $('chapter'), menu = $('menu'), menuList = $('menu-list'), settingsEl = $('settings');
  let fade = { v: 1, from: 1, to: 1, t: 1, dur: 1, done: null };
  const fadeEl = $('fade');
  let toastTimer = 0;
  let menuKind = null;
  let clock = performance.now();

  function button(label, fn, disabled = false) {
    const b = document.createElement('button');
    b.type = 'button'; b.textContent = label; b.disabled = disabled;
    b.addEventListener('click', () => { game.audio.unlock(); game.audio.sfx('click'); fn(); });
    const li = document.createElement('li'); li.append(b);
    return li;
  }

  function showMenu(kind) {
    menuKind = kind;
    menu.hidden = false; settingsEl.hidden = true; menuList.hidden = false;
    menu.dataset.kind = kind;
    $('menu-title').textContent = kind === 'title' ? game.data.cfg.title : 'Pause';
    $('menu-sub').textContent = kind === 'title' ? game.data.cfg.subtitle ?? '' : '';
    const items = kind === 'title'
      ? [button('Fortsetzen', () => game.continueGame(), !game.state.hasSave()), button('Neuer Fall', () => game.newGame()), button('Einstellungen', openSettings)]
      : [button('Weiter', () => game.resume()), button('Einstellungen', openSettings), button('Zum Titel', () => game.toTitle())];
    menuList.replaceChildren(...items);
    (menuList.querySelector('button:not(:disabled)'))?.focus();
  }

  function openSettings() {
    menuList.hidden = true; settingsEl.hidden = false;
    for (const input of settingsEl.querySelectorAll('[data-key]')) {
      const k = input.dataset.key, s = game.settings;
      if (input.type === 'checkbox') input.checked = s[k]; else input.value = s[k];
      input.oninput = () => {
        s[k] = input.type === 'checkbox' ? input.checked : input.type === 'range' ? Number(input.value) : input.value;
        saveSettings(s);
        if (k === 'quality') game.renderer.setQuality();
      };
    }
    settingsEl.querySelector('input')?.focus();
  }
  $('settings-back').addEventListener('click', () => showMenu(menuKind));

  menu.addEventListener('keydown', (e) => {
    if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp') return;
    const all = [...menu.querySelectorAll('button:not(:disabled), input, select')].filter((n) => n.offsetParent);
    const i = all.indexOf(document.activeElement);
    if (document.activeElement?.type === 'range') return;
    all[(i + (e.key === 'ArrowDown' ? 1 : -1) + all.length) % all.length]?.focus();
    e.preventDefault();
  });

  return {
    showMenu,
    hideMenu() { menu.hidden = true; menuKind = null; },
    get menuOpen() { return !menu.hidden; },
    prompt(target) {
      prompt.hidden = !target;
      if (target) { $('prompt-verb').textContent = target.verb; $('prompt-label').textContent = target.label; }
    },
    goal(text) { goalEl.textContent = text ?? ''; goalEl.hidden = !text; },
    toast(text) {
      toastEl.textContent = text; toastEl.hidden = false;
      toastEl.classList.remove('show'); void toastEl.offsetWidth; toastEl.classList.add('show');
      clearTimeout(toastTimer);
      toastTimer = setTimeout(() => { toastEl.hidden = true; }, 3600);
    },
    /** Blende: 1 = schwarz, 0 = Bild. */
    fade(to, dur = 0.6) {
      return new Promise((resolve) => {
        fade.done?.();
        fade = { ...fade, from: fade.v, to, t: 0, dur, done: resolve };
      });
    },
    async chapter(id) {
      const ch = game.data.cfg.chapters?.[id] ?? { title: id };
      $('chapter-no').textContent = ch.no ?? '';
      $('chapter-title').textContent = ch.title;
      chapterEl.hidden = false;
      chapterEl.classList.remove('show'); void chapterEl.offsetWidth; chapterEl.classList.add('show');
      await new Promise((r) => setTimeout(r, 3800));
      chapterEl.hidden = true;
    },
    update() {
      // echte Zeit statt Bildzeit: Blenden dürfen nicht hängen, wenn der Browser die Bildrate drosselt
      const now = performance.now(), dt = Math.min(0.25, (now - clock) / 1000);
      clock = now;
      if (fade.t < 1) {
        fade.t = Math.min(1, fade.t + dt / Math.max(0.01, fade.dur));
        fade.v = fade.from + (fade.to - fade.from) * fade.t;
        fadeEl.style.opacity = fade.v;
        if (fade.t >= 1) { const d = fade.done; fade.done = null; d?.(); }
      }
    },
  };
}

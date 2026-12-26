// Spielstand: Merker, Hinweise, Gesehenes. Alles, was gespeichert wird, steht hier.
const KEY = 'klepi-noir-spielstand-v1';
const SETTINGS = 'klepi-noir-einstellungen-v1';

export function createState() {
  const listeners = new Set();
  const fresh = () => ({
    flags: {}, clues: [], seen: [], persons: [], deductions: [],
    scene: null, spawn: 'default', chapter: null, goal: '', time: 0,
  });
  const state = fresh();

  const api = {
    get: () => state,
    on(fn) { listeners.add(fn); return () => listeners.delete(fn); },
    emit(type, detail) { listeners.forEach((fn) => fn(type, detail)); },
    reset() { Object.assign(state, fresh()); api.emit('reset'); },
    /** @returns true, wenn der Hinweis neu ist */
    addClue(id) {
      if (state.clues.includes(id)) return false;
      state.clues.push(id);
      api.emit('clue', id);
      return true;
    },
    addPerson(id) {
      if (state.persons.includes(id)) return false;
      state.persons.push(id);
      api.emit('person', id);
      return true;
    },
    markSeen(key) { if (!state.seen.includes(key)) state.seen.push(key); },
    save() {
      try { localStorage.setItem(KEY, JSON.stringify(state)); } catch { /* privater Modus */ }
    },
    hasSave() { try { return Boolean(localStorage.getItem(KEY)); } catch { return false; } },
    load() {
      try {
        const data = JSON.parse(localStorage.getItem(KEY));
        if (!data?.scene) return false;
        Object.assign(state, fresh(), data);
        api.emit('load');
        return true;
      } catch { return false; }
    },
  };
  return api;
}

export function loadSettings() {
  const base = { master: 0.9, music: 0.6, voice: 1, sfx: 0.8, subtitles: true, quality: 'hoch' };
  try { return { ...base, ...JSON.parse(localStorage.getItem(SETTINGS)) }; } catch { return base; }
}

export function saveSettings(s) {
  try { localStorage.setItem(SETTINGS, JSON.stringify(s)); } catch { /* egal */ }
}

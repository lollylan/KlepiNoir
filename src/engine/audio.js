// Ton: Musik und Geräuschkulisse mit Überblendung, Stimmen, Effekte. Fehlende Dateien bleiben einfach stumm,
// damit das Spiel schon läuft, bevor alles gerendert ist.
import { url, loadOptionalJSON } from './assets.js';
import { voicePath } from '../game/script.js';

export function createAudio(settings) {
  const loops = { music: null, ambience: null }; // { id, el, level }
  const fading = new Set();
  let voice = null;
  let duck = 1;
  let voiceIndex = new Set();
  let ctx = null;

  loadOptionalJSON('assets/voice/index.json', []).then((list) => { voiceIndex = new Set(list); });

  const bus = (kind) => settings.master * (kind === 'ambience' ? settings.sfx : settings[kind]);

  function setLoop(kind, id, folder) {
    const cur = loops[kind];
    if (cur?.id === id) return;
    if (cur) { cur.target = 0; fading.add(cur); }
    loops[kind] = null;
    if (!id) return;
    const el = new Audio(url(`assets/${folder}/${id}.mp3`));
    el.loop = true; el.volume = 0;
    const entry = { id, el, kind, level: 0, target: 1 };
    el.addEventListener('error', () => { entry.dead = true; });
    el.play().catch(() => { entry.blocked = true; });
    loops[kind] = entry;
  }

  /** Kurzer Ton ohne Datei, für Oberfläche und Schreibmaschine. */
  function synth(kind) {
    try {
      ctx ??= new AudioContext();
      const t = ctx.currentTime;
      const o = ctx.createOscillator(), g = ctx.createGain();
      const [f0, f1, dur, vol, type] = {
        tick: [1400, 900, 0.025, 0.05, 'square'], click: [520, 380, 0.07, 0.12, 'triangle'],
        clue: [660, 990, 0.35, 0.16, 'sine'], deny: [200, 140, 0.2, 0.14, 'sawtooth'],
      }[kind] ?? [440, 440, 0.1, 0.1, 'sine'];
      o.type = type; o.frequency.setValueAtTime(f0, t); o.frequency.exponentialRampToValueAtTime(f1, t + dur);
      g.gain.setValueAtTime(vol * bus('sfx'), t); g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
      o.connect(g).connect(ctx.destination); o.start(t); o.stop(t + dur);
    } catch { /* kein Ton möglich */ }
  }

  return {
    music: (id) => setLoop('music', id, 'music'),
    ambience: (id) => setLoop('ambience', id, 'ambience'),
    sfx(id) {
      if (['tick', 'click', 'clue', 'deny'].includes(id)) return synth(id);
      const el = new Audio(url(`assets/sfx/${id}.mp3`));
      el.volume = bus('sfx');
      el.play().catch(() => {});
    },
    hasVoice: (speaker, text) => voiceIndex.has(voicePath(speaker, text)),
    /** Spielt die Aufnahme einer Zeile. Das Promise endet mit der Aufnahme, sofort bei fehlender Datei. */
    say(speaker, text) {
      this.stopVoice();
      const key = voicePath(speaker, text);
      if (!voiceIndex.has(key)) return Promise.resolve(false);
      return new Promise((resolve) => {
        const el = new Audio(url(`assets/voice/${key}.mp3`));
        el.volume = bus('voice');
        const done = (ok) => { if (voice?.el === el) voice = null; resolve(ok); };
        el.addEventListener('ended', () => done(true));
        el.addEventListener('error', () => done(false));
        voice = { el, done };
        el.play().catch(() => done(false));
      });
    },
    stopVoice() { if (voice) { const v = voice; voice = null; v.el.pause(); v.done(false); } },
    /** Nach dem ersten Klick: vom Browser blockierte Schleifen starten. */
    unlock() {
      for (const e of Object.values(loops)) if (e?.blocked) { e.blocked = false; e.el.play().catch(() => {}); }
      ctx?.resume?.();
    },
    update(dt) {
      duck += ((voice ? 0.4 : 1) - duck) * Math.min(1, dt * 4);
      for (const e of [loops.music, loops.ambience, ...fading]) {
        if (!e || e.dead) { fading.delete(e); continue; }
        e.level += Math.sign(e.target - e.level) * Math.min(Math.abs(e.target - e.level), dt / 2);
        e.el.volume = Math.max(0, Math.min(1, e.level * bus(e.kind) * (e.kind === 'music' ? duck : 1)));
        if (e.target === 0 && e.level <= 0) { e.el.pause(); fading.delete(e); }
      }
      if (voice) voice.el.volume = bus('voice');
    },
  };
}

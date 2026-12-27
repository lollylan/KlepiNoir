// Zwischensequenzen: eine Folge von Einstellungen. Jede zeigt einen Clip, ein Standbild oder (solange noch
// nichts gerendert ist) eine Texttafel, dazu gesprochene Zeilen als Untertitel.
import { loadJSON, url } from '../engine/assets.js';

const $ = (id) => document.getElementById(id);

export function createCutscene(game) {
  const root = $('cutscene'), video = $('cut-video'), image = $('cut-image'), card = $('cut-card'), cap = $('cut-caption'), capName = $('cut-name'), capText = $('cut-text');
  let skipLine = null, skipAll = false, active = false;

  const pause = (s) => new Promise((resolve) => {
    const t = setTimeout(done, s * 1000);
    function done() { clearTimeout(t); skipLine = null; resolve(); }
    skipLine = done;
  });

  function showMedia(shot) {
    video.hidden = image.hidden = true; card.hidden = false;
    card.className = shot.title ? 'title' : 'note';
    card.textContent = shot.title ?? (shot.note ? `Bild folgt: ${shot.note}` : '');
    // Das Standbild liegt unter dem Clip: Es ist sofort da und bleibt, falls der Clip fehlt.
    if (shot.video) {
      video.onerror = () => { video.hidden = true; };
      video.onloadeddata = () => { video.hidden = false; card.hidden = true; video.playbackRate = shot.rate ?? 1; };
      video.src = url(shot.video); video.loop = Boolean(shot.loop); video.muted = !shot.sound;
      video.volume = game.settings.master * game.settings.sfx;
      video.play().catch(() => {});
    }
    if (shot.image) {
      image.onerror = () => { image.hidden = true; };
      image.onload = () => { image.hidden = false; card.hidden = true; };
      image.className = ''; void image.offsetWidth; // Animation neu starten
      image.className = shot.video ? '' : `move-${shot.move ?? 'in'}`;
      image.style.animationDuration = `${shot.dur ?? 8}s`;
      image.src = url(shot.image);
    }
  }

  async function play(id, inline = false) {
    let def;
    const prev = game.setMode('cutscene'); // schon vor dem Laden, sonst ist Klepi übers Netz kurz steuerbar
    try { def = await loadJSON(`content/cutscenes/${id}.json`); } catch { console.error(`Zwischensequenz ${id} fehlt`); game.setMode(prev); return; }
    active = true; skipAll = false;
    await game.hud.fade(1);
    root.hidden = false;
    if (def.music !== undefined) game.audio.music(def.music);
    if (def.ambience !== undefined) game.audio.ambience(def.ambience);
    await game.hud.fade(0, 0.4);
    for (const [i, shot] of def.shots.entries()) {
      const next = def.shots[i + 1]; // nächstes Bild schon holen
      if (next?.video) { const v = document.createElement('video'); v.preload = 'auto'; v.muted = true; v.src = url(next.video); } else if (next?.image) new Image().src = url(next.image);
      if (skipAll) break;
      showMedia(shot);
      cap.hidden = true;
      if (shot.sfx) game.audio.sfx(shot.sfx);
      if (!shot.lines?.length) { await pause(shot.dur ?? 3); continue; }
      for (const line of shot.lines) {
        if (skipAll) break;
        const ch = game.data.characters[line.speaker?.toLowerCase()];
        capName.textContent = ch?.name ?? ''; capName.hidden = !ch || line.speaker === def.narrator;
        capText.textContent = line.text;
        cap.hidden = !game.settings.subtitles && game.audio.hasVoice(line.speaker, line.text);
        if (game.audio.hasVoice(line.speaker, line.text)) {
          const spoken = game.audio.say(line.speaker, line.text, { telefon: shot.telefon }).then((ok) => (ok ? new Promise((r) => setTimeout(r, 350)) : null));
          await Promise.race([spoken, new Promise((r) => { skipLine = r; })]);
          skipLine = null;
          game.audio.stopVoice();
        } else {
          await pause(1.4 + line.text.length * 0.055);
        }
      }
    }
    await game.hud.fade(1, 0.4);
    video.pause(); video.removeAttribute('src'); video.load();
    root.hidden = true; active = false;
    game.setMode(prev === 'cutscene' ? 'play' : prev);
    if (!inline) await game.hud.fade(0);
    else game.hud.fade(0);
  }

  $('cut-skip').addEventListener('click', () => { skipAll = true; skipLine?.(); });
  root.addEventListener('click', (e) => { if (!e.target.closest('button')) skipLine?.(); });

  return {
    play,
    get active() { return active; },
    update(pressed) {
      if (!active) return;
      if (pressed.has('use')) skipLine?.();
      if (pressed.has('pause')) { skipAll = true; skipLine?.(); }
    },
  };
}

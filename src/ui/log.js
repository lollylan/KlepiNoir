// Gesprächsverlauf: alles Gesagte zum Zurückblättern.
const $ = (id) => document.getElementById(id);

export function createLog(game) {
  const root = $('log'), list = $('log-list');
  let prev = 'dialogue';
  const api = {
    open() {
      if (!root.hidden) return;
      prev = game.setMode('log');
      list.replaceChildren(...game.dialogue.verlauf.map((z) => {
        const p = document.createElement('p'), b = document.createElement('b');
        b.textContent = z.name; b.style.color = z.color ?? '';
        if (z.thought) p.classList.add('thought');
        p.append(b, z.text);
        return p;
      }));
      root.hidden = false; list.scrollTop = list.scrollHeight; list.focus();
    },
    close() { root.hidden = true; game.setMode(prev); },
  };
  $('log-close').addEventListener('click', api.close);
  $('dlg-log').addEventListener('click', api.open);
  return api;
}

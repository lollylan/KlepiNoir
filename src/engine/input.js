// Tastatur, Maus und Gamepad. Liefert pro Bild einen Zustand: Bewegung, Kamera, einmalige Tastendrücke.
const MAP = {
  KeyW: 'up', ArrowUp: 'up', KeyS: 'down', ArrowDown: 'down',
  KeyA: 'left', ArrowLeft: 'left', KeyD: 'right', ArrowRight: 'right',
  KeyQ: 'turnL', KeyE: 'turnR',
  KeyF: 'use', Enter: 'use', Space: 'use', KeyL: 'log',
  Tab: 'notebook', KeyN: 'notebook', Escape: 'pause', ShiftLeft: 'run', ShiftRight: 'run',
};

export function createInput(canvas) {
  const held = new Set();
  const pressed = new Set();
  const look = { x: 0, y: 0 };
  let dragging = false;
  let padBefore = [];

  addEventListener('keydown', (e) => {
    const a = MAP[e.code];
    if (!a) return;
    if (e.target.matches?.('input, select, textarea')) return;
    const playing = ['play', 'notebook', 'dialogue', 'cutscene', 'log'].includes(document.body.dataset.mode);
    if (!playing && a !== 'pause') return; // Menüs bedient der Browser selbst
    if (a === 'use' && e.target.closest?.('#notebook, #cutscene button, #log')) return; // Knöpfe dort drückt der Browser
    if (a === 'notebook' || a === 'use') e.preventDefault();
    if (!e.repeat) pressed.add(a);
    held.add(a);
  });
  addEventListener('keyup', (e) => held.delete(MAP[e.code]));
  addEventListener('blur', () => held.clear());

  canvas.addEventListener('pointerdown', (e) => { if (e.pointerType === 'touch') return; dragging = true; canvas.setPointerCapture(e.pointerId); });
  canvas.addEventListener('pointerup', () => { dragging = false; });
  canvas.addEventListener('pointercancel', () => { dragging = false; });
  canvas.addEventListener('pointermove', (e) => {
    if (!dragging) return;
    look.x += e.movementX * 0.005;
    look.y += e.movementY * 0.004;
  });

  const touch = { x: 0, y: 0, run: false };
  return {
    /** Touch-Steuerung (src/ui/touch.js) speist hier ein. */
    touch, look, press: (a) => pressed.add(a),
    /** einmal pro Bild abholen */
    poll() {
      let x = (held.has('right') ? 1 : 0) - (held.has('left') ? 1 : 0);
      let y = (held.has('up') ? 1 : 0) - (held.has('down') ? 1 : 0);
      let run = held.has('run') || touch.run;
      x += touch.x; y += touch.y;
      let turn = (held.has('turnR') ? 1 : 0) - (held.has('turnL') ? 1 : 0);
      const pad = navigator.getGamepads?.().find((p) => p?.connected);
      if (pad) {
        const dead = (v) => (Math.abs(v) < 0.18 ? 0 : v);
        x += dead(pad.axes[0]); y -= dead(pad.axes[1]);
        look.x += dead(pad.axes[2] ?? 0) * 0.04; look.y += dead(pad.axes[3] ?? 0) * 0.03;
        const now = pad.buttons.map((b) => b.pressed);
        const hit = (i) => now[i] && !padBefore[i];
        if (hit(0)) pressed.add('use');
        if (hit(3)) pressed.add('notebook');
        if (hit(9)) pressed.add('pause');
        if (hit(12)) pressed.add('up'); if (hit(13)) pressed.add('down');
        turn += (now[5] ? 1 : 0) - (now[4] ? 1 : 0);
        run ||= now[7];
        padBefore = now;
      }
      const len = Math.hypot(x, y);
      if (len > 1) { x /= len; y /= len; }
      const out = { x, y, run, turn, lookX: look.x, lookY: look.y, pressed: new Set(pressed) };
      pressed.clear(); look.x = 0; look.y = 0;
      return out;
    },
  };
}

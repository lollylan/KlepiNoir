// Touch-Steuerung: linker Daumen fährt (Steuerkreuz entsteht unter dem Finger), rechte Bildhälfte dreht die Kamera, Knöpfe für den Rest.
const $ = (id) => document.getElementById(id);

// Der Körper trägt die Klasse "touch", sobald ein Finger im Spiel ist: Tastenhinweise verschwinden dann.
export function createTouch(game, input, canvas) {
  const pad = $('touch-pad'), knob = $('touch-knob'), box = $('touch');
  let move = null, look = null;
  const start = () => { document.body.classList.add('touch'); box.hidden = false; };
  if (matchMedia('(pointer: coarse)').matches) start();
  const R = 56;
  canvas.addEventListener('pointerdown', (e) => {
    if (e.pointerType !== 'touch') return;
    start();
    if (e.clientX < innerWidth * 0.45 && !move) {
      move = { id: e.pointerId, x: e.clientX, y: e.clientY };
      pad.style.left = `${e.clientX}px`; pad.style.top = `${e.clientY}px`; pad.classList.add('an');
    } else if (!look) look = { id: e.pointerId, x: e.clientX, y: e.clientY };
  });
  addEventListener('pointermove', (e) => {
    if (move?.id === e.pointerId) {
      let dx = e.clientX - move.x, dy = e.clientY - move.y;
      const d = Math.hypot(dx, dy), k = d > R ? R / d : 1;
      dx *= k; dy *= k;
      knob.style.translate = `${dx}px ${dy}px`;
      input.touch.x = Math.abs(dx) > 8 ? dx / R : 0; input.touch.y = Math.abs(dy) > 8 ? -dy / R : 0; input.touch.run = d > R * 1.6;
    } else if (look?.id === e.pointerId) {
      input.look.x += (e.clientX - look.x) * 0.006; input.look.y += (e.clientY - look.y) * 0.004;
      look.x = e.clientX; look.y = e.clientY;
    }
  });
  const end = (e) => {
    if (move?.id === e.pointerId) { move = null; input.touch.x = input.touch.y = 0; input.touch.run = false; knob.style.translate = ''; pad.classList.remove('an'); }
    if (look?.id === e.pointerId) look = null;
  };
  addEventListener('pointerup', end); addEventListener('pointercancel', end);
  for (const b of box.querySelectorAll('[data-act]')) b.addEventListener('pointerdown', (e) => { e.preventDefault(); input.press(b.dataset.act); });
}

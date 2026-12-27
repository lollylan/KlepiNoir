// Einstieg: lädt die Inhalte, verbindet die Bausteine und treibt die Schleife.
// Zum Entwickeln: ?szene=<id>[&spawn=<name>] springt direkt in einen Schauplatz, window.game gibt Zugriff auf alles.
import { loadJSON, loadOptionalJSON } from './engine/assets.js';
import { createRenderer } from './engine/renderer.js';
import { createInput } from './engine/input.js';
import { createAudio } from './engine/audio.js';
import { createState, loadSettings } from './game/state.js';
import { createWorld } from './game/world.js';
import { createPlayer } from './game/player.js';
import { createCamera } from './game/camera.js';
import { createDialogue } from './game/dialogue.js';
import { createNotebook } from './game/notebook.js';
import { createCutscene } from './game/cutscene.js';
import { createHud } from './ui/hud.js';
import { evalCond } from './game/script.js';
import { createTouch } from './ui/touch.js';
import { createLog } from './ui/log.js';

const canvas = document.getElementById('view');
const game = {
  settings: loadSettings(),
  state: createState(),
  data: {},
  mode: 'boot',
  /** Modi: menu, play, dialogue, notebook, cutscene, pause, loading. Gibt den vorherigen zurück. */
  setMode(m) { const p = game.mode; game.mode = m; document.body.dataset.mode = m; return p; },
};
window.game = game;

async function boot() {
  const [cfg, characters, clues, deductions, koerper, figuren] = await Promise.all([
    loadJSON('content/game.json'), loadJSON('content/characters.json'), loadJSON('content/clues.json'), loadOptionalJSON('content/deductions.json', []),
    loadOptionalJSON('assets/img/figuren/koerper.json', {}),
    new URLSearchParams(location.search).get('figuren') === 'bild' ? {} : loadOptionalJSON('assets/models/figuren.json', {}), // ?figuren=bild: zum Vergleich nur die flachen Bilder
  ]);
  game.data = { cfg, characters, clues, deductions, koerper, figuren };
  document.title = cfg.title;

  const { state, settings } = game;
  const renderer = game.renderer = createRenderer(canvas, settings);
  const audio = game.audio = createAudio(settings);
  const hud = game.hud = createHud(game);
  const world = game.world = createWorld(game);
  const camera = game.camera = createCamera(game);
  const player = game.player = await createPlayer(game);
  world.scene.add(player.root);
  const dialogue = game.dialogue = createDialogue(game);
  const notebook = game.notebook = createNotebook(game);
  const cutscene = game.cutscene = createCutscene(game);
  const input = game.input = createInput(canvas);
  createTouch(game, input, canvas);
  const log = game.log = createLog(game);
  renderer.setGrade();
  addEventListener('pointerdown', () => audio.unlock(), { once: true });
  addEventListener('keydown', () => audio.unlock(), { once: true });

  let loaded = false;
  let beforePause = 'play';

  game.gotoScene = async (id, spawn = 'default') => {
    game.setMode('loading');
    await hud.fade(1);
    const st = state.get();
    hud.loading('Einen Augenblick');
    const def = await world.load(id);
    hud.loading(null);
    loaded = true;
    st.scene = id; st.spawn = spawn;
    const s = world.spawn(spawn);
    player.place(s.x, s.z, s.dir);
    camera.reset(s.dir);
    const a = def.atmo ?? {};
    renderer.setGrade(a.grade);
    if ('music' in a) audio.music(a.music);
    if ('ambience' in a) audio.ambience(a.ambience);
    hud.goal(st.goal);
    state.save();
    game.setMode('play');
    const enter = typeof def.onEnter === 'string' ? { run: def.onEnter } : def.onEnter;
    if (enter && evalCond(enter.if, st)) {
      const key = enter.run.includes('#') ? enter.run : `${id}#${enter.run}`;
      if (!(enter.once && st.seen.includes(key))) { hud.fade(0); await dialogue.run(enter.run); return; }
    }
    await hud.fade(0);
  };
  game.playCutscene = (id, inline) => cutscene.play(id, inline);
  game.newGame = async () => {
    hud.hideMenu();
    state.reset();
    const start = cfg.start;
    world.preload(start.scene); // lädt schon, während die Zwischensequenz läuft
    if (start.cutscene) await cutscene.play(start.cutscene, true);
    if (start.chapter) { state.get().chapter = start.chapter; await hud.chapter(start.chapter); }
    Object.assign(state.get(), { scene: start.scene, spawn: start.spawn });
    if (start.chapter) state.markChapter(start.chapter);
    await game.gotoScene(start.scene, start.spawn);
  };
  game.enterSaved = async () => { hud.hideMenu(); const st = state.get(); await game.gotoScene(st.scene, st.spawn); };
  game.continueGame = async () => {
    if (!state.load()) return game.newGame();
    hud.hideMenu();
    const st = state.get();
    await game.gotoScene(st.scene, st.spawn);
  };
  game.pause = () => { beforePause = game.setMode('pause'); hud.showMenu('pause'); };
  game.resume = () => { hud.hideMenu(); game.setMode(beforePause); };
  game.toTitle = async () => {
    state.save();
    await hud.fade(1, 0.3);
    game.setMode('menu');
    audio.ambience(null);
    audio.music(cfg.titleMusic ?? null);
    hud.showMenu('title');
  };
  game.credits = async () => {
    state.markSolved();
    if (cfg.credits) await cutscene.play(cfg.credits, true);
    await game.toTitle();
  };

  function interact(t) {
    audio.sfx('click');
    if (t.kind === 'npc') {
      player.face(t.pos);
      if (t.person) world.wendeZu(t, player.pos);
      else if (!t.def.fixed && !game.data.koerper[t.def.look ?? t.id]) t.object.rotation.y = Math.atan2(player.pos.x - t.pos.x, player.pos.z - t.pos.z);
      dialogue.run(t.def.run ?? t.id, { focus: t.pos });
    } else if (t.def.to && !t.def.run) {
      game.gotoScene(t.def.to, t.def.spawn);
    } else {
      player.face(t.pos);
      dialogue.run(t.def.run ?? t.id);
    }
  }

  let last = performance.now(), lastReal = last, time = 0;
  function frame(now) {
    const dt = Math.min(0.05, (now - last) / 1000);
    last = now; time += dt;
    const inp = input.poll();
    const mode = game.mode;
    renderer.messe(now - lastReal); lastReal = now;
    if (mode === 'play') {
      state.get().time += dt;
      player.update(dt, inp, camera.yaw);
      const t = world.nearest(player.pos, player.heading);
      hud.prompt(t);
      if (inp.pressed.has('use') && t) interact(t);
      else if (inp.pressed.has('notebook')) notebook.open();
      else if (inp.pressed.has('pause')) game.pause();
      else { const z = world.zone(player.pos); if (z) dialogue.run(z.run); }
    } else {
      if (loaded) player.update(dt, null, camera.yaw);
      if (mode === 'log') { if (inp.pressed.has('log') || inp.pressed.has('pause')) log.close(); }
      else if (mode === 'dialogue') { if (inp.pressed.has('log')) log.open(); else dialogue.update(dt, inp.pressed); }
      else if (mode === 'cutscene') cutscene.update(inp.pressed);
      else if (mode === 'notebook' && (inp.pressed.has('notebook') || inp.pressed.has('pause'))) notebook.close();
      else if (mode === 'pause' && inp.pressed.has('pause')) game.resume();
    }
    if (loaded) {
      camera.update(dt, mode === 'play' ? inp : null, player);
      world.update(dt, time, player.pos, camera.camera);
      renderer.render(world.scene, camera.camera, time, world.vorRender);
    }
    audio.update(dt);
    hud.update(dt);
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);

  const q = new URLSearchParams(location.search);
  if (q.get('szene')) {
    state.reset();
    await game.gotoScene(q.get('szene'), q.get('spawn') ?? 'default');
  } else {
    game.setMode('menu');
    audio.music(cfg.titleMusic ?? null);
    hud.showMenu('title');
  }
}

boot().catch((e) => {
  console.error(e);
  document.body.insertAdjacentHTML('beforeend', `<pre style="position:fixed;inset:auto 1rem 1rem;z-index:99;color:#ffb4a4;white-space:pre-wrap">Start fehlgeschlagen: ${String(e.message).replace(/</g, '&lt;')}</pre>`);
});

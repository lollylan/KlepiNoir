// Zeigt alle Personen an ihrem Platz im Spiel (Server auf 8431): node tools/figurenschau.cjs <ziel.jpg> [bild]
// Mit "bild" als zweitem Wort die flachen Bilder statt der Modelle. Meldet Fehler, Dreiecke und Bildrate je Schauplatz.
const { execSync } = require('child_process'), path = require('path'), fs = require('fs');
const { chromium } = require(path.join(execSync('npm root -g').toString().trim(), 'playwright'));
const LISTE = [ // Schauplatz, Merker, Personen (id oder look)
  ['empfang', 'kapitel=1', ['henneberger', 'mila', 'warte_1', 'warte_2', 'warte_3', 'warte_4', 'warte_5']],
  ['empfang', 'kapitel=6', ['engelhardt']],
  ['sprechzimmer', 'kapitel=1', ['brandis_mantel']],
  ['sprechzimmer', 'kapitel=1,bogen_gelesen,k1_wenning', ['engelhardt_sitz']],
  ['sprechzimmer', 'kapitel=6', ['brandis_epilog']],
  ['wenning_zimmer', 'kapitel=1,clue:protokoll', ['wenning']],
  ['wohnung_sommer', 'kapitel=2', ['dana', 'brueckner', 'mila_jacke']],
  ['pflegedienst', 'kapitel=2', ['dana']],
  ['pflegedienst', 'kapitel=4', ['dana_boden']],
  ['mainkai', 'kapitel=2', ['dana_kai']],
  ['friedhof', 'kapitel=3', ['wenning_trauer', 'brandis_trauer', 'rottmann', 'engelhardt', 'dana_trauer', 'mila_jacke']],
  ['rottmann', 'kapitel=3', ['rottmann_sitz']],
  ['rottmann', 'kapitel=4', ['rottmann_tot']],
  ['residenz', 'kapitel=4', ['helga']],
  ['sprechzimmer_nacht', 'kapitel=3', ['brandis_sitz', 'engelhardt']],
  ['sprechzimmer_nacht', 'kapitel=5,wenning_da', ['wenning_nacht']],
  ['sprechzimmer_nacht', 'kapitel=5,wenning_da,wenning_sitzt', ['wenning_sitz']],
];
(async () => {
  const [ziel, art] = process.argv.slice(2), W = 640, H = 360;
  const b = await chromium.launch({ channel: 'chrome', args: ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist', '--mute-audio', '--autoplay-policy=no-user-gesture-required'] });
  const shots = [], offen = LISTE.map((x, i) => [i, x]);
  await Promise.all([0, 1, 2].map(async () => {
    const p = await (await b.newContext({ viewport: { width: W, height: H } })).newPage();
    p.on('pageerror', (e) => console.log('FEHLER', e.message));
    p.on('console', (m) => { if (/3D-Figur|THREE|WebGL.*rror/.test(m.text())) console.log(m.text().slice(0, 200)); });
    await p.goto('http://localhost:' + (process.env.PORT ?? 8431) + '/?leer=1' + (art === 'bild' ? '&figuren=bild' : ''));
    await p.waitForFunction(() => window.game?.mode === 'menu', null, { timeout: 30000, polling: 200 });
    for (let job; (job = offen.shift());) {
      const [i, [sz, merker, wer]] = job;
      const info = await p.evaluate(async ([sz, merker]) => {
        game.hud.hideMenu(); game.state.reset(); const st = game.state.get(); game.dialogue.run = async () => {};
        for (const f of merker.split(',')) { if (f.startsWith('clue:')) st.clues.push(f.slice(5)); else { const [k, v] = f.split('='); st.flags[k] = v === undefined ? true : Number(v); } }
        await game.gotoScene(sz); for (const id of ['fade', 'hud', 'prompt']) { const e = document.getElementById(id); if (e) e.style.display = 'none'; }
        let n = 0; const t0 = performance.now(); await new Promise((f) => { const l = () => { n++; performance.now() - t0 > 700 ? f() : requestAnimationFrame(l); }; l(); });
        return `${Math.round(n / 0.7)} Bilder/s, ${game.renderer.three.info.render.triangles} Dreiecke`;
      }, [sz, merker]);
      console.log(sz, merker, info);
      for (const [k, look] of wer.entries()) {
        await p.evaluate(([look]) => {
          const d = game.world.def, n = [...(d.npcs ?? []).filter((x) => game.world.npc(x.id)?.def === x), ...(d.build ?? []).filter((x) => x.type === 'figur')].find((x) => (x.look ?? x.id) === look);
          const r = (n.dir ?? 0) * Math.PI / 180, a = 1.5; game.setMode('dialogue');
          game.player.place(n.pos[0] + Math.sin(r) * a, n.pos[1] + Math.cos(r) * a, r + Math.PI); game.camera.reset(r + Math.PI);
          const P = game.player.pos; game.camera.setFocus(P.clone().set(n.pos[0], look.includes('boden') ? 0.3 : 1.25, n.pos[1]));
        }, [look]);
        await p.waitForTimeout(900);
        shots.push([i * 10 + k, `${sz}: ${look}`, await p.screenshot({ type: 'jpeg', quality: 90 })]);
      }
    }
    await p.close();
  }));
  shots.sort((x, y) => x[0] - y[0]);
  const c = await b.newPage({ viewport: { width: W * 3, height: Math.ceil(shots.length / 3) * H } });
  await c.setContent(`<body style="margin:0;display:grid;grid-template-columns:repeat(3,${W}px);font:16px sans-serif">${shots.map(([, t, s]) => `<div style="position:relative;height:${H}px"><img src="data:image/jpeg;base64,${s.toString('base64')}"><b style="position:absolute;left:8px;top:4px;color:#ff0">${t}</b></div>`).join('')}`);
  fs.writeFileSync(ziel, await c.screenshot({ type: 'jpeg', quality: 85 })); await b.close();
})();

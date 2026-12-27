// Prüfbilder aus dem laufenden Spiel (Server auf 8431): node tools/bild.cjs <zieldatei.jpg> szene[:x,z,dir[:merker=wert,…[:pitch]]] …
const { execSync } = require('child_process'), path = require('path');
const { chromium } = require(path.join(execSync('npm root -g').toString().trim(), 'playwright'));
(async () => {
  const [out, ...jobs] = process.argv.slice(2);
  const b = await chromium.launch({ channel: 'chrome', args: ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required', '--mute-audio'] });
  const fs = require('fs'), shots = [];
  await Promise.all(jobs.map(async (job, i) => {
    const [sz, pos, fl, pitch] = job.split(':');
    const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
    p.on('pageerror', (e) => console.log(sz, 'FEHLER', e.message)); p.on('console', (m) => { if (['error', 'warning'].includes(m.type()) && !/404|GPU stall|Permissions/.test(m.text())) console.log(sz, m.text().slice(0, 300)); });
    await p.goto('http://localhost:' + (process.env.PORT ?? 8431) + '/?leer=1'); await p.waitForFunction(() => window.game?.mode === 'menu', null, { timeout: 30000, polling: 200 });
    const r = await p.evaluate(async ([sz, pos, fl, pitch]) => {
      game.hud.hideMenu(); game.state.reset(); const st = game.state.get(); st.flags.kapitel = 0;
      for (const f of (fl ?? '').split(',').filter(Boolean)) { const [k, v] = f.split('='); if (k.startsWith('clue')) st.clues.push(k.slice(5)); else st.flags[k] = v === undefined ? true : Number(v); }
      game.dialogue.run = async () => {}; try { await game.gotoScene(sz); } catch (e) { return `${sz} LADEFEHLER ${e.message ?? e.target?.src ?? e}`; } document.getElementById('fade').style.display = 'none';
      if (pos) { const [x, z, d] = pos.split(',').map(Number); game.player.place(x, z, d * Math.PI / 180); game.camera.reset(d * Math.PI / 180); if (pitch) game.camera.setPitch(Number(pitch)); }
      const t = performance.now(); await new Promise((r) => setTimeout(r, 1800)); const f0 = game.renderer.three.info.render.frame; const t0 = performance.now(); await new Promise((r) => setTimeout(r, 1000));
      const i = game.renderer.three.info.render; return `${sz}: ${i.calls} Aufrufe, ${i.triangles} Dreiecke`;
    }, [sz, pos, fl, pitch]);
    console.log(r); await p.bringToFront(); shots[i] = await p.screenshot({ type: 'jpeg', quality: 88 }); await p.close();
  }));
  const c = await b.newPage({ viewport: { width: Math.min(2, jobs.length) * 960, height: Math.ceil(jobs.length / 2) * 540 } });
  await c.setContent(`<body style="margin:0;display:grid;grid-template-columns:repeat(${Math.min(2, jobs.length)},960px)">${shots.map((s) => `<img width=960 height=540 src="data:image/jpeg;base64,${s.toString('base64')}">`).join('')}`);
  fs.writeFileSync(out, await c.screenshot({ type: 'jpeg', quality: 86 })); await b.close();
})();

// Spielt das ganze Spiel automatisch nach docs/story/loesung.md durch: node tools/durchspielen.cjs [bilderordner]
// Prüft dabei, ob jedes Ziel von Klepis Startpunkt aus erreichbar ist, und sammelt Fehler. PORT=8431 (Standard).
const { execSync } = require('child_process'), path = require('path'), fs = require('fs');
const { chromium } = require(path.join(execSync('npm root -g').toString().trim(), 'playwright'));
const PLAN = [
  ['geh', 'tuer'], ['tu', 'fenster'], ['tu', 'haustuer'], ['tu', 'anlage'], ['tu', 'tuer_sprechzimmer'], ['tu', 'ladestation'],
  ['tu', 'brandis', 'Haben Sie die Nachricht', 'Woran ist', 'Wer war', 'Ich lasse Sie'], ['tu', 'tuer'], ['tu', 'anlage'], ['tu', 'schirmstaender'], ['tu', 'dienstplan'],
  ['tu', 'mila', 'Ich habe gestern Abend', 'Kannst du an der Anlage', 'Was ist die Spritze', 'Danke, Mila'], ['tu', 'henneberger', 'Wann sind Sie', 'Wem gehört', 'Ich bin schon weg'], ['zieh', 'anruf', 'protokoll'],
  ['tu', 'tuer_labor'], ['tu', 'liste'], ['tu', 'kuehlschrank'], ['tu', 'tuer'], ['tu', 'tuer_alt'], ['tu', 'regal'], ['tu', 'wenning', 'Frau Sommer ist', 'Sie waren gestern', 'Was halten', 'Auf Wiedersehen'], ['tu', 'tuer'], ['tu', 'tuer_sprechzimmer'], ['tu', 'akte'], ['zieh', 'angst', 'anruf'],
  ['tu', 'engelhardt', '?schluss_geloescht'], ['warte', 'wohnung_sommer'],
  ['tu', 'dana', 'Wie haben Sie sie gefunden'], ['tu', 'kalender'], ['tu', 'kuechentisch'], ['tu', 'foto'], ['tu', 'telefon'], ['tu', 'bett'], ['tu', 'brueckner', 'Haben Sie gestern Abend'], ['tu', 'ausgang', 'Pflegedienst'],
  ['tu', 'ordner'], ['tu', 'papierkorb'], ['tu', 'tourenplan'], ['tu', 'dana', '?drei_tote'], ['tu', 'ausgang', 'Kranen'], ['tu', 'dana', '#rest', 'Fahren Sie nach Hause'], ['tu', 'ausgang', 'Praxis'], ['tu', 'kuehlschrank'], ['tu', 'mila'],
  ['zieh', 'geschwitzt', 'keine_diabetikerin'], ['zieh', 'schluss_unterzucker', 'insulin_fehlt'], ['zieh', 'kalender_abdruck', 'brueckner_schritt'], ['zieh', 'vorabend', 'schluss_arztbesuch'], ['zieh', 'drei_tote', 'kartenrunde'], ['tu', 'mila', '#erste', '?schluss_insulin'], ['warte', 'friedhof'],
  ['tu', 'wenning'], ['tu', 'engelhardt'], ['tu', 'brandis', 'Ich bin auf Ihrer Seite'], ['tu', 'dana'], ['tu', 'rottmann'], ['tu', 'ausgang', 'Rottmann'],
  ['tu', 'modell'], ['tu', 'rottmann', 'Was haben Sie mit Doktor Brandis', 'Danke für Ihre Zeit'], ['tu', 'ausgang', 'Praxis', 'Darauf antworte ich nicht', 'Er hat die Decke'], ['warte', 'empfang'],
  ['tu', 'mila', 'Pflegedienst'], ['warte', 'pflegedienst'], ['tu', 'ausgang', 'Keller'], ['warte', 'keller'], ['tu', 'ausgang', 'Noch einmal zum Pflegedienst'], ['warte', 'pflegedienst'], ['tu', 'telefon_dana'], ['tu', 'tassen'], ['tu', 'ausgang', 'Keller'], ['tu', 'karteikarten'], ['tu', 'ausgang', 'Praxis'],
  ['tu', 'tuer_labor'], ['tu', 'drucker'], ['tu', 'tuer'], ['tu', 'haustuer', 'Marienhöhe'], ['tu', 'nachttisch'], ['tu', 'helga', 'Was macht Ihr Mann'], ['tu', 'ausgang', 'Praxis'], ['tu', 'henneberger', '?druckprotokoll'],
  ['tu', 'haustuer', 'Rottmann'], ['tu', 'rottmann_tot'], ['tu', 'glaeser'], ['tu', 'papier'], ['tu', 'tresor'], ['zieh', 'schuhe_schreibtisch', 'wenning_schuhe'], ['warte', 'empfang_nacht'],
  ['tu', 'anlage'], ['tu', 'tuer_alt'], ['tu', 'foto'], ['tu', 'regal'], ['tu', 'tuer_nacht'], ['tu', 'tuer_sprechzimmer', '?heimrechnung', '?obduktion', '?karteikarten', '?heimrechnung', '?kaffee', 'Wovor haben Sie Angst', 'Ihre Frau wartet'], ['warte', 'empfang'],
  ['tu', 'henneberger'], ['tu', 'mila'], ['tu', 'karte'], ['tu', 'engelhardt'], ['tu', 'tuer_sprechzimmer'], ['tu', 'brandis'], ['tu', 'akte'], ['titel'],
];
(async () => {
  const dir = process.argv[2]; if (dir) fs.mkdirSync(dir, { recursive: true });
  const b = await chromium.launch({ channel: 'chrome', args: ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist', '--mute-audio', '--autoplay-policy=no-user-gesture-required'] });
  const p = await b.newPage({ viewport: { width: 1280, height: 720 } }); const fehlt = new Set(), err = [];
  p.on('pageerror', (e) => err.push(e.message)); p.on('console', (m) => { if (['error', 'warning'].includes(m.type()) && !/404|GPU stall|Permissions/.test(m.text())) err.push(m.text().slice(0, 300)); }); p.on('response', (r) => { if (r.status() === 404) fehlt.add(decodeURI(new URL(r.url()).pathname)); });
  await p.goto(`http://localhost:${process.env.PORT ?? 8431}/`); await p.waitForFunction(() => window.game?.mode === 'menu', null, { timeout: 30000, polling: 200 });
  await p.evaluate(() => {
    const g = game, W = (ms) => new Promise((r) => setTimeout(r, ms)), taste = (k) => ({ has: (x) => x === k });
    g.hud.fade = async (v) => { document.getElementById('fade').style.opacity = v; }; g.hud.chapter = async () => {}; g.settings.voice = 0; g.audio.say = async () => true; g.audio.hasVoice = () => true;
    const st = () => g.state.get(), liste = () => [...document.querySelectorAll('#dlg-choices button')];
    window.T = { log: [],
      async ruhe(antw = []) { // Gespräche und Zwischensequenzen bis zur nächsten freien Bewegung abarbeiten
        for (let i = 0; i < 4000; i++) {
          if (g.mode === 'play') { await W(60); if (g.mode === 'play') return antw; }
          if (g.mode === 'menu') return antw;
          if (g.mode === 'cutscene') { document.getElementById('cut-skip').click(); await W(30); continue; }
          if (g.mode === 'dialogue') {
            const l = liste();
            if (l.length) {
              const a = antw[0]; let z;
              if (a === '#rest') { z = l.find((x) => !x.classList.contains('present') && !T.schon.has(x.textContent) && !/Fahren Sie nach Hause/.test(x.textContent)); if (!z) { antw.shift(); continue; } }
              else if (a === '#erste') { z = l[0]; antw.shift(); }
              else if (a?.startsWith('?')) { z = l.find((x) => x.classList.contains('present')); if (z) { antw.shift(); z.click(); await W(40); const n = g.data.clues[a.slice(1)].name, e = [...document.querySelectorAll('#nb-list button')].find((x) => x.textContent === n); if (!e) throw Error(`Hinweis ${a} nicht im Notizbuch`); e.click(); await W(20); document.querySelector('#nb-detail .action').click(); await W(40); continue; } }
              else if (a) { z = l.find((x) => x.textContent.includes(a)); if (z) antw.shift(); }
              z ??= antw.length ? l.find((x) => !x.classList.contains('present') && !T.schon.has(x.textContent)) ?? l.filter((x) => !x.classList.contains('present')).at(-1) : l.filter((x) => !x.classList.contains('present')).at(-1) ?? l.at(-1);
              T.schon.add(z.textContent); z.click(); await W(15); continue;
            }
            g.dialogue.update(0, taste('use')); await W(4); continue;
          }
          await W(30);
        }
        throw Error(`hängt in Modus ${g.mode}, Ziel: ${st().goal}, Auswahl: ${liste().map((x) => x.textContent).join(' | ')}`);
      }, schon: new Set(),
      weg(id) { // Rastersuche: Kommt Klepi in Reichweite?
        const t = g.world.target(id), s = 0.12, von = g.player.pos.clone(), q = [[Math.round(von.x / s), Math.round(von.z / s)]], da = new Set([q[0].join()]); let k = 0, best = null, bd = 1e9;
        while (q.length && k++ < 30000) { const [x, z] = q.shift(), P = { x: x * s, z: z * s }; const d = Math.hypot(P.x - t.pos.x, P.z - t.pos.z); if (d < t.radius - 0.05 && d < bd) { bd = d; best = P; }
          for (const [a, c] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const n = [x + a, z + c], key = n.join(); if (da.has(key)) continue; da.add(key); const e = { x: n[0] * s, z: n[1] * s }, f = { ...e }; g.world.resolve(e, 0.22); if (Math.hypot(e.x - f.x, e.z - f.z) < 0.02) q.push(n); } }
        return best;
      },
      async tu(id, ...antw) {
        const t = g.world.target(id); if (!t) throw Error(`${id} gibt es in ${st().scene} nicht`); if (!t.active) throw Error(`${id} in ${st().scene} ist nicht aktiv (Kapitel ${st().flags.kapitel})`);
        const P = T.weg(id); if (!P) { T.log.push(`NICHT ERREICHBAR: ${st().scene}/${id}`); } else { g.player.place(P.x, P.z, Math.atan2(t.pos.x - P.x, t.pos.z - P.z)); }
        const n = g.world.nearest(g.player.pos, g.player.heading); if (n?.id !== id) T.log.push(`${st().scene}/${id}: angeboten wird ${n?.id}`);
        const sc = st().scene; if (t.def.to && !t.def.run) g.gotoScene(t.def.to, t.def.spawn); else g.dialogue.run(t.def.run ?? t.id, { focus: t.kind === 'npc' ? t.pos : null }); await W(50);
        const rest = await T.ruhe(antw); if (rest.length) T.log.push(`${sc}/${id}: Antworten nicht gebraucht: ${rest.join(' | ')}`);
      },
      async zieh(a, c) { const n = st().deductions.length; g.notebook.open(); await W(20); const f = (x) => [...document.querySelectorAll('#nb-list button')].find((e) => e.textContent === g.data.clues[x].name); if (!f(a) || !f(c)) throw Error(`Schluss ${a}+${c}: Hinweis fehlt`); f(a).click(); await W(10); document.querySelector('#nb-detail .action').click(); await W(10); f(c).click(); await W(50); g.notebook.close(); await T.ruhe(); if (st().deductions.length === n) throw Error(`Schluss ${a}+${c} kam nicht`); },
    };
  });
  let nr = 0, letzte = '';
  const lauf = async (f, ...a) => p.evaluate(([f, a]) => window.T[f](...a), [f, a]);
  try {
    p.evaluate(() => { game.newGame(); }); await p.waitForTimeout(400); await lauf('ruhe');
    for (const [art, ...a] of PLAN) {
      if (art === 'tu' || art === 'geh') await lauf('tu', ...a); else if (art === 'zieh') await lauf('zieh', ...a); else if (art === 'waehle') await lauf('ruhe', a);
      const s = await p.evaluate(() => ({ m: game.mode, s: game.state.get().scene, k: game.state.get().flags.kapitel }));
      if (art === 'warte' && s.s !== a[0]) throw Error(`erwartet ${a[0]}, bin in ${s.s}`); if (art === 'titel' && s.m !== 'menu') throw Error('kein Abspann');
      if (s.s + s.k !== letzte) { letzte = s.s + s.k; console.log(`Kapitel ${s.k}: ${s.s}`); if (dir) { await p.waitForTimeout(700); await p.screenshot({ path: path.join(dir, `${String(nr++).padStart(2, '0')}_k${s.k}_${s.s}.jpg`), type: 'jpeg', quality: 80 }); } }
    }
    console.log('DURCHGESPIELT');
  } catch (e) { console.log('ABBRUCH:', e.message.split('\n')[0]); if (dir) await p.screenshot({ path: path.join(dir, 'abbruch.jpg'), type: 'jpeg' }); }
  const r = await p.evaluate(() => ({ log: T.log, st: game.state.get() })); console.log([...new Set(r.log)].join('\n')); console.log(`Hinweise ${r.st.clues.length}, Schlüsse ${r.st.deductions.length}, Merker ${JSON.stringify(r.st.flags).slice(0, 700)}`);
  console.log('Fehlende Dateien:', fehlt.size, [...fehlt].slice(0, 12).join(' ')); console.log('Konsole:', [...new Set(err)].slice(0, 12).join('\n') || 'sauber'); await b.close();
})();

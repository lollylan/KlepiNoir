# Klepi Noir

3D-Detektivspiel im Browser (Film noir, dritte Person). Protagonist ist Klepi, Florians kleiner Praxisroboter. Arbeitstitel. Repo: https://github.com/lollylan/ReachyNoir, Ziel GitHub Pages.

## Arbeitsteilung (Florian, 26.12.2026)

1. Gerüst und Grobplanung: erledigt.
2. Geschichte, Figuren, Fall: Fable, nach `docs/HANDOFF-STORY.md`.
3. Welt, Bilder, Clips, Stimmen, Musik, Ausbau: Opus, nach `docs/HANDOFF-OPUS.md`.

## Regeln

- Statische Seite, kein Build-Schritt, keine Pakete von fremden Servern zur Laufzeit. Bibliotheken liegen in `vendor/` (Three.js r188).
- `src/` kennt keine Geschichte, `content/` enthält sie ganz. Format: `docs/INHALT-FORMAT.md`.
- Alle Medien entstehen lokal (ComfyUI, Qwen3-TTS, Blender). Ablauf: `docs/PRODUKTION.md`. Klepis Stimme und Modell kommen aus dem Skill `klepi-film` und bleiben unverändert.
- Fehlende Medien dürfen das Spiel nie anhalten: stumm, Texttafel oder Platzhalterfigur.
- Sprache im Spiel, in Kommentaren und Doku: Deutsch. Bezeichner im Code englisch.
- Oberfläche: Skill `impeccable` gilt (Florians globale Anweisung). Keine Emoji als Icons, keine Kicker über Überschriften.
- Hochladen, Pages, Commits nur auf Florians Wunsch.

## Befehle

```bash
start.bat                      # Spiel auf http://localhost:8431/ (?szene=<id>&spawn=<name> springt direkt hinein)
node tools/pruefe.mjs          # Inhalte prüfen, nach jeder Änderung an content/
node tools/stimmen.mjs         # Sprachliste und assets/voice/index.json
PYTHONUTF8=1 ~/Documents/PraxisDefense-Werbung/tts-venv/Scripts/python.exe tools/tts.py [stimme]
```

Im Browser gibt `window.game` Zugriff auf alles (`game.state.get()`, `game.player.place(x, z)`, `game.gotoScene(id)`). Der eingebaute Browser drosselt die Bildrate, wenn sein Fenster verdeckt ist; dann wirken Abläufe langsam, ohne dass etwas kaputt ist.

## Aufbau

```
index.html            Oberfläche (DOM), lädt src/main.js
src/main.js           Start, Modi, Schleife
src/engine/           renderer (Noir-Filter), audio, input, assets
src/game/             script (Parser .noir), dialogue, world, player, camera, notebook, cutscene, state
src/ui/               hud (Anzeigen, Menüs), style.css
content/              Geschichte: game, characters, clues, deductions, scenes, scripts, cutscenes
assets/               was das Spiel lädt: models, voice, music, ambience, sfx, video, img, fonts
tools/                pruefe.mjs, stimmen.mjs, tts.py
produktion/           Rohmaterial, nicht im Repo
docs/                 Format, Produktion, Handoffs, später story/
```

Die Inhalte `demo_*` sind der Prototyp und verschwinden, sobald die echte Geschichte spielbar ist.

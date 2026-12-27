# Klepi Noir

3D-Detektivspiel im Browser (Film noir, dritte Person). Protagonist ist Klepi, Florians kleiner Praxisroboter. Arbeitstitel. Repo: https://github.com/lollylan/ReachyNoir, Spiel: https://lollylan.github.io/ReachyNoir/ (GitHub Pages, Zweig `main`).

## Arbeitsteilung (Florian, 26.12.2026)

1. Gerüst und Grobplanung: erledigt.
2. Geschichte, Figuren, Fall: erledigt (27.12.2026). Stand und Unterlagen: `docs/story/stand.md`.
3. Welt, Bilder, Clips, Stimmen, Musik, Ausbau: gebaut in der Nacht zum 27.12.2026, wartet auf Florians Abnahme. Stand: `docs/story/stand.md`.

## Regeln

- Statische Seite, kein Build-Schritt, keine Pakete von fremden Servern zur Laufzeit. Bibliotheken liegen in `vendor/` (Three.js r188).
- `src/` kennt keine Geschichte, `content/` enthält sie ganz. Format: `docs/INHALT-FORMAT.md`.
- Alle Medien entstehen lokal (ComfyUI, Qwen3-TTS, Blender). Ausnahme mit Florians Ja vom 27.12.2026: 3D-Personen kommen aus Meshy (Cloud). Alle 27 im Spiel benutzten Figuren sind Modelle. Ablauf: `docs/PRODUKTION.md`. Klepis Stimme und Modell kommen aus dem Skill `klepi-film` und bleiben unverändert.
- Fehlende Medien dürfen das Spiel nie anhalten: stumm, Texttafel oder Platzhalterfigur.
- Sprache im Spiel, in Kommentaren und Doku: Deutsch. Bezeichner im Code englisch.
- Oberfläche: Skill `impeccable` gilt (Florians globale Anweisung). Keine Emoji als Icons, keine Kicker über Überschriften.
- Hochladen, Pages, Commits nur auf Florians Wunsch.

## Befehle

```bash
start.bat                      # Spiel auf http://localhost:8431/ (?szene=<id>&spawn=<name> springt direkt hinein)
node tools/pruefe.mjs          # Inhalte prüfen, nach jeder Änderung an content/
node tools/stimmen.mjs         # Sprachliste und assets/voice/index.json
node tools/durchspielen.cjs    # spielt automatisch von Anfang bis Abspann (Server muss laufen)
node tools/figurenschau.cjs a.jpg    # alle Personen an ihrem Platz im Spiel
node tools/bild.cjs a.jpg empfang_nacht:0,2,180   # Prüfbild aus dem Spiel: szene:x,z,richtung:merker=wert
PYTHONUTF8=1 ~/Documents/PraxisDefense-Werbung/tts-venv/Scripts/python.exe tools/tts.py [stimme]
```

Im Browser gibt `window.game` Zugriff auf alles (`game.state.get()`, `game.player.place(x, z)`, `game.gotoScene(id)`). Der eingebaute Browser drosselt die Bildrate, wenn sein Fenster verdeckt ist; dann wirken Abläufe langsam, ohne dass etwas kaputt ist.

## Aufbau

```
index.html            Oberfläche (DOM), lädt src/main.js
src/main.js           Start, Modi, Schleife
src/engine/           renderer (Noir-Filter), licht (Lichtkarten, Spiegelung), audio, input, assets
src/game/             script (Parser .noir), dialogue, world, player, camera, notebook, cutscene, state
src/ui/               hud (Anzeigen, Menüs), style.css
content/              Geschichte: game, characters, clues, deductions, scenes, scripts, cutscenes
assets/               was das Spiel lädt: models, voice, music, ambience, sfx, video, img, fonts
tools/                pruefe, stimmen, tts, durchspielen; blender/ (Räume), bilder_liste, medien, clips, musik, toene
produktion/           Rohmaterial, nicht im Repo
docs/                 Format, Produktion, Handoffs, story/ (Bibel, Wahrheit, Figuren, Schauplätze, Stil, Lösung, Stand)
```

Das Spiel ist von Prolog bis Abspann fertig ausgebaut. Texte in `content/scripts/` nicht ohne Rücksprache mit Florian ändern: Alles ist vertont, jede geänderte Zeile kostet eine neue Aufnahme (`stimmen.mjs`, `tts.py`).

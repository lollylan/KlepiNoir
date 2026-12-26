# Produktion: Stimmen, Musik, Bilder, Clips, Modelle

Alles entsteht lokal auf Florians Rechner (RTX 4090, ComfyUI auf Port 8000, Blender mit MCP). Keine Cloud-Generatoren. Rohmaterial liegt in `produktion/` und wird nicht hochgeladen; ins Repo kommt nur, was das Spiel lädt (`assets/`).

Claude kann Bilder ansehen, aber nichts hören. Klang nur messen (Länge, Pegel, Rücktranskription) und das offen sagen; Stimmen und Musik nimmt Florian nach Gehör ab.

## Wo was liegt

| Art | Datei | Format |
|---|---|---|
| Stimme | `assets/voice/<sprecher>/<schlüssel>.mp3` | mono, 96 kbit; Name vergibt `tools/stimmen.mjs` |
| Musik | `assets/music/<id>.mp3` | nahtlose Schleife, etwa 160 kbit |
| Kulisse | `assets/ambience/<id>.mp3` | nahtlose Schleife (Regen, Flur, Straße) |
| Geräusch | `assets/sfx/<id>.mp3` | kurz; `tick`, `click`, `clue`, `deny` erzeugt das Spiel selbst |
| Clip | `assets/video/<id>.mp4` | H.264, 1280×720, ohne Tonspur oder stumm, 3–8 s |
| Standbild | `assets/img/cut/<id>.jpg` | 1920×1080, JPEG 85 |
| Porträt | `assets/img/figuren/<id>[_stimmung].jpg` | 3:4, etwa 600×800 |
| Hinweisbild | `assets/img/hinweise/<id>.jpg` | beliebig, höchstens 800 px |
| Modell | `assets/models/...glb` | siehe unten |

Fehlt eine Datei, läuft das Spiel trotzdem (stumm, Texttafel, Platzhalterfigur). `node tools/pruefe.mjs` listet, was noch fehlt.

## Stimmen

```bash
PY=~/Documents/PraxisDefense-Werbung/tts-venv/Scripts/python.exe; export PYTHONUTF8=1
node tools/stimmen.mjs            # schreibt produktion/stimmen/offen.json
$PY tools/tts.py                  # alle offenen Zeilen; oder: $PY tools/tts.py brandt --max 5
node tools/stimmen.mjs            # aktualisiert assets/voice/index.json
```

- Modell: Qwen3-TTS 0.6B Base als Stimmklon, wie im Skill `klepi-film`. Gemessen am 26.12.2026: 14 Zeilen in 41 s.
- Klepi spricht mit seiner festen Stimme (`~/.claude/skills/klepi-film/assets/klepi/stimme.wav`), ohne dass hier eine Vorlage liegen muss. „Klepi“ wird als „Klehpi“ vertont (`produktion/stimmen/aussprache.json`).
- Jede andere Figur braucht `produktion/stimmen/vorlagen/<stimme>.wav` und `.txt` (5 bis 15 s, genauer Wortlaut). Woher die Vorlagen kommen, ist offen: per Voice-Design-Modell aus einer Beschreibung, oder eingesprochen und verfremdet. Vor dem Massenlauf je Figur drei Probezeilen an Florian schicken.
- Die Stimmung in `[klammern]` wirkt bisher nur auf das Porträt, nicht auf die Stimme. Wer das will, braucht je Stimmung eine eigene Vorlage (`brandt_nervoes.wav`) und eine kleine Erweiterung in `tts.py`.
- Nach Textänderungen meldet `stimmen.mjs` verwaiste Aufnahmen. Löschen erst, wenn der neue Text steht.
- Stolpersteine der deutschen Aussprache stehen im Skill `klepi-film` (Abschnitt Drehbuchregeln), sie gelten hier genauso.

## Musik und Kulisse

ACE Music (Flash) in ComfyUI, wie im Skill `werbespot` (`spot.py music`). Je Schauplatz oder Stimmung ein Stück, nahtlos geschnitten mit `schleife.py` aus dem Skill `klepi-film`. Florian wählt nach Gehör aus drei bis vier Varianten, zuerst für das Hauptthema. `ffmpeg` liegt nicht im Pfad; MP3 schreibt man mit PyAV (Muster in `tools/tts.py`, Funktion `mp3`).

## Bilder und Clips für Zwischensequenzen

- Standbilder: Qwen-Image 2.1 (nimmt Referenzbilder für gleichbleibende Figuren), etwa 22 s je Bild. Krea 2 Turbo ist schneller, hält Figuren aber nicht.
- Clips: MiniMax H3 Image-to-Video aus dem Standbild. Lizenzlage ist Florian bekannt, nicht nachfragen.
- Bildmodelle treffen Klepi nie genau. Entweder Einstellungen ohne Klepi (sein Blick, Hände, Orte, Gegenüber), oder Klepi als Platzhalter ins Bild und danach aus Blender einsetzen (Verfahren im Skill `klepi-film`, `references/szenen.md`).
- Ein einheitlicher Look entscheidet mehr als Auflösung. Vor der Serie ein Stilblatt festlegen (Schwarzweiß mit einer Akzentfarbe, hartes Seitenlicht, Körnung) und als festen Prompt-Baustein führen.
- Geschriebene MP4 prüfen: Der Skill `klepi-film` kennt einen Fehler mit genullten Blöcken und umgeht ihn mit `mp4sicher.py`.

## 3D-Modelle

- Klepi: `assets/models/klepi.glb`, vereinfacht aus dem eigenen `klepi.blend`. Die Originaldaten des Reachy Mini sind nur nicht-kommerziell lizenziert und bleiben draußen. Objektnamen `kopf`, `fuehler_L`, `fuehler_R` behalten, daran hängt die Bewegung.
- Schauplätze: in Blender bauen, als GLB exportieren, Namensregeln in `docs/INHALT-FORMAT.md`. Richtwerte: unter 150 000 Dreiecke und 8 MB je Schauplatz, Texturen höchstens 2048 px, Licht wo möglich in Texturen backen und im Spiel nur wenige echte Lichter mit Schatten (jede Schattenlampe kostet).
- Draco und Meshopt gehen erst, wenn die Decoder nach `vendor/` kopiert und in `src/engine/assets.js` angemeldet sind.
- Menschen: die teuerste Baustelle. Drei Stufen, die die Engine schon kann: Platzhalterfigur (Mantel und Hut), freigestelltes Ganzkörperbild (`billboard`), GLB (`model`). Empfehlung: Figuren im Raum als dunkle, stilisierte Gestalten, Gesichter und Ausdruck über die Porträts im Gespräch. Das passt zum Genre und hält den Aufwand im Rahmen.

## Veröffentlichen

Statische Seite ohne Build-Schritt. Repo: https://github.com/lollylan/ReachyNoir (öffentlich). GitHub Pages auf Zweig `main`, Wurzelordner; `.nojekyll` liegt bei. Three.js steckt fest in `vendor/` (keine fremden Server zur Laufzeit). Vor dem ersten Hochladen fehlen noch `LICENSE` und `CREDITS.md`.

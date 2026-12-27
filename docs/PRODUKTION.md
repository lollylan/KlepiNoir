# Produktion: Stimmen, Musik, Bilder, Clips, Modelle

Alles entsteht lokal auf Florians Rechner (RTX 4090, ComfyUI auf Port 8000, Blender mit MCP). Keine Cloud-Generatoren, mit einer Ausnahme: die 3D-Personen aus Meshy. Rohmaterial liegt in `produktion/` und wird nicht hochgeladen; ins Repo kommt nur, was das Spiel lädt (`assets/`).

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
- Die Vorlagen der anderen Figuren entwirft `tools/stimmvorlagen.py` mit Qwen3-TTS VoiceDesign aus einer Beschreibung, mehrere Durchgänge je Figur. Gemessen werden Stimmlage, Länge und Texttreue; die Wahl steht in `produktion/stimmen/proben/wahl.json`. Andere Fassung: Zahl dort ändern, `tools/stimmvorlagen.py --wahl` laufen lassen, die Aufnahmen der Figur in `assets/voice/<figur>` löschen, neu vertonen. Englische Beschreibungen treffen Geschlecht und Alter deutlich besser als deutsche.
- `tools/stimmen_pruefen.py --loeschen` hört alle Aufnahmen mit Whisper gegen und wirft auffällige weg; danach `tts.py --seed 2`, und so weiter, bis nichts mehr auffällt.
- Die Stimmung in `[klammern]` wirkt bisher nur auf das Porträt, nicht auf die Stimme. Wer das will, braucht je Stimmung eine eigene Vorlage (`brandt_nervoes.wav`) und eine kleine Erweiterung in `tts.py`.
- Nach Textänderungen meldet `stimmen.mjs` verwaiste Aufnahmen. Löschen erst, wenn der neue Text steht.
- Stolpersteine der deutschen Aussprache stehen im Skill `klepi-film` (Abschnitt Drehbuchregeln), sie gelten hier genauso.

## Musik und Kulisse

ACE Music (Flash) in ComfyUI: `tools/musik.py rechnen` (je Stück zwei Fassungen), `tools/musik.py schneiden` wählt nach Messwerten, schneidet nahtlos und schreibt `assets/music`. Andere Fassung: `produktion/musik/wahl.json` (`{ "mainkai": 2 }`), dann nur `schneiden mainkai`. Kulisse und Geräusche berechnet `tools/toene.py` ohne fremde Aufnahmen.

## Bilder und Clips für Zwischensequenzen

- Aufträge: `tools/bilder_liste.py portraet|stimmung|koerper|cut|hinweis|kulisse [id]` rechnet, `tools/medien.py` bringt alles in Spielform, `tools/clips.py rechnen` und `eintragen` machen Clips daraus. Stil: `docs/story/stil.md`.
- Standbilder: Qwen-Image 2.1 (nimmt Referenzbilder für gleichbleibende Figuren), etwa 22 s je Bild. Krea 2 Turbo ist schneller, hält Figuren aber nicht.
- Clips: MiniMax H3 Image-to-Video aus dem Standbild. Lizenzlage ist Florian bekannt, nicht nachfragen.
- Klepi kommt über Referenzbilder in Qwen-Image 2.1 fast genau heraus (Baustein `KLEPI` in `tools/bilder_liste.py`). Wo das nicht reicht: entweder Einstellungen ohne Klepi (sein Blick, Hände, Orte, Gegenüber), oder Klepi als Platzhalter ins Bild und danach aus Blender einsetzen (Verfahren im Skill `klepi-film`, `references/szenen.md`).
- Ein einheitlicher Look entscheidet mehr als Auflösung. Vor der Serie ein Stilblatt festlegen (Schwarzweiß mit einer Akzentfarbe, hartes Seitenlicht, Körnung) und als festen Prompt-Baustein führen.
- Geschriebene MP4 prüfen: Der Skill `klepi-film` kennt einen Fehler mit genullten Blöcken und umgeht ihn mit `mp4sicher.py`.

## 3D-Modelle

- Klepi: `assets/models/klepi.glb`, vereinfacht aus dem eigenen `klepi.blend`. Die Originaldaten des Reachy Mini sind nur nicht-kommerziell lizenziert und bleiben draußen. Objektnamen `kopf`, `fuehler_L`, `fuehler_R` behalten, daran hängt die Bewegung.
- Schauplätze: entstehen aus Skripten in `tools/blender/` (`bausatz.py` Grundkörper und Möbel, `schauplaetze.py` die elf Räume, `baue.py` Export und Lichtkarten). Ablauf:

```bash
PY=~/Documents/PraxisDefense-Werbung/tts-venv/Scripts/python.exe; export PYTHONUTF8=1
$PY tools/texturen.py        # Oberflächen (einmalig), Ziel produktion/texturen
$PY tools/schilder.py        # Pläne, Zettel, Schilder und Kulissenbilder als Texturen
"C:/Program Files/Blender Foundation/Blender 5.1/blender.exe" -b --factory-startup -P tools/blender/baue.py -- empfang --proben 384
$PY tools/lichtkarten.py     # Rohdaten in JPG umrechnen, Maßstab ins Szenen-JSON
node tools/bild.cjs probe.jpg empfang_nacht:0,2,180 empfang:0,2,180:kapitel=1   # Prüfbilder aus dem laufenden Spiel
```

  Nur das Licht geändert: `--nur-licht`. Lampen stehen im Szenen-JSON: `build` (rechnet das Spiel, nur ihr Streulicht wird gebacken) und `backen.lichter` (nur in der Lichtkarte). Nach jeder Änderung an der Geometrie neu backen, sonst passt die Lichtkarte nicht mehr.
- Richtwerte: unter 150 000 Dreiecke und 8 MB je Schauplatz, höchstens drei schattenwerfende Lampen.
- Draco und Meshopt gehen erst, wenn die Decoder nach `vendor/` kopiert und in `src/engine/assets.js` angemeldet sind.
- Menschen: freigestellte Ganzkörperbilder (`tools/bilder_liste.py koerper`, dann `tools/medien.py`). Gebogene Normalen, Schatten und Spiegelung macht das Spiel. Ausdruck tragen die Porträts.
- 3D-Personen: Was in `assets/models/figuren.json` steht, erscheint als Modell `assets/models/figuren/<look>.glb`, alles andere und jedes fehlende Modell als Bild. `sitzt`: dreht sich im Gespräch nicht. `h`: Höhe, sonst aus `koerper.json`. `turn`: Drehung in Grad.
  1. `$PY tools/figuren_vorlage.py <look>` stellt das Ganzkörperbild frei und setzt es auf Grau (`produktion/figuren3d/<look>_vorlage.png`).
  2. Meshy, Image to 3D: `meshy-t2.5`, 12000 Dreiecke (Wartende 9000), Textur `meshy-7`; mit Skelett `a-pose`, sonst ohne Vorgabe (15 Credits). Ablegen als `<look>_roh.glb`. Die Textur `meshy-n1` kostet gleich viel, macht aber trübe Augen. Höchstens zehn Aufträge zugleich.
  3. Nur Mila, Dana, Engelhardt, Wenning (stehend, Hände frei): Skelett (5) und Bewegung 244 „Idle 4“ (3). Ablegen als `<look>_idle.glb`. Wer Stock, Tasche, Schirm oder Klemmbrett hält, bleibt in fester Haltung.
  4. `blender -b --factory-startup --python tools/blender/figuren.py -- <look>` verkleinert auf 1024er WebP (0,4 bis 0,9 MB, zusammen 14 MB).
  5. `node tools/figurenschau.cjs schau.jpg` zeigt alle im Spiel. Vergleich mit den Bildern: `?figuren=bild` an die Adresse hängen.
  Meshy dreht jede Figur nach vorn, auch wenn das Bild sie von hinten zeigt (`rottmann_tot`, deshalb `turn`).

## Veröffentlichen

Statische Seite ohne Build-Schritt. Repo: https://github.com/lollylan/ReachyNoir (öffentlich). GitHub Pages auf Zweig `main`, Wurzelordner; `.nojekyll` liegt bei. Three.js steckt fest in `vendor/` (keine fremden Server zur Laufzeit). `LICENSE` (MIT) und `CREDITS.md` liegen bei.

## Ganzes Spiel prüfen

`node tools/durchspielen.cjs [bilderordner]` spielt vom Titel bis zum Abspann nach `docs/story/loesung.md`, prüft die Erreichbarkeit aller Ziele und sammelt Fehler (braucht den laufenden Server; `PORT=` für einen anderen Port).

Nie zwei Modelle gleichzeitig auf der Grafikkarte rechnen: Qwen-Image, H3 und das Backen in Blender brauchen den Speicher jeweils allein, sonst dauert alles zehnmal so lang.

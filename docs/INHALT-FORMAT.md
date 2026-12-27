# Inhalts-Format

Alles, was das Spiel erzählt, steht in `content/`. Die Engine in `src/` kennt keine Geschichte. Wer Inhalte schreibt, fasst `src/` nicht an.

```
content/
  game.json            Titel, Start, Kapitel, Spielfigur
  characters.json      Figuren (Name, Stimme, Bilder, Modell)
  clues.json           Hinweise fürs Notizbuch
  deductions.json      Schlüsse: zwei Hinweise ergeben einen dritten
  scenes/<id>.json     Schauplatz: Geometrie, Licht, Figuren, Anklickbares
  scripts/<id>.noir    Drehbuch: alle Texte und die gesamte Spiellogik
  cutscenes/<id>.json  Zwischensequenz: Einstellungen mit Bild/Clip und Sprechzeilen
```

Nach jeder Änderung: `node tools/pruefe.mjs`. Es meldet tote Verweise, fehlende Figuren und Hinweise, unbekannte Befehle, nie aufgerufene Knoten und zählt Zeilen und Wörter.

## Drehbuch (`.noir`)

Ein Drehbuch besteht aus Knoten. Ein Schauplatz `buero` hat das Drehbuch `scripts/buero.noir`; jeder Hotspot und jede Figur dort startet den Knoten mit der eigenen id (oder `run`). Drehbücher ohne Schauplatz (z. B. `verhoer_brandt.noir`) ruft man mit `datei#knoten` auf.

```
# Kommentar

=== knotenname
FIGUR: Gesprochener Text.
FIGUR [stimmung]: Text mit Stimmung. Lange Zeilen dürfen
  in der nächsten Zeile weitergehen.
KLEPI [gedanke]: Innerer Monolog, kursiv, „Klepi denkt“.
@befehl argumente
* Antwort, die der Spieler wählen kann -> zielknoten
* Nur einmal wählbar -> ziel {once}
* Nur unter Bedingung -> ziel {if merker & !anderer}
? hinweis_id -> ziel        # Spieler legt diesen Hinweis vor
? * -> ziel                 # Spieler legt irgendeinen anderen vor
```

Ablauf eines Knotens: Zeilen und Befehle von oben nach unten, danach die Auswahl. Ohne Auswahl und ohne `@goto` endet das Gespräch. Ziel `END` beendet es ausdrücklich. Gibt es `?`-Zeilen, erscheint automatisch „Einen Hinweis vorlegen“ (öffnet das Notizbuch).

`{if …}` und `{once}` gehen an jeder Zeile, auch an Sprechzeilen und Befehlen. `{once}` an einer Sprechzeile: wird nur beim ersten Mal gesagt.

### Befehle

| Befehl | Wirkung |
|---|---|
| `@set merker` · `@set zahl = 3` · `@set zahl += 1` | Merker setzen oder zählen |
| `@clue id` | Hinweis ins Notizbuch (mit Meldung, nur beim ersten Mal) |
| `@person id` | Figur im Notizbuch freischalten (passiert auch automatisch, sobald sie spricht) |
| `@goal Text` | Zielanzeige oben links setzen |
| `@goto knoten` · `@goto datei#knoten` | weiter in anderem Knoten |
| `@if bedingung -> knoten` | bedingter Sprung |
| `@end` | Gespräch sofort beenden |
| `@scene id [startpunkt]` | Schauplatz wechseln (beendet das Gespräch) |
| `@cutscene id` | Zwischensequenz abspielen, danach geht das Gespräch weiter |
| `@chapter id` | Kapiteltafel zeigen (Titel aus `game.json`) |
| `@music id` · `@ambience id` · `@sfx id` | Ton wechseln (`aus` = still) |
| `@wait sekunden` · `@fade aus` · `@fade an` | Pause, Ab- und Aufblende. Zeilen und Kapiteltafel nach `@fade aus` erscheinen auf Schwarz |
| `@look ziel_id` | Kamera nimmt einen Hotspot oder eine Figur mit ins Bild |
| `@save` · `@credits` | speichern, Abspann und zurück zum Titel |

### Bedingungen

`merker`, `!merker`, `zahl >= 2`, `clue:id` (Hinweis vorhanden), `seen:datei#knoten` (Knoten schon gelaufen). `&` ist und, `|` ist oder, `|` bindet schwächer. Keine Klammern.

### Stimmungen

Frei wählbar, aber einheitlich halten: Je Stimmung kann eine Figur ein eigenes Porträt haben (`portraits` in `characters.json`). Vorschlag: `neutral` (Standard, weglassen), `kalt`, `nervoes`, `wuetend`, `traurig`, `spoettisch`, `leise`. `gedanke` ist fest für Klepis inneren Monolog.

### Vertonung

Jede Sprechzeile bekommt ihren Dateinamen aus Sprecher und Wortlaut. Umstellen kostet nichts. Wer den Text einer Zeile ändert, entwertet ihre Aufnahme; `node tools/stimmen.mjs` nennt sie dann als verwaist. Deshalb Texte erst fertig schreiben, dann vertonen. Zeilen kurz und sprechbar halten, Zahlen und Abkürzungen ausschreiben, Aussprachehilfen nicht in den Text, sondern nach `produktion/stimmen/aussprache.json`.

## Figuren (`characters.json`)

```json
"brandt": {
  "name": "Herr Brandt", "role": "Nachtwächter", "about": "Text fürs Notizbuch.",
  "voice": "brandt",               // Stimmvorlage produktion/stimmen/vorlagen/brandt.wav
  "color": "#e3aa4c",              // Farbe des Namens im Gespräch
  "portrait": "assets/img/figuren/brandt.jpg",
  "portraits": { "nervoes": "assets/img/figuren/brandt_nervoes.jpg" },
  "model": "assets/models/figuren/brandt.glb",   // oder
  "billboard": "assets/img/figuren/brandt_ganz.png",  // freigestelltes Ganzkörperbild
  "height": 1.82, "hat": true,
  "facts": [ { "if": "brandt_gelogen", "text": "Zusatz im Notizbuch, sobald die Bedingung gilt." } ],
  "hidden": false                  // true: taucht im Notizbuch nicht auf
}
```

Der Schlüssel ist der Sprechername klein geschrieben (`BRANDT:` im Drehbuch). Ohne Modell und Bild steht eine Platzhalterfigur mit Mantel und Hut da.

## Hinweise und Schlüsse

```json
// clues.json
"schluessel": { "name": "Schlüssel im Papierkorb", "text": "Was Klepi dazu notiert.", "image": "assets/img/hinweise/schluessel.jpg" }

// deductions.json
{ "id": "insider", "from": ["schublade", "schluessel"], "name": "Kein Einbruch", "text": "Begründung.",
  "set": "weiss_insider",        // Merker, optional
  "clue": "schluss_insider",     // neuer Hinweis, der wiederum vorgelegt werden kann, optional
  "run": "buero#schluss",        // Knoten, der danach läuft, optional
  "if": "kapitel >= 2",          // erst möglich, wenn …, optional
  "tip": "Denkanstoß.",          // erste Stufe des Tippknopfs im Notizbuch (nur Text, nicht vertont)
  "wichtig": "kapitel == 2" }    // solange das gilt, kommt dieser Schluss beim Tipp zuerst, optional
```

Der Tippknopf hilft in drei Stufen: `tip`, dann der erste Hinweis aus `from`, dann beide.

Schlüsse sind der Ort für Wendungen: Der Spieler kombiniert selbst, das Spiel bestätigt. Falsche Kombinationen kosten nichts.

## Schauplatz (`scenes/<id>.json`)

Maße in Metern, `[x, z]` ist die Bodenebene, `[x, y, z]` mit Höhe. Winkel in Grad. Klepi ist 0,55 m groß.

```json
{
  "id": "buero", "name": "Büro, kurz vor Mitternacht",
  "bounds": [-5, -4, 5, 4],                      // Klepi bleibt in diesem Rechteck
  "atmo": { "sky": "#04050a", "fog": 0.03, "ambient": 0.5, "rain": false,
            "music": "buero_nacht", "ambience": "regen_innen",
            "grade": { "saturation": 0.2, "contrast": 1.15 } },
  "camera": { "mode": "follow", "distance": 3.0 },
  "spawns": { "default": { "pos": [-3.2, 2.2], "dir": 120 } },
  "onEnter": { "run": "ankunft", "once": true },
  "model": "assets/models/schauplaetze/buero.glb",
  "build": [ … ],
  "hotspots": [ { "id": "schublade", "pos": [-0.85, 0.5, -1.55], "label": "Schublade", "verb": "Untersuchen" },
                { "id": "tuer", "pos": [4.6, 0.6, 2.6], "label": "Flur", "to": "flur", "spawn": "buero" } ],
  "npcs": [ { "id": "brandt", "pos": [2.2, 0.6], "dir": -120, "run": "brandt", "if": "!brandt_weg" } ]
}
```

- **Hotspot:** `run` startet einen Knoten (Standard: die id), `to`/`spawn` wechselt direkt den Schauplatz, `if` blendet ihn ein und aus, `radius` (Standard 1,3 m), `glint: false` ohne Glanzpunkt.
- **Figur:** `character` (Standard: die id), `run`, `if`, `fixed: true` dreht sich nicht zum Spieler.
- **Kamera:** `follow` (frei drehbar) oder `fixed` mit `shots: [{ "pos": [x,y,z], "zone": [x0,z0,x1,z1], "fov": 35, "track": true }]`. Die Einstellung wechselt hart, sobald Klepi eine andere Zone betritt; `track: false` plus `look` hält die Kamera starr.
- **grade:** `bloom, exposure, saturation, accent, contrast, vignette, grain, shadowTint, highTint`. `saturation` nahe 0 ist Schwarzweiß, `accent` lässt Rot und Bernstein trotzdem farbig (Neon, Lampen, Blut).

### Geometrie: zwei Wege, auch gemischt

**1. Bauteile in `build`** (schnell, für Blockout):

| type | Felder |
|---|---|
| `floor` | `size [b,t]`, `pos [x,z]`, `color`, `rough`, `map` |
| `wall` | `from [x,z]`, `to [x,z]`, `h`, `t`, `color` (kollidiert; die Kamera rückt näher, statt dahinter zu verschwinden) |
| `box` | `pos [x,y,z]` (Mitte), `size [b,h,t]`, `rot`, `color`, `emissive`, `collide` |
| `cyl` | `pos`, `r`, `r2`, `h`, `color`, `collide` |
| `light` | `kind`: `point`, `spot`, `blinds` (Spot mit Jalousie-Schatten), `ambient`, `hemi`; `pos`, `target`, `color`, `intensity`, `angle`, `dist`, `flicker` (0–1), `shadow` |
| `neon` | `text`, `pos`, `rot`, `size [b,h]`, `color`, `flicker` |
| `prop` | `model` (GLB), `pos`, `rot`, `height` oder `scale`, `collide` (`[b,t]` oder Radius) |
| `strahl` | sichtbarer Lichtkegel im Dunst: `pos`, `target`, `angle`, `color`, `staerke` |
| `figur` | unbeteiligte Person (nur Bild): `look`, `pos [x,z]`, `dir`, `grenze` |

Jedes Bauteil darf `if` haben und erscheint dann nur unter der Bedingung.

**2. Ein GLB aus Blender** in `model`. Namen im Modell steuern das Spiel:

| Objektname | Bedeutung |
|---|---|
| `col_*` | unsichtbarer Kollisionsquader (achsparallel, aus der Bounding Box) |
| `wand_*` / `wall_*` | Kamera weicht davor aus |
| `hot_<id>`, `npc_<id>`, `spawn_<name>` | Leerobjekte: setzen die Position des gleichnamigen Eintrags im JSON |

| `raum` | der feste Teil des Raums, bekommt die Lichtkarte |
| `teil_<name>` | schaltbares Ding ohne Lichtkarte; Bedingung unter `parts` im JSON |
| `col_teil_<name>__*` | Kollision, die mit dem Teil kommt und geht |
| `sicht_*` | unsichtbar, die Kamera weicht aus |
| `scheibe`, `glas`, `himmel` | werfen keinen Schatten |

Die Schauplätze baut `tools/blender/` (siehe `PRODUKTION.md`). Licht kommt nicht aus dem GLB, sondern aus `build`. +Y ist oben, 1 Einheit = 1 m.

### Was das JSON eines Blender-Raums zusätzlich kennt

```json
"lightmap": { "map": "assets/models/schauplaetze/empfang_licht.jpg", "scale": 6.3 },   // schreibt tools/lichtkarten.py
"parts": { "schirm": "kapitel == 1", "stuehle_hoch": "kapitel == 4", "alt": "" },       // leere Bedingung = immer
"material": { "bild_strasse_nacht_.5": { "image": "assets/img/kulisse/strasse_tag.jpg", "glow": 2.6 }, "pflaster": { "rough": 0.38 } },
"varianten": [ { "if": "kapitel == 4", "atmo": { "music": "praxis_nacht" }, "lightmap": { "staerke": 0.8 } } ],   // beim Betreten ausgewertet
"zones": [ { "rect": [-2, -2, 2, 0], "run": "knoten", "once": true, "if": "…" } ],       // läuft, wenn Klepi hineinfährt
"backen": { "lichter": [ … ], "welt": ["#ccd3dc", 0.6], "teile": ["stuehle"] }           // nur für die Lichtkarte, das Spiel liest es nicht
```

`atmo` kennt dazu `spiegel` (`material`-Liste, `staerke`, `weich`, `pfuetzen`, `welle`: spiegelnder Boden bei y = 0) und `staub` (`raum [x0,y0,z0,x1,y1,z1]`, `anzahl`, `dichte`).

Figuren: `look` wählt das Ganzkörperbild aus `assets/img/figuren/koerper/` (Standard: die id), `blick` die Höhe, auf die die Gesprächskamera schaut, `grenze` den Winkel, um den sich das Bild höchstens zur Kamera dreht (sitzende Figuren etwa 40 bis 60). Dieselbe id darf mehrfach vorkommen, wenn sich die Bedingungen ausschließen.

## Zwischensequenz (`cutscenes/<id>.json`)

```json
{
  "music": "thema", "narrator": "KLEPI",
  "shots": [
    { "note": "Regen auf einer Scheibe, dahinter Neon",      // Bildidee, steht als Tafel da, bis es ein Bild gibt
      "video": "assets/video/auftakt_1.mp4",                  // oder
      "image": "assets/img/cut/auftakt_1.jpg", "move": "in",  // in, out, left, right (langsame Fahrt)
      "dur": 6, "sfx": "donner",
      "lines": [ { "speaker": "KLEPI", "text": "Es gibt Nächte …" } ] },
    { "title": "Drei Tage vorher", "dur": 3 }
  ]
}
```

Eine Einstellung dauert so lange wie ihre Zeilen (Aufnahme oder Lesezeit), ohne Zeilen `dur` Sekunden. Clips laufen einmal und bleiben auf dem letzten Bild stehen (`"loop": true` wiederholt sie), `rate` ist das Tempo (schreibt `tools/clips.py`), `"sound": true` lässt ihren Ton an, `"telefon": true` schickt die Zeilen durch einen Telefonfilter. Fehlt das Bild, zeigt das Spiel die `note`; die Sequenz ist also ab dem ersten Textentwurf spielbar.

## `game.json`

`telefon` nennt je Drehbuch die Sprecher, die dort nur am Telefon zu hören sind (`{ "labor": ["ENGELHARDT"] }`); eine einzelne Zeile geht auch mit der Stimmung `[telefon]`.

```json
{ "title": "…", "subtitle": "…", "titleMusic": "titel",
  "player": { "height": 0.55, "speed": 2.4, "runSpeed": 4.2 },
  "start": { "cutscene": "auftakt", "chapter": "k1", "scene": "buero", "spawn": "default" },
  "chapters": { "k1": { "no": "Kapitel eins", "title": "…" } },
  "credits": "abspann" }
```

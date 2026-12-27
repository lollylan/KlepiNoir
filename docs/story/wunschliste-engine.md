# Wunschliste an die Engine

**Stand 27.12.2026 (Opus):** Erledigt sind Punkt 0 (Q und E drehen, Handeln liegt auf Leertaste, Eingabe und F), 1, 2 (`parts`, `if` an Bauteilen, `varianten`), 4 (Telefonfilter über `game.json` oder `[telefon]`), 5 (`zones`, am Friedhof noch nicht benutzt) und 6 (Selbstlauf als Einstellung; sitzende und liegende Figuren über `look`). Punkt 3 (feste Kamera unter dem Schreibtisch) ist nicht gebaut: Die Enthüllung ist eine Zwischensequenz mit Clips geworden.

Für Opus, Paket G. Nichts davon ist nötig, damit die Geschichte läuft; sie ist ohne jede Änderung an `src/` von Anfang bis Abspann durchgespielt. Reihenfolge nach Nutzen; Punkt 0 ist ein ausdrücklicher Wunsch von Florian.

## 0. Klepi mit Q und E drehen (Wunsch von Florian, 27.12.2026)

Florian will Klepi in der fertigen Fassung mit Q und E drehen können, zusätzlich zur Maus.

**Jetzt.** Die Blickrichtung dreht nur die gezogene Maus (`camera.js`: `yaw -= input.lookX`). Die Bewegung ist kamerabezogen, Klepi sieht also dorthin, wohin er fährt. `E` ist in `src/engine/input.js` mit „handeln“ belegt (`KeyE: 'use'`, daneben Eingabe und Leertaste), und die Anzeige am Hotspot zeigt ein `E`.

**Wunsch.** `Q` dreht nach links, `E` nach rechts, stufenlos, solange die Taste gehalten wird (Richtwert 120 Grad je Sekunde); Kamera und Klepi drehen gemeinsam. Bei fester Kamera (`mode: "fixed"`) dreht sich nur Klepi.

**Dafür muss „handeln“ von `E` weg.** Vorschlag: Leertaste und Eingabe bleiben, dazu `F`; die Anzeige am Hotspot und die Tastenzeile im Titelmenü zeigen dann die Leertaste. Das ist Florians Entscheidung, er hat nur die Drehung genannt. Am Gamepad passen die Schultertasten.

## 1. Alte Auswahl stehen lassen (Fehler, klein)

**Was geschieht.** Endet ein Gespräch mit einer Auswahl, deren Ziel keinen Text mehr spricht (zum Beispiel am Wagen: Ziel wählen, Szenenwechsel), bleiben die Knöpfe im Element `#dlg-choices` stehen. Beginnt gleich darauf ein neues Gespräch, sind sie einen Augenblick lang sichtbar und anklickbar, bis die erste Zeile sie ersetzt.

**Wunsch.** In `src/game/dialogue.js` die Liste beim Start und am Ende von `run()` leeren (`listEl.replaceChildren()`), ebenso Name und Text.

## 2. Zustände eines Schauplatzes

**Jetzt.** Tag und Nacht sind zwei Szenendateien (`empfang`, `empfang_nacht`). Alles andere, was sich über die Kapitel ändert, steht nur im Text: der nasse Schirm im Ständer, der leere Kühlschrank, die Stühle auf den Tischen, Brandis’ Kittel über der Lehne, die Umzugskisten, Rottmann tot im Stuhl, Dana am Boden.

**Wunsch.** `if` an Bauteilen in `build` und an Objekten im GLB (Namensregel, etwa `wenn_<merker>_*` und `ohne_<merker>_*`), ausgewertet wie bei Hotspots und bei `world.refresh()` neu. Dazu wahlweise `atmo` je Bedingung, damit ein Raum bei gleicher Geometrie dunkel werden kann:

```json
"variants": [ { "if": "kapitel == 4", "atmo": { "ambient": 0.4, "music": "aus" } } ]
```

Dann können `empfang_nacht` und `sprechzimmer_nacht` in ihre Tagszenen aufgehen. Die Listen, was sich wann ändert, stehen je Schauplatz in `schauplaetze.md`.

## 3. Feste Kamera für die Szene unter dem Schreibtisch

Die Enthüllung in Kapitel 4 ist jetzt eine Zwischensequenz (`schuhe`). Stärker wäre sie im Spiel selbst: Klepi fährt unter den Schreibtisch, die Kamera sitzt auf Bodenhöhe, der Spieler kann nichts tun außer zusehen, wie ein Paar Schuhe durchs Bild geht.

**Wunsch.** Ein Befehl `@camera <einstellung>` für eine benannte feste Einstellung aus dem Szenen-JSON, die bis `@camera aus` gilt, und eine bewegte Figur ohne Oberkörper oder ein `prop` mit Bewegungspfad. Die Zwischensequenz bleibt als Rückfall.

## 4. Telefonstimme

Engelhardt (Kapitel 2, 4), Brandis (Kapitel 4) und der Anrufbeantworter sprechen durch ein Telefon. Jetzt klingen sie wie im Raum.

**Wunsch.** Stimmung `telefon` an einer Sprechzeile, die beim Abspielen einen Bandpass und leichtes Rauschen zuschaltet. Am Dateinamen der Aufnahme ändert das nichts.

## 5. Automatischer Hinweis beim Betreten einer Zone

Für die Schuhe am Grab (`friedhof`) wäre es schön, wenn der Hinweis nicht schon bei der Ankunft käme, sondern wenn Klepi zwischen die Trauernden fährt.

**Wunsch.** Im Szenen-JSON `zones: [{ "rect": [x0, z0, x1, z1], "run": "knoten", "once": true, "if": "…" }]`.

## 6. Kleinigkeiten

- **Mehrere Zeilen Gedanke hintereinander** könnten ohne Tastendruck ineinander übergehen (Einstellung).
- **Platzhalterfiguren** haben Mantel und Hut. Für Mila, Dana, Frau Henneberger und Helga ist `"hat": false` gesetzt; liegende und sitzende Figuren (Dana am Boden, Helga im Sessel, Rottmann im Stuhl) gibt es nicht.

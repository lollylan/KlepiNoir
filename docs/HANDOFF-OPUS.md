# Handoff 2: Welt, Bilder, Ton, Ausbau (für Opus)

Voraussetzung: Die Geschichte liegt in `docs/story/` und spielbar im Graukasten in `content/` (siehe `docs/HANDOFF-STORY.md`). Du machst daraus ein fertiges Spiel. Texte und Logik in `content/scripts/` änderst du nicht ohne Rücksprache mit Florian; jede geänderte Sprechzeile kostet eine neue Aufnahme.

Lies zuerst: `CLAUDE.md`, `docs/INHALT-FORMAT.md`, `docs/PRODUKTION.md`, `docs/story/bibel.md`, `docs/story/schauplaetze.md`, `docs/story/figuren.md`, `docs/story/stand.md`.

## Reihenfolge

Erst ein senkrechter Schnitt, dann die Breite: Prolog und Kapitel 1 komplett in Endqualität (ein bis zwei Schauplätze, zwei Figuren mit Stimme, eine Zwischensequenz, Musik). Den zeigt Florian sich an und entscheidet über Look und Klang. Danach erst die übrigen Kapitel. Sonst wird alles zweimal gemacht.

Jedes Paket unten ist als eigene Sitzung gedacht. Am Ende jeder Sitzung: `node tools/pruefe.mjs`, im Browser anspielen (Screenshots ansehen, nicht nur den Code), Stand in `docs/story/stand.md` nachtragen.

## Paket A: Stilblatt

Vor allem anderen den Look festlegen und in `docs/story/stil.md` festhalten: Farbidee (Schwarzweiß mit einer Akzentfarbe ist der Ausgangspunkt, im Spiel schon so eingestellt), Lichtregeln, Prompt-Bausteine für Qwen-Image, drei Probebilder, ein Probeclip. Florian nimmt das ab.

## Paket B: Schauplätze

Je Schauplatz aus `schauplaetze.md` ein GLB aus Blender (Blender-MCP ist da), eingehängt über `model` im Schauplatz-JSON; die Graukasten-Bauteile fliegen raus, ids, Hotspots, Figuren und Startpunkte bleiben. Namensregeln und Richtwerte stehen in `INHALT-FORMAT.md` und `PRODUKTION.md`.

- Maßstab: Klepi ist 55 cm groß. Die Welt wird von unten gesehen. Tischplatten, Türklinken und Gesichter sind über ihm; wichtige Hotspots liegen auf Klepis Höhe oder die Geschichte erklärt, wie er hinkommt.
- Licht ist die halbe Grafik. Je Schauplatz eine Lichtidee aus der Story, wenige harte Quellen, viel Schwarz. `blinds`, `neon` und `flicker` kommen aus dem JSON, nicht aus Blender.
- Je Schauplatz Farbkorrektur (`atmo.grade`) und Kamera (`follow` oder feste Einstellungen) einstellen und per Screenshot prüfen.
- Schatten kosten: höchstens zwei bis drei schattenwerfende Lichter je Schauplatz.

## Paket C: Figuren

- Porträts je Figur und Stimmung mit Qwen-Image 2.1 und Referenzbild (gleiches Gesicht über alle Stimmungen), nach `assets/img/figuren/`, eintragen in `characters.json`.
- Körper im Raum: mit Florian am senkrechten Schnitt entscheiden, welche Stufe reicht (Silhouette, freigestelltes Bild, GLB). Prüfen, ob in ComfyUI ein lokales Bild-zu-3D-Modell installiert ist, bevor du Menschen von Hand modellierst.
- Hinweisbilder nach `assets/img/hinweise/`.

## Paket D: Stimmen

Ablauf in `PRODUKTION.md`. Offen ist die Herkunft der Stimmvorlagen für alle Figuren außer Klepi. Je Figur drei Probezeilen, Florian hört und gibt frei, dann der Massenlauf. Du kannst nicht hören: Länge und Rücktranskription messen, auffällige Zeilen (zu kurz, zu lang, falscher Text) neu rechnen mit anderem `--seed`.

## Paket E: Musik, Kulisse, Geräusche

Hauptthema zuerst, drei bis vier Varianten zur Auswahl. Dann je Schauplatz oder Stimmung eine Schleife. Regen, Raumton, Schritte, Tür, Papier als Geräusche; Klepis Bewegung braucht einen leisen eigenen Ton.

## Paket F: Zwischensequenzen

Je Einstellung aus `content/cutscenes/*.json` die `note` in ein Standbild und, wo Bewegung lohnt, in einen Clip umsetzen; Pfad eintragen. Klepi-Regel beachten (Platzhalter und Einsetzen aus Blender, oder ohne ihn). Jede Sequenz im Spiel ansehen: Passt die Länge der Einstellung zur Sprechzeile?

## Paket G: Ausbau der Engine

Offen, in dieser Reihenfolge sinnvoll:

1. Alles aus `docs/story/wunschliste-engine.md`.
2. Ladeanzeige und Vorladen je Schauplatz (jetzt nur Schwarzblende).
3. Gesprächsverlauf zum Zurückblättern; Einstellung „Zeilen laufen von selbst weiter“.
4. Bewegte Figuren: Leerlauf-Animation aus dem GLB läuft schon bei `prop`, bei Figuren noch nicht; Kopf zum Spieler drehen.
5. Touch-Steuerung (Vorlage: `src/touch.js` im Repo „Klepi Spiel“).
6. Mehrere Spielstände, Kapitelwahl nach dem Durchspielen.
7. Titelbild und Feinschliff der Oberfläche mit dem Skill `impeccable` (`/impeccable polish`). Schriften: Merriweather und Rubik liegen bei; eine Schrift mit mehr Charakter für Titel wäre ein Gewinn.
8. Automatische Grafikstufe, wenn die Bildrate einbricht; Test auf einem schwachen Rechner.
9. Größere Effekte nur bei Bedarf: Für echten Bloom und Tiefenunschärfe müsste der EffectComposer aus Three.js r188 nach `vendor/three/addons/postprocessing` (derzeit eigener kleiner Filter in `src/engine/renderer.js`).

## Paket H: Veröffentlichen

`LICENSE` (die anderen Programme auf asklaion.de stehen unter MIT), `CREDITS.md` (Three.js, Schriften, genutzte Modelle), Prototyp-Inhalte `demo_*` löschen, auf https://github.com/lollylan/ReachyNoir hochladen, Pages einschalten, auf einem zweiten Gerät laden. Hochladen und Pages nur nach Florians ausdrücklichem Ja.

## Bekannte Grenzen des Gerüsts

- Kollision ist flach (Kreis gegen Rechtecke in der Bodenebene). Keine Treppen, keine Höhenstufen; Stockwerke sind eigene Schauplätze.
- `col_*` aus Blender wird achsparallel gelesen. Schräge Hindernisse aus mehreren Quadern bauen oder als `wall` ins JSON.
- Gesprächskamera rechnet sich aus den Positionen; in engen Räumen gegenprüfen.
- Blenden und Zwischensequenzen wurden nur mit Platzhaltern geprüft, noch nie mit echtem Clip.
- Gespielt wurde bisher nur automatisiert im eingebauten Browser, nicht von einem Menschen und nicht auf dem Handy.

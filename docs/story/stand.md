# Stand

## Ausbau fertig (27.12.2026, Nacht)

Florian hat in der Nacht zum 27.12.2026 entschieden: gleich alle Kapitel in Endqualität, nicht erst den senkrechten Schnitt. Damit hat Claude Look, Stimmen und Musik selbst ausgewählt. **Florians Abnahme steht aus.**

| Paket | Stand |
|---|---|
| A Stil | `docs/story/stil.md`: fotorealistischer Film noir, nur Rot und Bernstein farbig |
| B Schauplätze | alle 11 Orte in Blender gebaut, 13 Lichtkarten (Tag und Nacht), spiegelnde Böden, echte Jalousieschatten |
| C Figuren | 11 Porträts, 22 Stimmungen, 28 Ganzkörperbilder; 76 Hinweise haben ein Bild |
| D Stimmen | alle 1041 Zeilen vertont, mit Whisper gegengehört, keine auffällige übrig |
| E Musik, Ton | 16 Musikschleifen, 8 Kulissen, 14 Geräusche |
| F Zwischensequenzen | 48 Standbilder und dazu 48 Clips, im Spiel nachgesehen |
| G Engine | siehe `wunschliste-engine.md`; dazu Ladeanzeige, Vorladen, Verlauf, drei Spielstände, Kapitelwahl nach dem Lösen, Touch, automatische Grafikstufe |
| H Veröffentlichen | Seit 27.12.2026 auf https://lollylan.github.io/ReachyNoir/ (Pages, Zweig `main`). Jeder Push auf `main` aktualisiert das Spiel |

**Durchgespielt** mit `node tools/durchspielen.cjs` vom Titel bis zum Abspann: 57 der 76 Notizbucheinträge (Lösungsweg plus etwas Kür), jedes Ziel erreichbar, keine Konsolenfehler. Von Hand hat die neue Fassung noch niemand gespielt.

## Was Florian prüfen sollte

1. **Hören.** Claude kann nicht hören. Gemessen sind Text, Länge, Stimmlage und Pegel, nicht der Klang. Zuerst je Figur ein Gespräch, dann Titel, Praxis bei Nacht, Mainkai. Je Figur gibt es acht Stimmproben (`produktion/stimmen/proben`), je Musikstück zwei Fassungen (`produktion/musik`); wechseln: `docs/PRODUKTION.md`.
2. **Q und E** drehen jetzt. „Handeln“ liegt auf Leertaste, Eingabe und F.
3. **Namen und Adresse** sind weiter nicht gegen echte Würzburger geprüft. Nach der Vertonung kostet ein Wechsel alle Zeilen mit dem Namen.
4. **Modelllizenzen** vor dem Hochladen ansehen (`CREDITS.md`).

## Eingriffe in Drehbuch und Inhalte

Kein Wort Text geändert. In `sprechzimmer_nacht.noir` kamen drei Bühnenanweisungen dazu: `@set wenning_da`, `@set wenning_sitzt` (Wenning erscheint und setzt sich) und `@sfx schritt_wenning`. In `schuhe.json` hört man seinen Schritt. Im Sprechzimmer bei Nacht stehen jetzt Mila, Brandis, Engelhardt und Wenning wirklich im Raum.

## Offene Entscheidungen von Florian

1. Die Spritze für sich selbst im Finale bleibt drin (Florian, 27.12.2026).
2. Titel: „Klepi Noir“, Untertitel „Natürlicher Tod“.
3. 3D-Personen: Alle 27 benutzten Figuren kommen als Modelle aus Meshy (Florian, 27.12.2026). `brandis` stehend im Kittel braucht keine Szene und blieb Bild. Alles andere ist lokal entstanden.

## Unterlagen

`bibel.md`, `wahrheit.md` (nur für Macher), `figuren.md`, `schauplaetze.md`, `zwischensequenzen.md`, `loesung.md`, `stil.md`, `wunschliste-engine.md`, `kapitel.md` (Plan aus Sitzung 1 mit Abweichungen).

## So ist es gebaut

- **Ein Drehbuch je Szene.** Der Zähler `kapitel` (0 = Prolog, 1 bis 5, 6 = Epilog) steuert, was gilt: Figuren und Hotspots über `if` im Szenen-JSON, Knoten über `@if kapitel == 4 -> …`.
- **Betreten einer Szene.** Szenen, die mehrfach vorkommen, haben `onEnter: { run: "betreten", if: "!war_<x> | neu_<x>" }`. Beim ersten Mal läuft der Ankunftstext; später setzt das Drehbuch vor dem Szenenwechsel `neu_<x>`, und `betreten` springt in den Knoten des Kapitels.
- **`fahrt.noir`** enthält die Zielwahl am Wagen (`ziele`) und Milas Tipp (`mila_tipp`): Sie sagt je nach Stand, was fehlt.
- **`schluesse.noir`** hat je Schluss einen Knoten mit derselben id wie in `deductions.json`. Der Schluss `der_alte_doktor` löst dort den Wechsel in Kapitel 5 aus.
- **Kapitelwechsel** stehen in: `sprechzimmer_nacht#schlafen` (zu 1), `sprechzimmer#k1_ende` (zu 2), `labor#k2_ende` (zu 3), `sprechzimmer_nacht#k3_festnahme` (zu 4), `schluesse#der_alte_doktor` (zu 5), `sprechzimmer_nacht#f_schluss` (Epilog), `sprechzimmer#epilog_ende` (Abspann).
- **Merker für das Ende:** `vertrauen`, `schweigepflicht`, `fehler_gemeldet`, `gnade`, dazu `k2_gewarnt`, `verschwiegen`, `weiss_herr_doktor`. Wirkung in `loesung.md`.
- **Räume** kommen aus `tools/blender/`, Hotspots, Figuren und Licht stehen in `content/scenes/*.json` und werden dort von Hand gepflegt. `tools/graukasten.mjs` ist damit überholt und schreibt nichts mehr.
- **`.claude/launch.json`** hängt die Vorschau an einen laufenden Server auf Port 8431 (`start.bat`).
- **Testen im Browser:** `game.world.target(id)` liefert Hotspot oder Figur samt `active`. Zum Springen: `game.state.get().flags.kapitel = 4`, dann `game.gotoScene('empfang')`. Ein verdeckter eingebauter Browser zeichnet keine Blenden; dann hängen `@fade` und Szenenwechsel, ohne dass etwas kaputt ist.

## Für die Texte

- Das Spiel sagt bis Kapitel 4 nie, welcher „Doktor“ am Dienstagabend bei Frau Sommer war.
- Schuhe gehören in jede erste Begegnung.
- Medizinische Einzelheiten der Tat bleiben ungenau (keine Dosis, kein Präparat, kein Ablauf).
- Klepi siezt alle außer Mila. Mila duzt ihn. Frau Henneberger sagt „du“ und „das Gerät“, im Epilog zum ersten Mal „Klepi“.

# Zwischensequenzen und Medienliste

Für Opus, Paket E und F. Die Einstellungen selbst stehen in `content/cutscenes/<id>.json`: jede mit `note` (Bildidee, Licht, Bewegung), vorgesehenem Bildpfad und Sprechzeilen. Solange das Bild fehlt, zeigt das Spiel die `note` als Tafel.

## Regeln für alle Bilder

- **Klepis Höhe.** Fast jede Einstellung ist aus 55 cm gesehen: Schuhe, Hände, Tischkanten von unten, Gesichter von schräg unten. Das ist der Blick des Spiels und spart zugleich das Problem, dass Bildmodelle Klepi nicht treffen.
- **Klepi selbst** erscheint nur als Schatten (`auftakt` 5), Spiegelung (`anamnese_sommer` 5, `fahrt` 3) oder kleiner Umriss (`fahrt` 1). Wo er scharf im Bild sein müsste, aus Blender rendern und einsetzen.
- **Keine Gesichter der Opfer und des Täters bei der Tat.** `kilian` und `schuhe` zeigen Hände, Taschen, Schuhe. Wennings Gesicht kommt in keiner Zwischensequenz vor.
- **Die Schuhe müssen stimmen.** Sie sind Beweismittel. Vorlage: `figuren.md`. Wennings braune Budapester mit rechts schief abgelaufenem Absatz müssen in `trauerfeier` 4 und `schuhe` 2, 3 und 5 als dasselbe Paar erkennbar sein. Am besten ein Referenzbild erzeugen und für alle vier Einstellungen verwenden.
- **Schwarzweiß mit Akzent.** Rot (Apothekenzeichen, Blaulicht bleibt blau-kalt) und Bernstein (Laternen, Festung, Schreibtischlampen) dürfen Farbe behalten.
- **Regen** in jeder Außeneinstellung bis auf `abspann`. Dort ist es zum ersten Mal trocken.

## Übersicht

| id | Kapitel | Einstellungen | Ausgelöst durch | Inhalt | Erzähler |
|---|---|---|---|---|---|
| `auftakt` | Prolog | 6 | Spielstart | Würzburg im Regen, das Karree, das Praxisschild, Klepi stellt sich vor | Klepi |
| `anruf` | Prolog | 6 | `empfang_nacht#klingeln` | Der Anruf von Frau Sommer auf dem Anrufbeantworter | keiner (Ansage: Henneberger; Sommer) |
| `anamnese_sommer` | 1 | 6 und Titel | `sprechzimmer#akte` | Rückblende: die Anamnese vom 10. November, „Ich habe Angst“ | Klepi, Sommer |
| `fahrt` | 2 | 4 | `sprechzimmer_nacht#k2_abend` | Klepi zum ersten Mal draußen, im Wagen, im Treppenhaus | Klepi |
| `mainkai` | 2 | 3 | Ankunft am Mainkai | Alter Kranen bei Nacht, Dana unter der Laterne | Klepi |
| `trauerfeier` | 3 | 5 | `labor#k2_ende` | Schirme von oben, dann fünf Paar Schuhe im Kies | Klepi |
| `festnahme` | 3 | 4 | `sprechzimmer_nacht#k3_festnahme` | Hand auf der Schulter, Blaulicht an der Decke, der leere Stuhl | Klepi |
| `rettung` | 4 | 3 | `pflegedienst#k4_richtig` | Mila und Dana am Boden, die Zahl 32, der Notarzt | Klepi |
| `schuhe` | 4 | 5 | `rottmann#k4_aufzug` | Unter Rottmanns Schreibtisch: die Schuhe des Täters | Klepi |
| `kilian` | 5 | 3 und Titel | `sprechzimmer_nacht#f_gestaendnis` | Rückblende: Wenning liest Kilians Brief | Wenning |
| `abspann` | Epilog | 3 und 3 Titel | `@credits` | Das Karree ohne Regen, der Kartentisch, das Praxisschild | Klepi |

Zusammen 48 Bildeinstellungen. Bildpfade: `assets/img/cut/<name>_<n>.jpg`, in den JSON-Dateien schon eingetragen. Wird aus einem Bild ein Clip, `"video"` ergänzen; `"image"` darf als Rückfall stehen bleiben.

## Wo ein Clip lohnt

Wenn nicht alles bewegt werden soll, dann diese zuerst:

1. `schuhe` 2, 3 und 5: Die Schuhe kommen, bleiben stehen, gehen. Das ist die Enthüllung des Spiels.
2. `anruf` 4: der Schatten im Lichtspalt, der stehen bleibt.
3. `trauerfeier` 1 und 4: Regen auf Schirmen; der Tropfen von der Schirmspitze.
4. `festnahme` 2: Blaulicht wandert über die Stuckdecke.
5. `auftakt` 1: Regen über dem Main.

## Länge

Eine Einstellung dauert so lange wie ihre Zeilen. Einstellungen ohne Zeilen haben `dur`. Nach der Vertonung jede Sequenz einmal ansehen: Lange Zeilen (`anamnese_sommer` 2, `auftakt` 2) brauchen ein Bild, das acht bis zehn Sekunden trägt.

## Musik

| id | Wo | Stimmung |
|---|---|---|
| `titel` | Titelbild | Hauptthema, voll |
| `thema` | `auftakt`, `abspann` | Hauptthema, erzählend; im Abspann heller |
| `praxis_tag` | Praxis bei Tag | sparsam, Uhrwerk, etwas Wärme |
| `praxis_nacht` | Praxis bei Nacht | dasselbe Motiv, tiefer, viel Stille |
| `altes_zimmer` | altes Sprechzimmer; Wennings Auftritt im Finale | das Thema warm und langsam; im Finale dasselbe Stück, es klingt dann anders |
| `erinnerung` | `anamnese_sommer`, `kilian` | ein Instrument, sehr leise |
| `fahrt` | `fahrt` | Bewegung, Scheibenwischer als Takt |
| `wohnung` | Wohnung Sommer | still, eine Uhr tickt |
| `pflegedienst` | Pflegedienst | nervös, dünn |
| `mainkai` | Mainkai, `mainkai` | Noir, Saxofon oder gestopfte Trompete erlaubt, einmal im Spiel |
| `friedhof` | Friedhof, `trauerfeier` | getragen |
| `rottmann` | Rottmanns Büro | glatt, kühl, zu angenehm |
| `festnahme` | `festnahme` | das Thema, zerbrochen |
| `rettung` | `rettung` | Puls, kurz |
| `keller` | Keller | fast nichts |
| `residenz` | Residenz | eine Spieluhr, weit weg |

Stille ist gesetzt bei: `anruf`, `schuhe`, Danas Auffinden (`pflegedienst#k4_dana`), Rottmanns Büro bei Nacht, Finale bis zu Wennings erstem Satz.

## Kulisse

`regen_innen`, `regen_aussen`, `regen_auto`, `praxis_betrieb`, `strasse_innen`, `buero_hoch` (Lüftung, fern die Stadt), `heim_flur`, `keller_tropfen`.

## Geräusche

Aus Drehbüchern: `telefon`, `schritte`, `tuer`, `aufzug`, `waehlen`. Aus Zwischensequenzen: `ab_ansage` (Knacken vor der Ansage), `piep`, `aufgelegt`, `lichtschalter`, `martinshorn`, `aufzug_tuer`. Dazu die der Engine: `click`, `clue`, `deny`, `tick`.

Eigens wichtig: **der schleifende Schritt.** Herr Brückner beschreibt ihn als „Tapp, schsch. Tapp, schsch.“ Er ist in `schuhe` 1 und im Finale zu hören (dort bisher nur als Text). Ein eigenes Geräusch `schritt_wenning` für beide Stellen wäre ein Gewinn; dann in `schuhe.json` Einstellung 1 und in `sprechzimmer_nacht#k5_finale` nachtragen.

## Stimmen

Zeilen je Figur (Stand Sitzung 3): Klepi 549, Mila 110, Engelhardt 88, Wenning 85, Brandis 65, Dana 56, Henneberger 32, Rottmann 26, Brückner 14, Sommer 10, Helga 6. Zusammen 1041, gesprochen etwa 86 Minuten. Stimmbeschreibungen in `figuren.md`.

Die Ansage auf dem Anrufbeantworter (`anruf` 1) spricht Frau Henneberger. Die Mailbox-Ansage der Kommissarin (`empfang_nacht#anlage_k5`) spricht Engelhardt. Telefonstimmen (Engelhardt in Kapitel 2 und 4, Brandis in Kapitel 4) sind gewöhnliche Sprechzeilen; ein Telefonfilter wäre ein Wunsch an die Engine.

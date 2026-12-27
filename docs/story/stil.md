# Stilblatt

Festgelegt am 27.12.2026 von Claude, weil Florian schlief („will morgen zu einem fertigen Spiel aufwachen“). Seine Abnahme steht aus. Wer den Look ändern will, ändert ihn hier und in `tools/bilder_liste.py` (`NOIR`), dann laufen alle Bilder mit einem Befehl neu.

## Der Look in einem Satz

Fotorealistischer Film noir aus 55 Zentimetern Höhe: tiefes Schwarz, lesbare Mitteltöne, ein hartes Seitenlicht, und nur Rot und Bernstein dürfen Farbe haben.

Drei Fassungen lagen nebeneinander (Animationsfilm, Fotorealismus, gemalte Graphic Novel). Der Fotorealismus trägt den Ernst der Geschichte am besten, und Klepi wirkt darin wie das einzige Ding, das nicht dazugehört. Genau das ist er.

## Farbe

| Farbe | Wofür | Nie für |
|---|---|---|
| Schwarz bis Grau | alles | |
| Rot | Apothekenzeichen, Aufnahmelämpchen, die blinkende Eins | Blut, Kleidung |
| Bernstein | Laternen, Schreibtischlampen, Festung, Fühlerspitzen von Klepi | Tageslicht |
| Blaues Weiß | Mondlicht, Ladestation, Kühlschrank; Blaulicht bleibt kalt | |

Im Spiel stellt das die Farbkorrektur je Schauplatz her (`atmo.grade`: `saturation` 0,1 bis 0,4, `accent` nahe 1). Das alte Sprechzimmer ist mit 0,42 absichtlich der farbigste Raum der Praxis.

## Licht

- Eine Lichtidee je Raum, sie steht in `schauplaetze.md`. Höchstens zwei bis drei Lampen werfen Schatten.
- Jalousiestreifen entstehen aus echten Lamellen vor einer Lampe draußen, nicht aus einer Schablone.
- Streulicht ist gebacken (Lichtkarte je Tageszeit), Schlaglicht rechnet das Spiel. So fallen Schatten von Klepi und den Figuren richtig.
- Glänzende Böden spiegeln. Am Mainkai ist die Spiegelung der Laternen heller als die Laternen selbst.

## Kamera

Tief, fast auf Klepis Augenhöhe, Blick leicht nach oben. Tischkanten sind Horizonte. Gesichter sieht man von unten, Schuhe zuerst.

## Figuren

- Im Raum stehen freigestellte Ganzkörperbilder, keine 3D-Menschen. Gebogene Normalen geben ihnen Körper im Seitenlicht, sie werfen Schatten und spiegeln sich.
- Ausdruck tragen die Porträts im Gespräch: gleiches Gesicht je Stimmung über Referenzbild.
- Die Schuhe stimmen immer mit `figuren.md` überein. Für Wennings Budapester gibt es ein eigenes Referenzbild.

## Prompt-Bausteine

Stil (`NOIR`), jedem Bild vorangestellt:

> Cinematic photorealistic film noir still, 35mm film, near-monochrome black and white with deep blacks but clearly readable midtones, hard low-key side light, fine film grain; only deep red and warm amber light keep their color.

Klepis Höhe (`LOW`):

> Seen from a very low camera only 55 cm above the floor, looking slightly up.

Klepi selbst kommt über zwei Referenzbilder (`klepi_vorn.png`, `klepi_blatt.png` aus dem Film „Klepi Spiel“) und die feste Beschreibung `KLEPI`. Das trifft ihn fast genau; „exactly one robot“ und „no arms, no legs, no mouth“ müssen dabeistehen.

Clips: Nur die Bewegung beschreiben, die Kamera benennen („locked off“ oder eine einzige langsame Fahrt) und mit `ENDE` aus `tools/clips.py` schließen.

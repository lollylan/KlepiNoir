# Handoff 1: Geschichte, Figuren, Fall (für Fable)

Du schreibst die Geschichte für „Klepi Noir“ (Arbeitstitel), ein 3D-Detektivspiel im Browser. Das Spielgerüst steht und läuft. Deine Arbeit landet als Text in `docs/story/` und als spielbare Inhalte in `content/`. Welt bauen, Bilder, Clips, Stimmen und Musik übernimmt danach Opus nach `docs/HANDOFF-OPUS.md`.

Lies zuerst `docs/INHALT-FORMAT.md` und spiel den Prototyp einmal an (`start.bat`, dann „Neuer Fall“; Inhalte: `content/scripts/demo_buero.noir`). Er zeigt jeden Baustein, gehört aber nicht zur Geschichte und wird am Ende gelöscht.

## Was Florian will (seine Worte, sinngemäß)

- Klepi ist der Protagonist, genauer: der Detektiv. In echt ist er ein kleiner Roboter auf Florians Schreibtisch in der Hausarztpraxis (Würzburg), gebaut auf Basis des Reachy Mini. Er macht Anamnese und Aufklärung.
- Film noir, ein Thriller. Thematisch passend zur Hausarztpraxis und dem, was dort passiert, aber nicht ins Lächerliche gezogen und nicht nur Medizin. Es soll richtig spannend sein, mit Wendungen und interessanten Figuren.
- Figuren mit eigener Stimme, Zwischensequenzen, Musik: alles lokal erzeugt.
- Kein Spiel, das nach drei Minuten vorbei ist. „Es darf ruhig was Vernünftiges sein.“
- Gute Grafik ist ihm wichtig, Spannung aber genauso.

## Zuerst klären (gebündelt fragen, dann nicht mehr)

1. Ort und Zeit: echtes Würzburg von heute im Noir-Licht, eine erfundene Stadt, oder Vierzigerjahre-Pastiche?
2. Darf Florian selbst als Figur vorkommen (der Arzt, dem Klepi gehört), und unter welchem Namen? Echte Mitarbeiterinnen und Patienten kommen nicht vor.
3. Wie hart darf es werden (Tote, Gewalt im Bild oder nur im Off)? Wer spielt das: Kollegen, Patienten, Familie?
4. Ein Ende oder mehrere?
5. Wie bewegt sich Klepi durch die Welt? Der echte hat keine Beine. Im Prototyp gleitet er knapp über dem Boden, 55 cm groß, und sieht zu allen auf.
6. Umfang: Vorschlag unten. Passt das?

## Was das Spiel kann (darauf schreibst du)

- Schauplätze frei begehen, Dinge untersuchen (Hotspots), Türen und Übergänge.
- Gespräche mit Auswahl, einmaligen Fragen und Bedingungen.
- **Hinweis vorlegen:** Der Spieler konfrontiert eine Figur mit einem Hinweis aus dem Notizbuch. Das ist das Verhörwerkzeug.
- **Schlüsse ziehen:** zwei Hinweise verknüpfen ergibt einen neuen, der wieder vorgelegt werden kann. Hier sollen die Wendungen passieren: Der Spieler kommt selbst darauf.
- Merker und Zähler für alles, was sich die Welt merken soll (wer gelogen hat, wem Klepi vertraut, was er verschwiegen hat).
- Notizbuch mit Hinweisen, Personen (Einträge wachsen mit dem Wissen) und Schlüssen; Zielanzeige.
- Kapiteltafeln, Zwischensequenzen aus Einstellungen (Clip oder Standbild plus Sprechzeilen), innerer Monolog als eigene Textart.
- Speichern automatisch.

Was es nicht gibt: Kampf, Schleichen, Zeitdruck, Gegenstände benutzen, Minispiele. Wenn die Geschichte eine oder zwei besondere Mechaniken braucht, beschreib sie in `docs/story/wunschliste-engine.md` genau genug, dass Opus sie bauen kann, und schreib die Szene so, dass sie auch ohne funktioniert.

## Umfang (Vorschlag)

- Prolog und fünf Kapitel, zwei bis drei Stunden Spielzeit.
- 10 bis 14 Schauplätze, davon höchstens die Hälfte außerhalb der Praxis. Jeder Schauplatz muss in Blender gebaut werden: lieber wenige, die sich über die Kapitel verändern (Tag und Nacht, vor und nach dem Einbruch), als viele für einen Auftritt.
- 8 bis 12 sprechende Figuren, davon 5 bis 6 tragende. Jede braucht eine Stimme und Porträts.
- 1200 bis 1800 Sprechzeilen. Das ist für die lokale Vertonung kein Problem (etwa 3 s je Zeile).
- 8 bis 12 Zwischensequenzen mit je 4 bis 10 Einstellungen. Jede Einstellung ist ein Bild oder ein Clip von 3 bis 6 s.
- 40 bis 60 Hinweise, 15 bis 25 Schlüsse.

## Handwerk, auf das es ankommt

- **Erst die Wahrheit, dann das Spiel.** Schreib zuerst auf, was wirklich geschah (Zeitleiste, wer wann wo, wer was weiß und warum er lügt). Daraus Hinweise ableiten, dann falsche Fährten, dann die Reihenfolge, in der der Spieler es herausfindet.
- **Fair bleiben.** Jede Wendung muss sich im Rückblick aus Hinweisen ergeben, die der Spieler hatte. Jeder Kapitelschluss dreht die Lage oder stellt eine neue Frage.
- **Kein Sackgassen-Design.** Der Spieler kann nichts verpassen, was er später braucht. Pflichthinweise liegen auf dem Weg, Kür abseits. `node tools/pruefe.mjs` findet tote Verweise, aber keine Logiklöcher: Geh jeden Kapitelpfad einmal im Kopf durch und schreib die Lösung in `docs/story/loesung.md`.
- **Klepis Eigenart nutzen.** Er ist ein Anamnese-Roboter: Er kann zuhören, nachfragen, Widersprüche in dem bemerken, was Menschen über sich erzählen, und er klärt auf. Verhör als Anamnese, Auflösung als Aufklärungsgespräch liegt nahe. Er ist klein, wird übersehen, kann nicht zuschlagen und nicht weglaufen. Das ist seine Stärke und seine Gefahr. Menschen erzählen einem Roboter Dinge, die sie keinem Menschen sagen.
- **Die Praxis ernst nehmen.** Vertrauen, Schweigepflicht, Abhängigkeiten, Geld, Erschöpfung, Scham: Das trägt einen Krimi ohne Klamauk. Humor kommt aus Klepis trockenem Blick, nicht aus Slapstick. Keine echten Personen, keine erkennbaren Fälle.
- **Für die Stimme schreiben.** Kurze, gesprochene Sätze. Zahlen und Abkürzungen ausschreiben. Englische Wörter meiden oder deutsch einbetten. Der Wortlaut einer Zeile ist ihr Dateiname: Nach der Vertonung kostet jede Textänderung eine neue Aufnahme.
- **Für die Produktion schreiben.** Bildmodelle treffen Klepi nicht genau. In Zwischensequenzen deshalb bevorzugt: Orte, Hände, Gegenüber, Klepis Blickwinkel von unten, Schatten und Spiegelungen von ihm. Jede Einstellung bekommt eine `note` mit Bildidee, Licht und Bewegung in einem Satz.
- **Noir, kein Kostümfest.** Innerer Monolog sparsam und gut. Licht und Schatten als Erzählmittel mitdenken: Jeder Schauplatz bekommt eine Lichtidee (Jalousie, Neon, Röntgenbetrachter, Kühlschranklicht).

## Was du ablieferst

In `docs/story/` (Arbeitsgrundlage für Opus und für spätere Sitzungen):

1. `bibel.md`: Prämisse in drei Sätzen, Thema, Ton, Welt, Regeln (was Klepi kann und nicht kann).
2. `wahrheit.md`: was wirklich geschah, mit Zeitleiste. Nur für die Macher.
3. `figuren.md`: je Figur Rolle, Wunsch, Geheimnis, Verhältnis zu Klepi, Sprechweise mit drei Beispielsätzen, Aussehen (für Porträt und Modell), Stimme (Alter, Klang, Tempo; für die Stimmvorlage).
4. `kapitel.md`: je Kapitel Ausgangslage, Schauplätze, Pflichthinweise, Schlüsse, Wendung, Schlussbild.
5. `schauplaetze.md`: je Schauplatz Zweck, Grundriss in Worten mit Maßen, Lichtidee, Stimmung, Musik und Kulisse, Liste der Hotspots und Figuren, was sich über die Kapitel ändert.
6. `zwischensequenzen.md`: Überblick; die Einstellungen selbst stehen in `content/cutscenes/`.
7. `loesung.md`: Komplettlösung als Prüfliste.
8. `wunschliste-engine.md`: falls nötig.

In `content/` (spielbar, auch ohne jede Grafik):

- `game.json` (Titel, Kapitel, Start), `characters.json`, `clues.json`, `deductions.json`
- `scripts/*.noir`: alle Texte und die ganze Logik
- `cutscenes/*.json`: Einstellungen mit `note` und Sprechzeilen
- `scenes/*.json`: nur ein Grobgerüst je Schauplatz, damit es begehbar ist: Boden, vier Wände, ein paar Kisten als Möbel, ein Licht, dazu Startpunkte, Hotspots und Figuren an ungefähr richtigen Stellen. Opus ersetzt die Geometrie, die ids bleiben.

Fertig ist es, wenn `node tools/pruefe.mjs` ohne Fehler durchläuft und sich das Spiel im Graukasten-Zustand von Anfang bis Abspann durchspielen lässt.

## Arbeitsweise

- Nicht alles in einer Sitzung. Sitzung 1: Fragen klären, dann `bibel.md`, `wahrheit.md`, `figuren.md`, `kapitel.md` und Florian zur Abnahme vorlegen. Erst danach je Kapitel eine Sitzung für Drehbücher, Hinweise, Schlüsse und Zwischensequenzen. So bleibt der Kontext klein und Florian kann früh umlenken.
- Am Ende jeder Sitzung: prüfen, im Browser anspielen, Stand in `docs/story/stand.md` festhalten (was fertig ist, was als Nächstes kommt, offene Fragen).
- `src/` nicht ändern. Fehlt etwas, kommt es auf die Wunschliste.
- Florians Standardsprache ist Deutsch, Ton kollegial und direkt.

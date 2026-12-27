# Schauplätze

Arbeitsgrundlage für Opus. Die Graukasten-Fassungen in `content/scenes/` zeigen Lage und Größe; ids von Hotspots, Figuren und Startpunkten bleiben, die Geometrie wird ersetzt. Maße in Metern, x nach Osten, z nach Süden, Raummitte ist der Ursprung.

Elf Schauplätze: fünf im Haus (vier Praxisräume und der Keller), sechs außerhalb. Das Treppenhaus aus dem ersten Entwurf ist kein eigener Schauplatz geworden; es kommt in Zwischensequenzen und im Text vor.

Alle Graukästen erzeugt `node tools/graukasten.mjs`. Wer einen Schauplatz in Blender gebaut hat, nimmt ihn dort heraus.

Tag und Nacht eines Raums sind zwei Szenendateien mit derselben Geometrie (`empfang`, `empfang_nacht`). Für Blender heißt das: ein Modell, zwei Lichtstimmungen.

## Die Praxis im Ganzen

Erster Stock eines Gründerzeithauses Am Mainsteig. Hohe Decken (3,40 m), Stuck, darunter abgehängte Leuchten aus den Neunzigern. Linoleum, an den Laufwegen blank. Türen mit Messingklinken, die Klepi nicht erreicht; im Betrieb stehen sie offen oder angelehnt. Der Empfang ist die Mitte, alle anderen Räume gehen von ihm ab.

```
                 Nord
        +--------+--------------+
        | Dienst-   Tür altes   |
        | plan      Sprechz.    |
  Tür   |   [ Tresen ]          |  Tür Labor
  Sprech|                       |
  zimmer|            Tisch  Stühle  Fenster,
  eins  |                   Stühle  rotes A
        |    Schirmständer      |
        +--------Haustür--------+
                 Süd
```

Klepi sieht alles aus 55 cm Höhe. Was auf Tischen liegt, sieht er nicht. Was unter Tischen klebt, schon. Bei jedem Raum mitdenken: Was ist auf seiner Höhe?

---

## `empfang` / `empfang_nacht`: Empfang und Wartezimmer

- **Zweck.** Drehscheibe der Praxis. Hier hängt der Anrufbeantworter, um den sich der Fall dreht. Prolog (Nacht), Kapitel 1 (Tag), später Kapitel 2, 4, 5 und Epilog.
- **Grundriss.** 9 × 7 m. Tresen aus dunklem Holz in der Nordwesthälfte (2,8 m lang, 1,1 m hoch), dahinter der Platz von Frau Henneberger mit Rechner; die Telefonanlage steht am rechten Ende des Tresens, ihre Anzeige zeigt in den Raum. Wartebereich in der Südostecke: vierzehn Stühle an Süd- und Ostwand, ein niedriger Zeitschriftentisch. Großes Fenster in der Ostwand zur Straße. Haustür zum Treppenhaus in der Mitte der Südwand, daneben der Schirmständer. Dienstplan an der Nordwand links, auf Augenhöhe von Frau Henneberger, also tief.
- **Lichtidee.** Das rote Apothekenzeichen von gegenüber. Bei Tag kaum zu sehen, bei Nacht die einzige Farbe im Raum: Es liegt in Streifen auf den leeren Stühlen. Dazu nachts das kalte Lämpchen der Telefonanlage und im Prolog ein warmer Lichtspalt unter der Tür zum alten Sprechzimmer.
- **Stimmung.** Tag: Betrieb, Telefon, Drucker, Husten. Nacht: still bis auf den Regen; man hört jedes Rad von Klepis Sockel.
- **Musik und Kulisse.** `praxis_tag` und `praxis_betrieb`; `praxis_nacht` und `regen_innen`.
- **Hotspots.** `anlage`, `dienstplan`, `schirmstaender`, `stuehle`, `haustuer`, `fenster` (nur Nacht), Türen `tuer_sprechzimmer`, `tuer_labor`, `tuer_alt`.
- **Figuren.** `henneberger` hinter dem Tresen, `mila` links davor (Kapitel 1).
- **Geräusche.** `telefon`, `schritte`, `tuer` (Prolog).
- **Ändert sich.** Prolog: Schirmständer leer, Anzeige springt auf eins. Kapitel 1: nasser Stockschirm, Anzeige null. Kapitel 3 Ende: Praxisschild aus. Kapitel 4: geschlossen, Stühle hochgestellt. Kapitel 5: wie Prolog, aber die Tür zum alten Sprechzimmer steht offen.

## `sprechzimmer` / `sprechzimmer_nacht`: Sprechzimmer eins

- **Zweck.** Klepis Platz und der von Brandis. Anfang und Ende des Spiels, Verhör in Kapitel 3, Finale in Kapitel 5.
- **Grundriss.** 6 × 5 m. Schreibtisch quer vor der Nordwand, dahinter der Stuhl des Arztes, davor schräg der Patientenstuhl. Fenster mit Jalousie in der Nordwand. Untersuchungsliege an der Westwand. Klepis Ladestation in der Nordwestecke am Boden, daneben sein Aktenzugang (ein kleiner Bildschirm auf seiner Höhe). Schrank mit Glastür rechts neben dem Fenster. Tür zum Empfang in der Ostwand.
- **Lichtidee.** Jalousiestreifen. Bei Tag warm über Schreibtisch und Liege, bei Nacht kalt von der Laterne. Die Schreibtischlampe als zweite, kleine Lichtquelle.
- **Stimmung.** Ein Arbeitsraum, in dem jemand wohnt, der es nicht zugibt: Decke auf der Liege, Zahnbürste im Schrank.
- **Musik und Kulisse.** wie Empfang.
- **Hotspots.** Nacht: `ladestation`, `schreibtisch`, `liege`, `fenster`, `tuer`. Tag: `akte`, `schreibtisch`, `liege`, `tuer`.
- **Figuren.** `brandis` am Schreibtisch, `engelhardt` auf dem Patientenstuhl (Kapitel 1).
- **Auf Klepis Höhe.** Unterseite des Schreibtischs, Kabel, die Schuhe unter dem Patientenstuhl, die Spiegelung in der Schranktür.
- **Ändert sich.** Kapitel 1 Schluss: Brandis schläft auf der Liege. Kapitel 3: Brandis sitzt auf dem Patientenstuhl. Danach bleibt sein Kittel über der Lehne. Kapitel 5: Nacht, Wenning auf dem Patientenstuhl.

## `labor`: Labor

- **Zweck.** Hier stand die Tatwaffe. In Kapitel 1 nur Kür, in Kapitel 2 Schlussbild, in Kapitel 4 das Druckprotokoll.
- **Grundriss.** 4 × 4 m. Arbeitsplatte an der Nordwand, Medikamentenkühlschrank in der Nordostecke, Drucker und Kopierer an der Ostwand, Klemmbrett mit Frau Hennebergers Liste an der Südwand, tief gehängt. Tür zum Empfang in der Westwand.
- **Lichtidee.** Kühlschranklicht. Die Tür schließt nicht ganz, ein kalter Streifen fällt auf den Boden. Das unterste Fach liegt auf Klepis Augenhöhe.
- **Stimmung.** Eng, sachlich, der einzige Raum ohne Fenster.
- **Hotspots.** `kuehlschrank`, `liste`, `drucker`, `arbeitsplatte`, `tuer`.
- **Ändert sich.** Kapitel 1: Beutel mit zwei Pens im untersten Fach. Kapitel 2: Der Beutel ist weg.

## `wenning_zimmer`: Das alte Sprechzimmer

- **Zweck.** Wennings Raum und sein Selbstbild. Erste Begegnung in Kapitel 1, Vorbereitung des Finales in Kapitel 5.
- **Grundriss.** 5 × 5 m. Schwerer Schreibtisch vor der Nordwand, Röntgenbetrachter an der Westwand, raumhohes Regal an der Ostwand: Bücher oben, darunter vierzig Jahre Dankeskarten, die untersten auf Klepis Höhe. Holzvertäfelung bis unter die Decke, Perserteppich mit einer Schwelle an der Tür. Arzttasche am Boden neben dem Schreibtisch. Tür zum Empfang in der Südwand.
- **Lichtidee.** Der Röntgenbetrachter, eingeschaltet und leer: eine weiße Fläche, vor der Wenning als Umriss steht. Dazu die grüne Bankierslampe.
- **Stimmung.** 1986. Warm, gedämpft, man möchte bleiben. Der einzige Raum der Praxis mit Farbe im Bild.
- **Musik und Kulisse.** `altes_zimmer`: dasselbe Thema wie die Praxis, aber wärmer und langsamer. Es wird in Kapitel 5 wiederkommen und dann nicht mehr warm klingen.
- **Hotspots.** `roentgen`, `regal`, `tasche` (nur wenn Wenning da ist), `tuer`.
- **Figuren.** `wenning` (Kapitel 1, sobald Mila das Protokoll gezeigt hat).

## `keller`: Archiv

- **Zweck.** Der Beweis der Handschrift. Kapitel 4.
- **Grundriss.** 6 × 5 m, Gewölbe, Ziegel. Stahlregale an drei Wänden bis unter die Decke, darin Hängeregister und Karteikästen von 1986 bis zur Umstellung auf den Rechner. Ein Karteikasten „K bis S“ steht auf dem Boden, herausgezogen. Tür zum Aufzug in der Südwand.
- **Lichtidee.** Eine nackte Birne an einem Kabel, die leicht schaukelt. Staub im Lichtkegel. Alles außerhalb des Kegels ist schwarz.
- **Stimmung.** Der einzige Ort, an dem Klepi alles auf seiner Höhe findet.
- **Musik und Kulisse.** `keller`, `keller_tropfen`.
- **Hotspots.** `karteikarten`, `regal`, `birne`, `ausgang` (Aufzug).
- **Figuren.** `mila`.
- **Bild für den Hinweis.** Vier Karteikarten nebeneinander: steile Schrift in grüner Tinte, das kleine g wie eine Acht.

## `wohnung_sommer`: Wohnung von Frau Sommer

- **Zweck.** Tatort. Kapitel 2 (Mittwochabend), Kapitel 4 (wird geräumt, Kür).
- **Grundriss.** 8 × 6 m als ein Raum gebaut: Wohnküche links, Schlafnische rechts, Wohnungstür in der Südwand. Küchenzeile an der Nordwand links, davor der Küchentisch mit Wachstuch. Abreißkalender an der Westwand. Gerahmtes Foto der Kartenrunde an der Nordwand. Telefontischchen mit Tastentelefon und kariertem Heft. Bett rechts, davor karierte Filzpantoffeln. Stehlampe mit Fransenschirm zwischen Küche und Bett.
- **Lichtidee.** Die Stehlampe mit Fransenschirm: warmes Licht mit Fransenschatten an der Wand. Im Streiflicht dieser Lampe liest Klepi den Abdruck im Kalender.
- **Stimmung.** Ordentlich bis zur Rührung. Jedes Ding hat seinen Platz, und der Mensch dazu fehlt.
- **Musik und Kulisse.** `wohnung`, `regen_innen`.
- **Hotspots.** `kalender`, `kuechentisch`, `foto`, `telefon`, `bett`, `kisten` (Kapitel 4), `ausgang`.
- **Figuren.** `dana` am Bett, `brueckner` in der Wohnungstür, `mila`.
- **Ändert sich.** Kapitel 4: Teppich aufgerollt, Bett weg, Stehlampe ohne Schirm, Umzugskisten mit Aufkleber „Mainblick Wohnwert, Räumung“. Nur das Foto hängt noch.
- **Bilder für Hinweise.** Kalenderblatt im Streiflicht mit durchgedrückter Schrift; Foto der Kartenrunde (vier alte Leute, Karten in der Hand, Frau Sommer lacht); Telefonheft.

## `pflegedienst`: Büro des Pflegedienstes Sanderau

- **Zweck.** Danas Arbeitsplatz. Kapitel 2 (Donnerstag), Kapitel 4 (Sonntag: Dana am Boden).
- **Grundriss.** 6 × 5 m, ehemaliges Ladenlokal, Schaufenster zur Straße in der Südwand neben der Tür. Schreibtisch vor der Nordwand. Tourenplan als große Tafel an der Westwand. Schlüsselkasten an der Ostwand, dreißig Haken. Ordnerregal rechts, der Ordner „Abgänge“ im untersten Fach. Papierkorb neben dem Schreibtisch.
- **Lichtidee.** Eine Leuchtstoffröhre, die flackert. Kaltes, flaches Licht ohne Schatten; das Flackern ist das einzige, was sich bewegt.
- **Stimmung.** Zu wenig Leute, zu viele Namen.
- **Musik und Kulisse.** `pflegedienst`, `strasse_innen`.
- **Hotspots.** `tourenplan`, `schluesselkasten`, `ordner` und `papierkorb` (Kapitel 2), `tassen` und `telefon_dana` (Kapitel 4), `ausgang`.
- **Figuren.** `dana` am Schreibtisch (Kapitel 2), `mila`.
- **Ändert sich.** Kapitel 4: Dana liegt hinter dem Schreibtisch auf der Seite, zwei Teetassen auf dem Tisch, ihr Telefon am Boden. Draußen später Blaulicht.

## `mainkai`: Mainkai am Alten Kranen

- **Zweck.** Danas Geständnis. Der eine große Außenschauplatz bei Nacht. Kapitel 2.
- **Grundriss.** 16 × 8 m Uferpromenade. Kopfsteinpflaster, nass. Im Norden die niedrige Kaimauer und der Main. Der Alte Kranen rechts am Wasser (Rundbau mit zwei Auslegern). Zwei Laternen, eine Bank. Über dem Wasser, weit hinten, die angestrahlte Festung. Milas Wagen am rechten Rand.
- **Lichtidee.** Laternen im nassen Pflaster. Jede Lichtquelle gibt es zweimal, einmal oben und einmal gespiegelt am Boden; für Klepi ist die Spiegelung die größere.
- **Stimmung.** Das Noir-Bild des Spiels. Regen, Rauch, eine Frau unter einer Laterne.
- **Musik und Kulisse.** `mainkai`, `regen_aussen`. Regen an (`atmo.rain`).
- **Hotspots.** `kranen`, `wasser`, `bank`, `ausgang`.
- **Figuren.** `dana` unter der linken Laterne.

## `friedhof`: Hauptfriedhof

- **Zweck.** Alle Figuren an einem Ort. Die Schuhe. Kapitel 3.
- **Grundriss.** 14 × 10 m Ausschnitt: Kiesweg, in der Mitte der aufgebahrte Sarg aus heller Eiche mit weißen Chrysanthemen, zwei Kränze. Kahle Bäume, alte Grabsteine am Rand. Die Trauergäste stehen im Halbkreis, Engelhardt abseits unter einem Baum.
- **Lichtidee.** Graues Tageslicht ohne Schatten, schwarze Schirme. Der einzige Schauplatz ohne Lichtquelle; das Bild lebt von Schwarz auf Grau.
- **Stimmung.** Nass und still. Von Klepis Höhe aus ein Wald aus Beinen.
- **Musik und Kulisse.** `friedhof`, `regen_aussen`. Regen an.
- **Hotspots.** `sarg`, `kraenze`, `ausgang`.
- **Figuren.** `wenning` (unter dem Stockschirm, am nächsten am Sarg), `brandis`, `rottmann`, `engelhardt`, `dana`, `mila`.
- **Wichtig für die Modelle.** Die Schuhe: siehe `figuren.md`. Hier sieht der Spieler alle fünf Paare nebeneinander.

## `rottmann`: Büro Mainblick Wohnwert

- **Zweck.** Der Profiteur. Kapitel 3 (Freitagnachmittag), Kapitel 4 (Montagnacht: Rottmann tot, die Schuhe).
- **Grundriss.** 8 × 6 m, oberstes Stockwerk eines Neubaus. Nordwand ganz aus Glas, dahinter die Stadt und die Festung. Schreibtisch mit Glasplatte vor der Glasfront, Rottmanns Stuhl mit dem Rücken zum Raum drehbar. Beleuchtetes Architekturmodell des Karrees auf einem Sockel links. Tresor in der Ostwand, auffällig tief eingelassen (auf Klepis Höhe). Dicker Teppich. Aufzugtür in der Südwand.
- **Lichtidee.** Stadtlichter hinter Glas und das von innen leuchtende Modell. Bei Nacht spiegelt die Glasfront den Raum; die Festung steht in der Spiegelung.
- **Stimmung.** Teuer, leise, glatt. Bei Nacht dasselbe ohne Menschen.
- **Musik und Kulisse.** `rottmann`, `buero_hoch`. In Kapitel 4 keine Musik.
- **Hotspots.** `modell`, `pen` (Kapitel 3), `tresor`, `fenster`, `rottmann_tot`, `glaeser`, `papier` (alle Kapitel 4), `ausgang`.
- **Figuren.** `rottmann` am Schreibtisch (Kapitel 3), `mila`.
- **Die Glasplatte ist Absicht.** Klepi sieht von unten durch sie hindurch die zwei Gläser. Unter diesem Tisch liegt er in der Zwischensequenz `schuhe`.
- **Ändert sich.** Kapitel 4: Rottmann sitzt reglos im Stuhl, zum Fenster gedreht, eine Hand hängt herab. Flasche und zwei Gläser auf dem Tisch, eines voll. Tresor offen. Ein Blatt am Boden.
- **Bild für den Hinweis.** Das Modell: der Block mit weißen Würfeln und Dachgärten anstelle der vier Altbauten.

## `residenz`: Haus Marienhöhe, Zimmer vierzehn

- **Zweck.** Wennings Grund. Eine Szene in Kapitel 4.
- **Grundriss.** 5 × 4 m. Pflegebett rechts, Nachttisch mit Pralinenschale. Ohrensessel links am Fenster, darin Helga mit einer Decke über den Knien. Hochzeitsfoto an der Westwand. Tür zum Flur in der Südwand.
- **Lichtidee.** Ein Nachtlicht am Nachttisch und der Streifen Flurlicht unter der Tür.
- **Stimmung.** Gepflegt und teuer. Jemand hat hier alles richtig gemacht.
- **Musik und Kulisse.** `residenz`, `heim_flur`.
- **Hotspots.** `nachttisch`, `hochzeitsfoto`, `ausgang`.
- **Figuren.** `helga` im Sessel (sitzend, dreht sich nicht mit), `mila`.

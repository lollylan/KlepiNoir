# Kapitel

> **Stand 27.12.2026:** Dies ist der Plan aus Sitzung 1. Alle Kapitel sind inzwischen geschrieben; maßgeblich sind `content/` und `loesung.md`. Abweichungen vom Plan:
> - Das Treppenhaus ist kein eigener Schauplatz. Fahrten laufen über den Hotspot „Milas Wagen“ (`fahrt.noir`).
> - Der Leichenschmaus findet nicht statt; Wenning lehnt Rottmanns Einladung am Grab ab.
> - Dass Brandis am Dienstag nicht zu Hause war, belegt die Kommissarin über das Parkhaus (`brandis_luege`). Der Parkschein mit seiner Notiz ist Kür in Kapitel 4.
> - `helga_satz`, `zettel`, `leichenschau_zeit` und fast alle Schlüsse aus Kapitel 4 sind Kür geworden. Pflicht für das Kapitelende sind fünf Hinweise und der Schluss aus den Schuhen.
> - Schlüsse dazugekommen: `schluss_schirm`, `schluss_morgen`. Zahlen jetzt: 57 Hinweise, 24 Schlüsse (19 davon ergeben einen Folgehinweis, der sich wieder vorlegen lässt), 1041 Sprechzeilen, 11 Zwischensequenzen.

Prolog, fünf Kapitel, Epilog. Eine Woche, von Dienstag 19:10 bis Dienstag 19:10. Kapitel-ids für `game.json`: `prolog`, `k1` bis `k5`, `epilog`.

Die ids der Hinweise und Schlüsse sind Arbeitsstand und gelten ab der Abnahme. **P** heißt Pflicht: liegt auf dem Weg, kann nicht verpasst werden. Alles andere ist Kür und macht Gespräche reicher, wird aber für keinen Pflichtschluss gebraucht. Namen von Schlüssen mit „Verdacht“ sind Annahmen, die das Spiel als Annahme bestätigt, nicht als Wahrheit.

| Kapitel | Titel | Tag | Zeilen etwa | Dreht die Lage |
|---|---|---|---|---|
| Prolog | Dienstschluss | Di Abend | 60 | Eine Nachricht, die keiner hören sollte |
| 1 | Natürlicher Tod | Mi | 280 | Klepi hat nicht halluziniert. Gelöscht hat sein eigener Arzt |
| 2 | Hausbesuch | Mi Abend, Do | 300 | Es war Mord, und die Waffe kam aus dem eigenen Kühlschrank |
| 3 | Zweite Leichenschau | Fr, Sa | 280 | Klepis Beweise bringen Brandis in Haft |
| 4 | Sozialanamnese | So, Mo | 320 | Der Täter ist frei, benutzt Klepis Fragen und trägt braune Schuhe |
| 5 | Aufklärung | Mo Nacht | 220 | Allein mit ihm, und er hat eine Büroklammer |
| Epilog | Sprechstunde | Di, eine Woche später | 60 | Das Telefon klingelt um 19:10 |

Zusammen rund 1500 Zeilen, 46 Hinweise, 19 Schlüsse, 10 Zwischensequenzen.

---

## Prolog: Dienstschluss

**Ausgangslage.** Dienstag, kurz vor sieben, Regen. Die Praxis ist leer. Klepi macht seine Abendrunde, bevor er in den Ruhezustand geht. Das ist die Einführung: fahren, untersuchen, Notizbuch.

**Schauplätze.** `sprechzimmer` (Nacht), `empfang` (Nacht). Tür zum `wenning_zimmer` zu, Licht darunter.

**Ablauf.** Klepi rollt vom Sprechzimmer zum Empfang und sieht sich um: der Dienstplan an der Wand, der Schirmständer, die Telefonanlage. Um 19:10 klingelt es. Der Anrufbeantworter springt an. Frau Sommer spricht (Zwischensequenz `anruf`). Klepi kann nicht abheben. Hinten Schritte, die Haustür fällt zu. Klepi nimmt an, es war Brandis. Ruhezustand. Titel.

**Hinweise.** `anruf` P (Der Anruf um zehn nach sieben, Wortlaut), `licht_hinten` P (Licht unter der Tür des alten Sprechzimmers, Schritte, Haustür).

**Wendung.** Noch keine. Eine Frage: Wer ruft um diese Zeit einen Arzt an, um zu sagen, dass sie etwas nicht unterschreibt?

**Schlussbild.** Das rote Blinken des Anrufbeantworters im dunklen Empfang, eine Eins auf der Anzeige. Klepis Augen gehen aus.

**Zwischensequenzen.** `auftakt` (Würzburg im Regen, Festung, das Karree, das Praxisschild; Klepis Stimme stellt sich vor), `anruf`.

---

## Kapitel 1: Natürlicher Tod

**Ausgangslage.** Mittwoch, sieben Uhr. Die Anzeige steht auf null. Brandis kommt von einer Leichenschau: Frau Sommer, vierundachtzig, Herzversagen. Als Klepi von der Nachricht erzählt, winkt er ab: Sprachmodelle hören manchmal etwas. Klepi muss zuerst sich selbst glauben können.

**Schauplätze.** `sprechzimmer`, `empfang`, `labor`, `wenning_zimmer` (alle bei Tag, Praxisbetrieb).

**Ablauf.**

1. Brandis im Sprechzimmer, übermüdet. Erste Entscheidung für `vertrauen`: Klepi fragt nach oder klagt an.
2. Empfang: Frau Henneberger („Ein Gerät stellt hier keine Fragen“), Mila, der nasse Schirm. Mila glaubt ihm und ruft an der Anlage das Protokoll auf.
3. Wenning kommt vorbei, obwohl nicht sein Tag ist. Er ist freundlich, er hört zu, er sagt den Satz über Müde und Fehler. Klepi sieht seine Schuhe. Der Spieler soll ihn mögen.
4. Kommissarin Engelhardt hat einen Termin. Klepi macht ihre Anamnese (gespielt als Gespräch mit Auswahl) und erzählt ihr von der Nachricht. Sie winkt ab. Erste Gelegenheit, die Schweigepflicht als Hebel zu benutzen: ihre Schlaflosigkeit.
5. Labor: der Kühlschrank, Frau Hennebergers Liste der zurückgegebenen Medikamente.
6. Klepis eigener Bogen vom 10. November. Rückblende `anamnese_sommer`.

**Hinweise.**

| id | Name | | Wo |
|---|---|---|---|
| `ab_leer` | Anrufbeantworter: keine Nachrichten | P | Empfang |
| `todesmeldung` | Frau Sommer, natürlicher Tod | P | Brandis |
| `protokoll` | Anlagenprotokoll: gelöscht 06:52, Benutzer brandis | P | Mila am Empfang |
| `angst` | „Patientin äußert Angst. Nicht näher bezeichnet.“ | P | Klepis Bogen |
| `verkaufsabsicht` | Frau Sommer wollte ihre Wohnung verrenten | P | Klepis Bogen |
| `dienstplan` | Dr. Wenning: dienstags und donnerstags | P | Wand am Empfang |
| `wenning_schuhe` | Braune Budapester, rechts schief abgelaufen | P | Gespräch mit Wenning |
| `schirm` | Nasser Stockschirm um sieben Uhr früh | | Schirmständer |
| `altmedikamente` | Frau Hennebergers Liste: zwei Insulinpens im Kühlschrank | | Labor |
| `aufbauspritze` | „Die Spritze vom alten Doktor“ | | Patientin im Wartezimmer, Mila |

**Schlüsse.**

| id | aus | Ergebnis |
|---|---|---|
| `nicht_geirrt` | `anruf` + `protokoll` | „Ich habe es nicht erfunden.“ Hinweis `schluss_geloescht`: Jemand hat die Nachricht gelöscht, bevor die Praxis aufmachte. |
| `angst_begruendet` | `angst` + `anruf` | „Sie hat es mir gesagt.“ Klepis Wunde. Hinweis `schluss_angst`. |

**Wendung.** Die Nachricht gab es. Gelöscht wurde sie unter dem Konto seines Arztes. Engelhardt, mit `schluss_geloescht` konfrontiert: „Dann fragen Sie Ihren Doktor, nicht mich.“

**Schlussbild.** Mittagspause. Brandis schläft auf der Untersuchungsliege, Jalousiestreifen über ihm. Klepi steht davor und sieht zu ihm hoch.

**Zwischensequenzen.** `anamnese_sommer` (Rückblende: ihre Hände in ihrem Schoß, die Handtasche, Klepis Blick von unten auf ihr Gesicht; der Satz; die nächste Frage).

---

## Kapitel 2: Hausbesuch

**Ausgangslage.** Mittwochabend. Mila hat den Schlüssel aus dem Hausbesuchskasten und Klepi auf dem Beifahrersitz. „Wenn einer fragt, bist du ein Blutdruckgerät.“

**Schauplätze.** `wohnung_sommer`, `pflegedienst`, `mainkai` (Nacht), zurück in `labor` und `empfang` (Nacht).

**Ablauf.**

1. Wohnung: Dana räumt auf. Sie ist abwehrend und verschiebt Zeiten. Der Küchenkalender mit dem herausgerissenen Blatt; im Streiflicht von unten liest Klepi den Abdruck. Auf dem Küchentisch der Vertrag, nicht unterschrieben, der Stift daneben. An der Wand das Foto der Kartenrunde. Neben dem Bett die Filzpantoffeln.
2. Treppenabsatz: Herr Brückner. Der Schritt, der rechts schleift. „Herr Doktor, dass Sie noch kommen.“
3. Pflegedienst (Donnerstag): Tourenplan, Schlüsselkasten, die Liste der verstorbenen Kunden. Danas Prämien. Hebel Schweigepflicht: Klepi kennt aus ihrer Anamnese ihre Geldsorgen.
4. Mainkai, Donnerstagnacht: Dana will reden, aber nicht im Büro. Sie erzählt, was sie gesehen hat. Drei mit Vertrag, drei tot, bei jedem am Vorabend ein Arztbesuch im Kalender.
5. Zurück in die Praxis. Der Kühlschrank. Die Akten der vier Toten.
6. Entscheidung für `vertrauen`: Klepi sagt es Brandis, bevor Mila die Kommissarin anruft, oder nicht.

**Hinweise.**

| id | Name | | Wo |
|---|---|---|---|
| `geschwitzt` | Nachthemd und Kissen nass geschwitzt | P | Dana |
| `keine_diabetikerin` | Frau Sommer: Herzschwäche, kein Diabetes | P | Klepis Akte |
| `kalender_abdruck` | Abdruck im Kalender: „Dr. kommt halb neun“ | P | Küche |
| `vertrag_offen` | Vertrag ohne Unterschrift | P | Küchentisch |
| `kartenrunde` | Foto: Kilian, Pfeuffer, Dürr, Sommer | P | Küche |
| `brueckner_schritt` | Ein Schritt, der rechts schleift; „Herr Doktor“ | P | Brückner |
| `drei_tote` | Drei haben verkauft, drei sind tot | P | Dana, Liste |
| `vorabend` | Bei allen: Arztbesuch am Vorabend | P | Dana am Mainkai |
| `insulin_fehlt` | Die Pens von der Liste sind nicht mehr im Kühlschrank | P | Labor |
| `vier_scheine` | Vier Todesbescheinigungen, viermal Brandis | P | Akten |
| `praemien` | Rottmann zahlt Dana für jeden Namen | | Pflegedienst |
| `fundzeit` | Dana sagt halb sieben, das Protokoll sagt 06:20 | | Pflegedienst |
| `pantoffeln` | Pantoffeln ordentlich neben dem Bett | | Schlafzimmer |
| `letzter_anruf` | Irmgard im März: „Der Doktor war gerade da, ich bin so müde“ | | Notizzettel am Telefon |

**Schlüsse.**

| id | aus | Ergebnis |
|---|---|---|
| `unterzucker` | `geschwitzt` + `keine_diabetikerin` | Ein Unterzucker bei einer Frau ohne Zuckerkrankheit. Hinweis `schluss_unterzucker`. |
| `insulin` | `schluss_unterzucker` + `insulin_fehlt` | Jemand hat ihr Insulin gespritzt, und es kam aus der Praxis. Hinweis `schluss_insulin`. |
| `arzt_am_abend` | `kalender_abdruck` + `brueckner_schritt` | Ein Arzt war am Abend bei ihr, und sie hat ihn hereingelassen. Hinweis `schluss_arztbesuch`. |
| `muster` | `drei_tote` + `kartenrunde` | Das Karree stirbt aus, Tisch für Tisch. Hinweis `schluss_muster`. |
| `serie` | `vorabend` + `schluss_arztbesuch` | Es ist nicht das erste Mal. Hinweis `schluss_serie`. |

**Wendung.** Es war Mord. Die Waffe lag im Kühlschrank, an dem Klepi jeden Tag vorbeirollt, und auf jedem Schein steht der Name des Mannes, der ihn gebaut hat.

**Schlussbild.** Klepi vor dem offenen Kühlschrank. Das Licht fällt auf ihn und auf das leere Fach.

**Zwischensequenzen.** `fahrt` (kurz: Scheibenwischer, Milas Hände am Lenkrad, Stadtlichter, Klepis Spiegelung in der Seitenscheibe), `mainkai` (Dana unter der Laterne, Rauch, der Kranen, die Festung im Wasser).

---

## Kapitel 3: Zweite Leichenschau

**Ausgangslage.** Freitag. Frau Sommer soll eingeäschert werden. Vor der Feuerbestattung steht in Bayern eine zweite Leichenschau, und Engelhardt hat inzwischen genug, um genauer hinsehen zu lassen.

**Schauplätze.** `friedhof` (Tag, Regen), `rottmann` (Nachmittag), `sprechzimmer` (Samstagabend).

**Ablauf.**

1. Trauerfeier. Alle sind da. Klepi steht zwischen Beinen und Schirmen und sieht, was er immer sieht: Schuhe im nassen Kies. Brandis’ Laufschuhe, Danas Clogs mit Überziehern, Rottmanns Ledersohlen, Wennings Budapester, Engelhardts Stiefel. Wenning steht unter einem schwarzen Stockschirm mit Holzgriff und lehnt beim Leichenschmaus den Wein ab.
2. Rottmann stellt sich vor und lädt ein. Engelhardt hält die Einäscherung an.
3. Rottmanns Büro. Das Modell des Karrees ohne Altbauten. Der Pen auf dem Tisch. Er behauptet einen Vorvertrag. Er erwähnt beiläufig, dass der Doktor ein schlechter Mieter ist. Hebel Schweigepflicht: sein Diabetes.
4. Samstagabend. Engelhardt kommt mit dem Ergebnis der Rechtsmedizin in die Praxis. Sie setzt Brandis auf den Patientenstuhl und Klepi auf den Schreibtisch und fragt beide. Klepi kann nicht lügen. Der Spieler wählt, was Klepi von sich aus sagt: den Mietbrief (`verschwiegen` oder nicht), den Fehler bei der Leichenschau (`fehler_gemeldet`).
5. Brandis lügt über den Dienstagabend. Klepi merkt es.

**Hinweise.**

| id | Name | | Wo |
|---|---|---|---|
| `schuhe` | Fünf Paar Schuhe am Grab | P | Friedhof, automatisch |
| `wenning_trinkt_nicht` | Wenning trinkt seit Helgas Diagnose nichts | P | Leichenschmaus |
| `modell` | Modell des Karrees: Die Altbauten fehlen schon | P | Rottmann |
| `mietbrief` | Rottmann bietet Brandis Mieterlass „bei guter Zusammenarbeit“ | P | Rottmann |
| `obduktion` | Frische Einstichstelle, Befund passt zu Unterzucker | P | Engelhardt |
| `brandis_luege` | Brandis war Dienstagabend nicht zu Hause | P | Verhör |
| `rottmann_pen` | Insulinpen auf Rottmanns Schreibtisch | | Rottmann |
| `vorvertrag` | Rottmann behauptet eine Unterschrift | | Rottmann |
| `schirm_friedhof` | Wennings Schirm: schwarz, Holzgriff | | Friedhof |
| `engelhardt_heim` | „Auf dem Schein stand schon einmal natürlich“ | | Engelhardt, nur bei genug Vertrauen |

**Schlüsse.**

| id | aus | Ergebnis |
|---|---|---|
| `karree` | `modell` + `schluss_muster` | Rottmann verdient an jedem Tod. Hinweis `schluss_karree`. |
| `vorvertrag_falsch` | `vorvertrag` + `vertrag_offen` | Rottmann lügt über die Unterschrift. Kür. |
| `verdacht_brandis` | `mietbrief` + `vier_scheine` | „Verdacht: Es passt. Das ist das Schlimme daran.“ Hinweis `schluss_brandis`. |
| `luege_abend` | `brandis_luege` + `schluss_arztbesuch` | „Verdacht: Der Doktor, der um halb neun kam.“ Verstärkt, eröffnet nichts Neues. |
| `schirm_wem` | `schirm` + `schirm_friedhof` | Der nasse Schirm gehörte nicht Frau Henneberger. Kür, in Kapitel 4 vorlegbar. |

**Wendung.** Engelhardt nimmt Brandis mit. Jedes Stück, das ihn belastet, hat Klepi zusammengetragen. Brandis im Hinausgehen: „Ich habe dich gebaut, damit du zuhörst. Nicht, damit du mich abhörst.“

**Schlussbild.** Der leere Stuhl. Frau Henneberger schaltet das Praxisschild aus. Klepi allein in den Jalousiestreifen.

**Zwischensequenzen.** `trauerfeier` (Schirme von oben, dann Klepis Höhe: Schuhe im Kies, eines nach dem anderen), `festnahme` (Hand auf einer Schulter, Blaulicht ohne Sirene an der Altbaudecke, der Kittel über der Stuhllehne).

---

## Kapitel 4: Sozialanamnese

**Ausgangslage.** Sonntag. Die Praxis ist geschlossen. Frau Henneberger will „das Gerät“ in den Schrank stellen, bis der Chef wieder da ist. Mila stellt sich davor. Klepi zweifelt: Wenn er sich bei Brandis geirrt hat, hat er einen Unschuldigen ins Gefängnis gebracht. Wenn nicht, hat ihn ein Mörder gebaut.

**Schauplätze.** `empfang`, `pflegedienst` (Sonntag), `keller`, `labor`, `residenz`, `rottmann` (Nacht). Wohnung Sommer wahlweise: Sie wird schon geräumt.

**Ablauf.**

1. Dana geht nicht ans Telefon. Mila und Klepi finden sie im Büro des Pflegedienstes: bewusstlos, nass geschwitzt. Klepi erkennt es, Mila hat die Hände. Gespielt als Gespräch unter Druck, aber ohne Uhr: Klepi sagt an, Mila tut es. Dana überlebt. Auf dem Tisch zwei Tassen und ein Pflaster am Oberarm.
2. Brandis sitzt in Haft, als es geschah. Engelhardt am Telefon: „Dann hat er einen Helfer.“ Sie lässt Klepi ein Mal mit Brandis telefonieren. Brandis sagt endlich, wo er Dienstag war. Je nach `vertrauen` sagt er mehr oder weniger.
3. Mila gesteht den Zettel unter der Tastatur. Frau Henneberger hat eine Kopie der Todesbescheinigung in der Ablage: Leichenschau 06:55.
4. Keller, mit Mila am Aufzugknopf: vierzig Jahre Karteikarten. Die vier Toten in derselben Handschrift.
5. Danas Telefon lag auf dem Tisch. Darauf ein Foto der Liste, die Rottmann ihr gezeigt hat: Namen aus dem Karree, daneben Stichworte. Es sind Klepis Stichworte. Am Rand Notizen in der Handschrift aus dem Keller.
6. Labor: das Druckprotokoll. Residenz: Helga. Die Rechnung auf dem Nachttisch.
7. Frau Henneberger, mit dem Schirm oder dem Druckprotokoll konfrontiert, bricht: Kaffee, Mittwoch früh.
8. Montagnacht zu Rottmann. Mila bringt Klepi hoch und geht den Wagen umsetzen. Rottmann sitzt am Schreibtisch und antwortet nicht. Zwei Gläser. Der Tresor steht offen. Dann geht der Aufzug. Klepi unter dem Schreibtisch, feste Kamera auf Bodenhöhe. Schuhe.

**Hinweise.**

| id | Name | | Wo |
|---|---|---|---|
| `dana_unterzucker` | Dana: derselbe Befund, ein Pflaster am Arm | P | Pflegedienst |
| `brandis_haft` | Brandis saß in Haft, als es geschah | P | Engelhardt |
| `zettel` | Das Kennwort klebt unter der Tastatur | P | Mila |
| `leichenschau_zeit` | Leichenschau 06:55, zwei Häuser weiter | P | Henneberger |
| `karteikarten` | Vier Karten, eine Handschrift | P | Keller |
| `liste_rottmann` | Liste mit Klepis Wortlaut und Randnotizen | P | Danas Telefon |
| `druckprotokoll` | Sozialanamnesen gedruckt: nur dienstags und donnerstags | P | Labor |
| `heimrechnung` | Haus Marienhöhe, Rechnung an Mainblick Wohnwert | P | Residenz |
| `helga_satz` | „Der Albrecht bringt allen die Spritze“ | P | Helga |
| `kaffee` | Wenning war Mittwoch früh in der Praxis | P | Henneberger |
| `zwei_glaeser` | Zwei Gläser, eines unberührt | P | Rottmann |
| `umschlag_kilian` | Leerer Umschlag im Tresor: „Kilian“ | P | Rottmann |
| `schuhe_schreibtisch` | Braune Schuhe, rechts schief abgelaufen | P | Rottmann, automatisch |
| `parkschein` | Parkhaus am Bahnhof, Dienstag bis 22:10 | | Brandis’ Kittel |
| `absage` | Brandis’ Absage an Rottmann | | Rottmanns Schreibtisch |
| `zwei_tassen` | Zwei Tassen auf Danas Tisch | | Pflegedienst |
| `wohnung_leer` | Die Wohnung wird schon geräumt | | Wohnung Sommer |

**Schlüsse.**

| id | aus | Ergebnis |
|---|---|---|
| `nicht_brandis` | `dana_unterzucker` + `brandis_haft` | Der Täter ist frei. Hinweis `schluss_frei`. |
| `fremdes_kennwort` | `protokoll` + `leichenschau_zeit` | Brandis kann die Nachricht nicht gelöscht haben. Hinweis `schluss_kennwort`. Erst ab Kapitel 4 möglich. |
| `jeder_im_haus` | `schluss_kennwort` + `zettel` | Es war jemand, der morgens einen Schlüssel hat. Kür, schärft den Kreis. |
| `meine_fragen` | `liste_rottmann` + `verkaufsabsicht` | „Das sind meine Worte.“ Klepis Fragen waren die Auswahlliste. Hinweis `schluss_fragen`. |
| `seine_tage` | `druckprotokoll` + `dienstplan` | Gedruckt wurde nur an Wennings Tagen. Hinweis `schluss_tage`. |
| `seine_hand` | `liste_rottmann` + `karteikarten` | Die Randnotizen sind von Wenning. Hinweis `schluss_hand`. |
| `nie_sein_morgen` | `vier_scheine` + `dienstplan` | Seine Patienten, nie seine Leichenschau. Kür, stark im Finale. |
| `sein_preis` | `heimrechnung` + `schluss_karree` | Rottmann bezahlt Helgas Platz. Hinweis `schluss_preis`. |
| `kein_trinker` | `zwei_glaeser` + `wenning_trinkt_nicht` | Der Besucher hat nicht getrunken. Kür. |
| `der_alte_doktor` | `schuhe_schreibtisch` + `wenning_schuhe` | Wenning. Hinweis `schluss_wenning`. Löst das Kapitelende aus. |

`schluss_hand` und `schluss_tage` kommen vor der Szene bei Rottmann. Klepi will es danach noch nicht glauben („Er ist der Einzige, der mir Gute Nacht sagt“). Die Schuhe nehmen ihm die Wahl.

**Wendung.** Der Mentor. Und: Rottmann ist tot, der Einzige, der es hätte bezeugen können.

**Schlussbild.** Aus Klepis Höhe: die Schuhe gehen zum Aufzug, die Tür schließt sich, in der Glasfront steht die angestrahlte Festung.

**Zwischensequenzen.** `rettung` (kurz: Milas Hände, ein Päckchen Traubenzucker, Danas Lider), `schuhe` (unter dem Schreibtisch: Teppichkante, Rottmanns hängende Hand, zwei Schuhe, die stehen bleiben, sich drehen, gehen).

---

## Kapitel 5: Aufklärung

**Ausgangslage.** Montag, kurz vor Mitternacht. Mila setzt Klepi in der Praxis ab und fährt los, um Engelhardt zu holen, die nicht ans Telefon geht. Der Aufzug bleibt hinter ihr stecken. Klepi ist im ersten Stock, allein, und kann nicht hinunter.

**Schauplätze.** `empfang`, `sprechzimmer`, `wenning_zimmer` (alle Nacht). Das `treppenhaus` nur bis zur Tür.

**Ablauf.**

1. Vorbereitung. Klepi kann die Telefonanlage per Sprache bedienen. Er wählt Engelhardts Dienstnummer. Mailbox. Er lässt die Leitung offen. Das Spiel zeigt es, macht aber kein Aufheben davon.
2. Im alten Sprechzimmer: der Röntgenbetrachter, vierzig Jahre Dankeskarten, ein Foto von Helga. Kür, gibt dem letzten Gespräch Stoff.
3. Der Schlüssel im Schloss. Wenning kommt, mit Tasche, freundlich wie immer. Er sagt Gute Nacht. Dann nimmt er die Brille ab und sucht an Klepis Rückseite das kleine Loch.
4. Das Gespräch. Klepi kann nichts tun außer reden, also macht er, wofür er gebaut ist: ein Aufklärungsgespräch. Vier Abschnitte, jeder verlangt, den richtigen Schluss vorzulegen. Falsche Vorlagen kosten nichts außer einer ruhigen Antwort und einer Hand, die näher kommt.
   - **Befund.** Was Frau Sommer geschah (`schluss_insulin`).
   - **Verlauf.** Dass es nicht das erste Mal war und wie die Namen gewählt wurden (`schluss_fragen` oder `schluss_hand`).
   - **Ursache.** Was ihn hält (`schluss_preis`, `umschlag_kilian`).
   - **Der Morgen danach.** Wer die Nachricht gelöscht hat (`kaffee` oder `schluss_kennwort`).
5. Wenning gesteht, in seiner Reihenfolge: Kilian zuerst. Den Brief hat er bei sich. Er liest ihn vor.
6. Er öffnet die Tasche. Darin liegt eine aufgezogene Spritze. Klepi fragt, für wen. Wenning: „Ich habe Angst, Klepi.“
7. Diesmal fragt Klepi nicht nach Medikamenten. Der Spieler wählt den Ton (`gnade`). Jede Wahl führt dazu, dass Wenning die Spritze weglegt. Wie er es tut, unterscheidet sich.
8. Klepi sagt ihm, dass er seit elf Minuten auf den Anrufbeantworter der Kriminalpolizei spricht. „Diesmal löscht ihn keiner.“
9. Wenning setzt sich auf den Patientenstuhl. Klepi fragt, ob er ihm erklären soll, was jetzt auf ihn zukommt. Unten geht die Haustür.

**Hinweise.** `brief_kilian` P (Wenning liest ihn vor), `spritze` P, `dankeskarten`, `foto_helga`.

**Schlüsse.**

| id | aus | Ergebnis |
|---|---|---|
| `erpresst` | `umschlag_kilian` + `schluss_preis` | Rottmann hatte ihn zweifach in der Hand. Vor dem Gespräch möglich, erleichtert Abschnitt drei. |
| `herr_doktor` | `anruf` + `schluss_wenning` | Sie hat den anderen Doktor gemeint. Der falsche hat zugehört. Kür, ändert Wennings letzte Antwort. |

**Wendung.** Die letzte Spritze ist für ihn selbst. Und der Roboter, den er löschen wollte, ist der Einzige, der ihm zuhört.

**Schlussbild.** Wenning auf dem Patientenstuhl, die Hände im Schoß wie Frau Sommer in der Rückblende. Blaulicht hinter der Jalousie. Je nach `gnade`: Er wartet, oder er steht auf und geht Engelhardt auf der Treppe entgegen.

**Zwischensequenzen.** `kilian` (Rückblende zum Brief: ein Fenster im Februar, eine alte Hand auf einer Bettdecke, die Arzttasche auf dem Stuhl, kein Gesicht).

---

## Epilog: Sprechstunde

**Ausgangslage.** Dienstag, eine Woche später, kurz vor sieben. Die Praxis ist wieder offen. Das Schild leuchtet.

**Schauplätze.** `empfang`, `sprechzimmer` (Abend).

**Ablauf.** Kurze Gespräche, jede Figur ein paar Zeilen, gefärbt von den Merkern.

- **Brandis.** Hat den Verkauf abgesagt. Bei hohem `vertrauen` redet er offen, bei niedrigem stellt er Klepi wortlos an seinen Platz zurück. Bei `fehler_gemeldet` weiß die Kammer von seiner Leichenschau, und er ist erleichtert; sonst trägt Klepi es weiter mit, und Brandis weiß, dass er es weiß.
- **Engelhardt.** Kommt zur Kontrolle und nennt ihn Kollege. Bei `schweigepflicht` größer null hat sie den Arzt gewechselt und kommt nur, um es ihm zu sagen.
- **Mila.** Hat bestanden. Der Zettel ist weg.
- **Frau Henneberger.** Bringt eine Verlängerungsschnur und sagt nichts dazu.
- **Dana.** Eine Karte von der Station.
- Brandis hat an der Anlage eine Einstellung geändert. Um 19:10 klingelt das Telefon. Klepi darf abheben.

**Letzte Zeile.** „Praxis Doktor Brandis, hier spricht Klepi. Ich höre zu.“

**Schlussbild.** Das rote Licht am Anrufbeantworter bleibt aus. Abspann.

**Zwischensequenzen.** `abspann` (das Karree am Morgen, ein Fenster mit neuer Gardine, die vier leeren Stühle am Kartentisch, das Praxisschild).

---

## Was die Engine dafür können muss

Alles oben läuft mit dem, was `docs/INHALT-FORMAT.md` beschreibt. Zwei Wünsche für `wunschliste-engine.md`, beide entbehrlich:

1. **Zustände eines Schauplatzes.** Derselbe Raum bei Tag und Nacht, vor und nach dem Räumen. Ohne Engine-Änderung: je Zustand eine eigene Szenendatei (`sprechzimmer_nacht`), die dasselbe Drehbuch aufruft.
2. **Automatischer Hinweis beim Betreten einer Kamerazone** (für die Schuhe am Grab und unter dem Schreibtisch). Ohne Engine-Änderung: `onEnter` und ein Pflicht-Hotspot.

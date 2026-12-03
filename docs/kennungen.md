# Kennungen der Karten

Stand: 02.12.2026 (App-Version 2026.12.02.8, Änderung `modul-kennungen`).

Jede Karte in SportCoach trägt eine feste Kennung. Damit lässt sich über Karten reden, ohne ihren Ort zu beschreiben: „L2 und R1 widersprechen sich heute“.

## Schema

Kennung = Themenbuchstabe + Nummer. Der Buchstabe richtet sich danach, **was** die Karte misst, nicht danach, wo sie liegt.

| Buchstabe | Thema | Inhalt |
|---|---|---|
| L | Last | Tageslast, Belastungsquote, Wochen nach Art, Trainingsstatus |
| R | Regeneration | HRV, Ruhepuls, Schlaf, Befinden, Erholungsverlauf |
| F | Form & Leistung | Wochen-km, Pace und Herzfrequenz, Effizienz, Zonen, Leistung, Dynamik, Prognose, Rekorde, Listen der Einheiten |
| G | Gesundheit | Bereitschaft (Ampel), Empfehlung, Körperkarte (Eingabe), Hinweise |
| P | Planung | Plan, Nächste 7 Tage, Wettkämpfe, Events, Kalender, Ziele, Abzeichen |
| D | Daten | Check-in und Erfassen, Speicher, Importe, Profil, Zonen, Ausrüstung, Version |
| E | Experimentell | E1–E14, Karten in der Testphase (unverändert) |

Themen-Kennungen haben nie eine führende Null: Die HRV ist R1.

## Regeln zur Vergabe

1. **Dieselbe Sache hat überall dieselbe Kennung.** Die Belastungsquote ist L2, als Kachel auf Heute, als Kachel auf Belastung und als Diagramm. Kachel und Detail derselben Sache teilen sich eine Kennung.
2. **Nummern sind fest.** Einmal vergeben, nie neu verteilt. Zieht eine Karte auf eine andere Seite, behält sie ihre Kennung; nur `seiten` ändert sich.
3. **Neue Karte → nächste freie Nummer** ihres Themas, eingetragen in `MODULES` (in `index.html`) und in dieser Datei.
4. **Entfernte Nummern bleiben frei.** Sie werden hier unter „Frei und reserviert“ vermerkt und nicht wieder vergeben.
5. **Übernahme einer E-Karte:** Sie bekommt eine Themen-Kennung; der Eintrag in `MODULES` erhält `frueher:'E14'`, dann nennen Tooltip und Übersicht die alte Nummer. Die E-Nummer wird nicht neu vergeben.
6. Kacheln, Tabellen und Diagramme **innerhalb** einer Karte gehören zu deren Kennung und bekommen keine eigene.
7. Dialoge (Event, Ziel) gehören zur Karte, aus der sie geöffnet werden, und haben keine eigene Kennung. Banner (öffentliche Vorschau, Home-Bildschirm, Datenordner, Konflikt, Demo-Daten) ebenfalls nicht. Die Erinnerung an die Sicherung ist ein Hinweis in G4 und in D1, „Nach Update suchen“ ein Teil von D4. Die Karte „Experimentelle Kennzahlen“ ist nur das Inhaltsverzeichnis von E1–E14 und trägt `data-modx` (bewusst ohne Kennung).

### Frei und reserviert

- **L5** ist für die Form-Kurve (E14) reserviert. Bis zur Übernahme bleibt die Karte E14.
- **G2** ist frei gehalten: Die Karte dieser Nummer gibt es in dieser Fassung nicht. Die Nummer wird nicht anders vergeben.

SportCoach gibt es in mehreren Fassungen mit derselben Liste. Eine Karte, die es nur in einer Fassung gibt, bekommt eine Nummer, die in keiner anderen belegt ist; in den übrigen Fassungen bleibt diese Nummer frei.

### Zwei Festlegungen, die man kennen sollte

- Die Eingabe der Körperkarte unter Erfassen ist **G3** (Vorgabe des Schemas), ihre Auswertung bleibt **E10**. Die Eingabe des Tagesprotokolls trägt dagegen weiter **E2**, weil Eingabe und Auswertung dort dieselbe Testkarte sind.
- Die Kachel „Monotonie (7 Tage)“ auf Belastung trägt **E6**, weil sie dieselbe Sache zeigt wie die Karte E6.

## Vollständige Liste

„Seite(n)“: Die erste Seite ist der Hauptort, dorthin springt die Suche. „Kacheln“ nennt die Kacheln der Kachelreihen, die dieselbe Kennung tragen (`TILE_MOD`).

### L – Last

| Kennung | Name | Seite(n) | Kurzbeschreibung |
|---|---|---|---|
| L1 | Tageslast | Belastung, Heute, Kraft & Training | Trainingslast pro Tag (Dauer × RPE), dazu die Summen der letzten 7 Tage und der Woche. Kacheln: Load letzte 7 Tage, Load diese Woche. |
| L2 | Belastungsquote (ACWR) | Belastung, Heute | Akute Last (7 Tage) gegenüber der chronischen Last (28 Tage); Sweet Spot 0,8–1,3. Kacheln: Belastungsquote (ACWR). |
| L3 | Belastung pro Woche nach Art | Belastung | Wochenlast, aufgeteilt nach Lauf, Kraft, Core und weiteren Arten. |
| L4 | Trainingsstatus (COROS) | Belastung, Heute | Status und Lastverhältnis der Uhr: gemessen, aus Bild gelesen oder berechnet. |
| L6 | Trainingszeit pro Woche | Kraft & Training | Stunden pro Woche nach Art. Kacheln: Stunden diese Woche. |
| L7 | Einheiten pro Woche | Kraft & Training | Anzahl der Läufe, Kraft-, Core- und weiteren Einheiten je Woche. Kacheln: Läufe diese Woche, Kraft diese Woche, Core diese Woche, Weitere Aktivitäten. |

### R – Regeneration

| Kennung | Name | Seite(n) | Kurzbeschreibung |
|---|---|---|---|
| R1 | HRV | Erholung, Heute | Herzfrequenzvariabilität im Schlaf gegenüber deinem Normalbereich. Kacheln: HRV. |
| R2 | Ruhepuls | Erholung, Heute | Ruhepuls gegenüber dem Schnitt der letzten 7 Tage. Kacheln: Ruhepuls. |
| R3 | Schlaf | Erholung, Heute | Schlafdauer der letzten Nacht und im 7-Tage-Schnitt. Kacheln: Schlaf. |
| R4 | Befinden | Erholung, Heute | Subjektives Befinden aus dem Check-in (1–5). Kacheln: Befinden heute, Befinden. |
| R5 | Erholung im Verlauf | Erholung, Heute | HRV, Ruhepuls, Schlaf und Befinden auf einer gemeinsamen Zeitachse. |

### F – Form & Leistung

| Kennung | Name | Seite(n) | Kurzbeschreibung |
|---|---|---|---|
| F1 | Lauf-km pro Woche | Laufen: Form, Heute | Laufumfang je Woche gegenüber dem Plan. Kacheln: Kilometer diese Woche, Lauf-km diese Woche. |
| F2 | Pace und Herzfrequenz | Laufen: Form | Tempo bei gleicher Herzfrequenz: jeder Lauf ein Punkt, mit Trend. |
| F3 | Lauf-Effizienz | Laufen: Form | Meter pro Herzschlag gegenüber dem gleitenden Schnitt. Kacheln: Lauf-Effizienz. |
| F4 | Herzfrequenz-Zonen (80/20) | Laufen: Form | Zeit in den Zonen pro Woche und Anteil der lockeren Laufzeit. Kacheln: 80/20-Anteil (4 Wo.). |
| F5 | Prognose und Event-Score | Wettkämpfe, Laufen: Form | Prognose aus der aktuellen Form (VDOT) und wie realistisch die Zielzeit ist. Kacheln: Halbmarathon-Prognose. |
| F6 | Rekorde und Bestenliste | Rekorde | Bestzeiten und die Top 10 je Kennzahl. |
| F7 | Effizienz verbessern | Laufen: Form | Befunde aus deinen Läufen und Empfehlungen dazu. |
| F8 | Laufleistung (Watt) | Laufen: Form | Leistung pro Lauf. |
| F9 | Laufdynamik | Laufen: Form | Bodenkontaktzeit, vertikale Bewegung und Schrittlänge pro Lauf. |
| F10 | Längster Lauf | Laufen: Form | Längster Lauf der letzten 4 Wochen. Kacheln: Längster Lauf (4 Wo.). |
| F11 | Letzte Läufe | Laufen: Einheiten | Läufe im Zeitraum als Liste mit Summen; „Details“ öffnet die Aktivität. Kacheln: Letzter Lauf, Läufe im Zeitraum, Kilometer im Zeitraum, Ø Pace im Zeitraum. |
| F12 | Alle Aktivitäten im Zeitraum | Kraft & Training | Tabelle aller Einheiten im gewählten Zeitraum. |
| F13 | Aktivität im Detail | Aktivität | Eine Einheit mit allen Werten, Verlauf, Karte, Runden und Sätzen. |
| F14 | Kilometer-Splits | Aktivität | Tempo, Herzfrequenz und Kadenz je Kilometer eines Laufs. |
| F15 | Alle Einheiten | Daten & Einstellungen, Erfassen | Vollständige Liste aller Einheiten mit RPE und Art. Kacheln: Letzte Einheit, Einheiten. |

### G – Gesundheit

| Kennung | Name | Seite(n) | Kurzbeschreibung |
|---|---|---|---|
| G1 | Bereitschaft (Tagesampel) | Heute | Kann ich heute trainieren? Ampel aus HRV, Ruhepuls, Schlaf, Befinden und Last. |
| G3 | Körperkarte: Eingabe | Erfassen | Beschwerden je Körperstelle eintragen; die Auswertung steht in E10. |
| G4 | Hinweise | Heute | Hinweise auf der Startseite, z. B. fehlende RPE oder Schuhe am Limit. |
| G5 | Empfehlung für heute | Heute | Regeln aus den letzten 3 Tagen, abgeglichen mit der geplanten Einheit. |

### P – Planung

| Kennung | Name | Seite(n) | Kurzbeschreibung |
|---|---|---|---|
| P1 | Aktiver Plan | Trainingsplan | Trainingsplan mit Wochen, Phasen und Umfang. Kacheln: Aktiver Plan, Planwoche, Phase, Umfang diese Woche, Nächste Schlüsseleinheit. |
| P2 | Nächste 7 Tage | Kalender, Heute | Geplante Einheiten und Events der kommenden Woche. |
| P3 | Wettkämpfe | Wettkämpfe, Heute | Countdown, Ziel, Prognose und Score je Wettkampf. |
| P4 | Kalender | Kalender | Monatsüberblick mit Plan, Events und erledigten Einheiten, dazu das Tagesdetail. |
| P5 | Ziele | Ziele & Abzeichen, Heute | Eigene Ziele mit Soll-Linie und Hochrechnung. |
| P6 | Einheiten bestätigen | Heute | Geplante Einheiten als erledigt, teilweise oder ausgefallen bestätigen; Plananpassungen. |
| P7 | Kommende Events | Wettkämpfe | Alle kommenden Events zum Bearbeiten. |
| P8 | Kalender-Abgleich (.ics) | Kalender | Plan in den Google- oder iPhone-Kalender bringen und Termine einlesen. |
| P9 | Abzeichen | Ziele & Abzeichen | Abzeichen aus allen Einheiten, mit Datum und auslösender Einheit. |
| P10 | Kilometertafel | Ziele & Abzeichen | Kilometer je Sportart, Jahre im Vergleich und Bestmarken. |
| P11 | Schritte | Ziele & Abzeichen, Heute | Schritte pro Tag aus Uhr und iPhone, je Tag eine Quelle. |
| P12 | Offizielle Wettkämpfe | Ziele & Abzeichen | Läufe als offizielle Wettkämpfe bestätigen. |
| P13 | Meine Pläne | Trainingsplan | Gespeicherte Pläne aktivieren, bearbeiten oder löschen. |
| P14 | Plan-Coach | Trainingsplan | Neuen Plan aus Ziel, Datum und Umfang erstellen, mit Vorschau. |

### D – Daten

| Kennung | Name | Seite(n) | Kurzbeschreibung |
|---|---|---|---|
| D1 | Speicher und Sicherheit (bis 03.12.2026 „Speicherort“) | Daten & Einstellungen | Datenordner verbinden, Verschlüsselung und Sperre, Sicherung und Export; Bestand der Daten. Kacheln: Datenordner, Daten seit. |
| D2 | Aktivitäten importieren | Daten & Einstellungen | FIT-Dateien einlesen und den Eingang prüfen. |
| D3 | Profil | Daten & Einstellungen | Alter, Gewicht, Größe. |
| D4 | Version und Updates | Daten & Einstellungen | Version, Änderungsliste und Suche nach einer neueren Fassung (nur auf Klick). |
| D5 | Gesundheitsdaten importieren | Daten & Einstellungen, Erfassen | Schlaf, HRV und Ruhepuls der Uhr übernehmen; Stand des letzten Abgleichs. Kacheln: Letzter COROS-Abgleich. |
| D6 | Trainingszonen | Daten & Einstellungen | Herzfrequenz- und Pace-Zonen mit Modell und Quellen. |
| D7 | Sprache | Daten & Einstellungen | Deutsch oder Englisch. |
| D8 | Ansichtsgröße | Daten & Einstellungen | Klein, Normal oder Groß, je Gerät. |
| D9 | Ausrüstung: Laufschuhe | Daten & Einstellungen | Schuhe mit Kilometerstand und Grenze. |
| D10 | Porträt | Daten & Einstellungen | Bild für das Profil. |
| D11 | Tages-Check-in | Erfassen, Daten & Einstellungen | Befinden, Schlaf, HRV, Ruhepuls und Gewicht des Tages eintragen. Kacheln: Check-in heute, Check-ins. |
| D12 | Einheit manuell erfassen | Erfassen | Einheit ohne Uhr-Datei von Hand eintragen. |
| D13 | Hinweise zu Drittanbietern | Daten & Einstellungen | Lizenzen fremder Bestandteile. |
| D14 | Kennungen der Karten | Daten & Einstellungen | Diese Übersicht: alle Kennungen mit Name, Seite und Erklärung. |
| D15 | Offene Entwürfe | Erfassen | Noch nicht gespeicherte Tage im Tagesprotokoll und in der Körperkarte. Kacheln: Offene Entwürfe. |

### E – Experimentell (Testphase)

| Kennung | Name | Seite(n) | Kurzbeschreibung |
|---|---|---|---|
| E1 | Zipperlein-Tracker | Experimentell | Beschwerden je Körperstelle im Verlauf, neben deinen Lauf-km. |
| E2 | Tagesprotokoll | Experimentell, Erfassen | Was am Abend die Erholung am nächsten Morgen verschlechtert; Eingabe unter Erfassen. |
| E3 | Einschlafzeit | Experimentell | Wann du einschläfst und was die Zeit verschiebt. |
| E4 | HF-Drift | Experimentell | Wie stabil die aerobe Grundlage auf langen Läufen ist. |
| E5 | Schwankung der HRV | Experimentell | Ob die Erholung kippt: 7-Tage-Mittel und Schwankung der HRV. |
| E6 | Monotonie und Strain | Experimentell, Belastung | Ob das Training zu eintönig ist (nach Foster). Kacheln: Monotonie (7 Tage). |
| E7 | Leistungsdaten von COROS | Experimentell | Was die Uhr schätzt, im Vergleich zur Prognose des Dashboards. |
| E8 | Verpflegungs-Log | Experimentell | Kohlenhydrate pro Stunde auf langen Läufen. |
| E9 | Muskel-Heatmap | Experimentell | Welche Muskelgruppen zu kurz oder zu viel kommen. |
| E10 | Körperkarte: Befinden | Experimentell | Ob Beschwerden harmlos sind oder ein Warnsignal; Eingabe in G3. |
| E11 | Wetter | Experimentell | Was Hitze und Schwüle an Puls kosten, und das Wetter am Renntag. |
| E12 | Wettkampf-Strecken | Experimentell | Strecke, Höhenprofil, Wetter und Pacing je Wettkampf. |
| E13 | Alltagsbewegung | Experimentell | Schritte abseits des Trainings und der Folgetag. |
| E14 | Form-Kurve | Experimentell | Fitness, Ermüdung und Form bis zu den Wettkämpfen. |

## Technik

- **Einzige Quelle:** `MODULES` in `index.html` (zwischen `/*@@MODULES_BEGIN@@*/` und `END`): `{id, thema, name:{de,en}, seiten:[…], kurz:{de,en}, zt?, frueher?}`. `MOD_THEMES` = Themennamen, `TILE_MOD` = Titel einer Kachel → Kennung. Namen und Erklärungen stehen dort schon in Deutsch und Englisch; die App wählt selbst.
- **Zuordnung im Markup:** `data-mod="L2"` an der Karte (`.card`, `.bt`, `details.more`, `.tile`). Ein Sammel-Abschnitt mit mehreren Karten trägt alle Kennungen (`data-mod="D1 D7 D8"`) und zeigt sie in seiner Kopfzeile. `data-modt="P9"` an einem Behälter gibt allen Karten darin diese Kennung (Ziele-Reiter, Wettkampf-Kacheln).
- **Chip:** `modApply()` setzt `<span class="mchip" data-t="L" data-mchip="L2">` in die Kopfzeile (`modHead()`); ein `MutationObserver` auf `main` zieht ihn nach jedem Neuzeichnen nach. Farben `--mc-<thema>-bg/-fg` (hell und dunkel, Kontrast ≥ 4,5). Tooltip = Kennung · Thema · Name – Erklärung; ein Klick oder Tipp zeigt denselben Text als Meldung.
- **Sprung:** `modGo('L2')` wechselt zur ersten Seite aus `seiten`, klappt auf, scrollt hin und hebt die Karte kurz hervor (`.mhit`). Strg+K findet Kennung und Name (Gruppe „Kennungen“; E-Karten wie bisher unter „Experimentell“).
- **Übersicht:** Daten → „Kennungen der Karten“ (`#dMods`, `renderMods()`, selbst D14), auch über die Befehlspalette.
- **Prüfung nach einer neuen Karte:** Jede Karte trägt genau eine Kennung, jede Kennung aus `MODULES` steht auf jeder ihrer Seiten, der Sprung mit Strg+K trifft, und kein Chip überlappt (Handy und Desktop, hell und dunkel, drei Ansichtsgrößen).

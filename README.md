<p align="center">
  <img src="assets/logo.svg" width="72" alt="SportCoach-Logo">
</p>

<h1 align="center">SportCoach – öffentliche Vorschau</h1>

<p align="center">
  <b>Deutsch</b> · <a href="README.en.md">English</a>
</p>

<p align="center">
  Ein persönliches Lauf-Cockpit, das Training, Erholung und Befinden zusammenführt
  und dir jeden Tag sagt, ob heute Training dran ist.<br>
  <strong><a href="https://ledbrainiac.github.io/SportCoach_Public/">Im Browser ausprobieren</a></strong>
  · <a href="mailto:brams@posteo.de?subject=SportCoach%20Feedback">Feedback per E-Mail</a>
  · <a href="https://github.com/ledbrainiac/SportCoach_Public/issues/new?template=feedback.yml">Feedback auf GitHub</a>
</p>

<p align="center">
  <img src="docs/bilder/rundgang.gif" width="860" alt="Rundgang: Heute, Erholung, Laufen, Belastung">
</p>

---

## Was ist das?

Ein früher Stand von SportCoach zum Ausprobieren. Die App startet mit Beispieldaten,
damit du sofort sehen kannst, wie sie funktioniert. Mit **„Demo entfernen“** beginnst du
mit deinen eigenen Daten:

- **FIT-Dateien deiner Uhr laden:** unter *Daten & Einstellungen → Importe → FIT-Dateien wählen*.
  Mehrfachauswahl ist möglich, Duplikate werden erkannt.
- **Werte von Hand eintragen:** Check-in am Morgen, Tagesprotokoll, Körperkarte, Einheiten.

**Die App gibt es auf Deutsch und Englisch.** Sie richtet sich nach der Sprache deines
Browsers; umstellen kannst du unter *Daten & Einstellungen*.

Die Vorschau ist eine einzelne HTML-Datei. Du kannst sie auch herunterladen und lokal
öffnen. Am Rechner läuft sie am besten in Chrome oder Edge: Nur dort kannst du einen
Datenordner verbinden, in dem die App deine Daten als Datei speichert. In Firefox und Safari
und auf [iPad und iPhone](#ipad-und-iphone) bleiben die Daten im Browser-Speicher, die
Sicherung ist dann der JSON-Export.

## Einblicke

### Kann ich heute trainieren?

Die Startseite fasst Belastung, HRV, Ruhepuls und Befinden zu einer Tagesbereitschaft
zusammen, zeigt die Belastungsquote und die nächsten sieben Tage.

<img src="docs/bilder/heute.png" alt="Seite Heute mit Tagesbereitschaft, Belastungsquote und Wochenübersicht">

### Erholung auf einer Zeitachse

HRV, Ruhepuls, Schlaf und Befinden liegen übereinander. Fährst du über ein Diagramm,
folgt der Cursor in allen anderen mit, so siehst du Zusammenhänge sofort.

<img src="docs/bilder/erholung.png" alt="Seite Erholung mit Kennzahlen und Verläufen">

<p align="center">
  <img src="docs/bilder/diagramm-cursor.gif" width="860" alt="Animierter Cursor über dem Ruhepuls-Diagramm mit Tageswerten">
</p>

### Laufen und Belastung

<table>
  <tr>
    <td><img src="docs/bilder/laufen.png" alt="Seite Laufen mit Wochenumfang, Tempo und Prognose"></td>
    <td><img src="docs/bilder/belastung.png" alt="Seite Belastung mit Trainingslast pro Tag und Belastungsquote"></td>
  </tr>
  <tr>
    <td align="center"><sub><b>Laufen:</b> Umfang gegenüber dem Plan, Tempo bei gleicher Herzfrequenz, Prognose</sub></td>
    <td align="center"><sub><b>Belastung:</b> Last pro Tag, akute und chronische Last, Monotonie</sub></td>
  </tr>
</table>

### Trainingsübersicht

<table>
  <tr>
    <td><img src="docs/bilder/einheiten.png" alt="Liste der letzten Läufe"></td>
    <td><img src="docs/bilder/training.png" alt="Trainingszeit pro Woche nach Art"></td>
  </tr>
  <tr>
    <td align="center"><sub><b>Einheiten:</b> alle Läufe mit Distanz, Pace, Herzfrequenz und RPE</sub></td>
    <td align="center"><sub><b>Kraft & Training:</b> Trainingszeit pro Woche nach Art</sub></td>
  </tr>
  <tr>
    <td><img src="docs/bilder/kalender.png" alt="Monatskalender mit Plan und Einheiten"></td>
    <td><img src="docs/bilder/rekorde.png" alt="Bestzeiten und Ranglisten"></td>
  </tr>
  <tr>
    <td align="center"><sub><b>Kalender:</b> Plan, Termine und erledigte Einheiten im Monat</sub></td>
    <td align="center"><sub><b>Rekorde:</b> Bestzeiten und Top 10 je Kennzahl</sub></td>
  </tr>
</table>

### Experimentelle Auswertungen

Neue Ideen zum Ausprobieren, zum Beispiel HF-Drift, HRV-Schwankung, Monotonie und Strain,
Einschlafzeit, Verpflegungs-Log, eine Körperkarte für Beschwerden und die **Form-Kurve (E14)**:
Fitness, Ermüdung und Form, im Verlauf oder vorausgerechnet aus dem aktiven Plan bis zum
gewählten Wettkampf.

<img src="docs/bilder/experimentell.png" alt="Übersicht der experimentellen Auswertungen">

### Dunkel oder hell

<p align="center">
  <img src="docs/bilder/hell-dunkel.gif" width="860" alt="Wechsel zwischen dunkler und heller Darstellung">
</p>

### Am Handy und in drei Größen

Auf schmalen Bildschirmen bleibt die Leiste mit den Symbolen links stehen und scrollt in
sich; langes Drücken zeigt den Namen eines Eintrags, das Symbol mit dem Rahmen unten blendet
die Leiste mit Beschriftung ein. Die Seite selbst scrollt nur nach unten, breite Tabellen
und die Wochenleiste wischst du seitlich. Die **Ansichtsgröße** (Klein, Normal, Groß)
schaltest du mit dem Symbol „A A“ unten in der Leiste, unter *Daten & Einstellungen* oder
in der Befehlspalette um. Die Wahl gilt nur für das jeweilige Gerät und wird im Browser
gemerkt; der Zoom mit zwei Fingern geht zusätzlich.

### Kennungen der Karten

Jede Karte trägt oben eine kurze feste Kennung nach ihrem Thema, zum Beispiel **L2** für die
Belastungsquote oder **R1** für die HRV (L Last, R Regeneration, F Form & Leistung,
G Gesundheit, P Planung, D Daten; E1–E14 sind Karten in der Testphase). Dieselbe Sache hat
auf jeder Seite dieselbe Kennung. Strg+K und die Kennung springt zur Karte; die ganze Liste
steht unter *Daten & Einstellungen → Kennungen der Karten* und in
[docs/kennungen.md](docs/kennungen.md).

<sub>Alle Bilder zeigen die eingebauten Beispieldaten.</sub>

## iPad und iPhone

SportCoach läuft auch auf iPad und iPhone, am besten als App auf dem Home-Bildschirm:

1. Den Link **<https://ledbrainiac.github.io/SportCoach_Public/>** in **Safari** öffnen.
2. Auf das Teilen-Symbol tippen und **„Zum Home-Bildschirm“** wählen.
3. SportCoach über das neue Symbol starten. Die App öffnet sich dann ohne Adressleiste.

Was dort anders ist:

- **Kein Datenordner.** iPadOS und iOS geben Webseiten keinen Zugriff auf einen Ordner; das gilt
  auch für Chrome und Edge, die dort dieselbe Technik wie Safari nutzen. Deine Daten liegen im
  Speicher des Browsers bzw. der App auf dem Home-Bildschirm.
- **Die 7-Tage-Regel von Safari.** Safari darf die Daten einer Website löschen, wenn du sie
  7 Tage lang nicht öffnest. Für eine App auf dem Home-Bildschirm gilt das nicht. Deshalb zeigt
  SportCoach in Safari einmal einen Hinweis dazu.
- **Die App auf dem Home-Bildschirm beginnt mit eigenem Speicher.** Was du vorher in Safari
  eingetragen hast, nimmst du mit *JSON exportieren* oder *Verschlüsselt exportieren* dort und *Importieren* in der App mit.
- **Sicherung über den JSON-Export.** Unter *Daten & Einstellungen → Speicher und Sicherheit* steht, ob der
  Speicher als dauerhaft gilt und wann du zuletzt exportiert hast. Ist der letzte Export älter als
  7 Tage, erinnert dich die App auf der Seite *Heute*; „Jetzt sichern“ öffnet das Teilen-Menü, dort
  „In Dateien sichern“ wählen. „Später erinnern“ blendet den Hinweis für 3 Tage aus.
- **FIT-Dateien über die Dateien-App.** Lege die Dateien deiner Uhr in der Dateien-App ab (zum
  Beispiel in iCloud Drive oder „Auf meinem iPad“) und wähle sie unter *Importe → FIT-Dateien wählen*.
- **Updates:** Die App lädt beim Start die aktuelle Fassung von GitHub Pages. „Nach Update suchen“
  funktioniert wie am Rechner. Ohne Netz startet die App nicht, denn sie speichert sich nicht
  selbst auf dem Gerät.

Alles Weitere, also Karten, Kalender und Sprache, funktioniert wie am Rechner.

## Verschlüsselung

Unter *Daten & Einstellungen → Speicher und Sicherheit* kannst du deine Daten mit einer
Passphrase verschlüsseln. SportCoach fragt einmal danach, sobald du die Demo-Daten entfernst
oder den ersten eigenen Eintrag speicherst; später lässt es sich dort jederzeit ändern.

- **Was geschützt ist:** Eingeschaltet liegt im Browser-Speicher nur noch die verschlüsselte
  Form deiner Daten, auch die Entwürfe von Tagesprotokoll und Körperkarte. Beim Öffnen und nach
  15 Minuten ohne Eingabe fragt die App nach der Passphrase; „Jetzt sperren“ geht auch von Hand.
- **Die Passphrase:** Am sichersten sind 5–6 zufällige Wörter, „Vorschlag erzeugen“ würfelt sie
  aus. Sie wird nirgends gespeichert. **Vergisst du sie, kann niemand die Daten
  wiederherstellen**, auch wir nicht. Notiere sie also.
- **Sicherung:** *Verschlüsselt exportieren* schreibt eine Datei `sportcoach-JJJJ-MM-TT.scx`.
  *Importieren* nimmt `.scx` und das bisherige JSON und fragt, ob die Daten auf dem Gerät ersetzt
  oder zusammengeführt werden. So ziehst du auch vom Rechner aufs iPad um.
- **Ausschalten** geht nur mit der Passphrase.
- **Am Rechner mit verbundenem Datenordner** bleibt die Datei im Ordner lesbar; der Schalter
  schützt dort den Browser-Speicher, die Entwürfe und die Exporte. Ohne Datenordner, also auch
  auf iPad und iPhone, gilt er für alle Daten.
- **Technik:** AES-256-GCM, der Schlüssel entsteht mit PBKDF2-SHA256 (1 000 000 Durchläufe) aus
  der Passphrase und liegt nur im Arbeitsspeicher. Alles läuft im Browser (WebCrypto), ohne
  fremde Bibliothek und ohne Netz. Das Dateiformat steht in
  [docs/export-format.md](docs/export-format.md). Eine strenge Content-Security-Policy erlaubt
  der Seite keine fremden Skripte und Netzverbindungen nur zu den zwei unten genannten Zielen
  (Karten, Versionsdatei).
- **Grenzen:** Der Browser bietet die Verschlüsselung nur über `https://` oder `localhost` an.
  Fehlt sie (Seite über `http://` im Netzwerk geöffnet), ist der Schalter gesperrt und sagt das;
  es wird nie still unverschlüsselt weitergearbeitet. Solange die App entsperrt ist, liegen die
  Daten im Arbeitsspeicher des Browsers. CSV- und Kalender-Exporte sind unverschlüsselt.

## Datenschutz

Deine Einträge bleiben in deinem Browser, auf Wunsch in einem Ordner auf deinem Rechner.
Auch die Sicherungs-Erinnerung und die Anzeige „Speicher dauerhaft“ arbeiten nur auf deinem Gerät.
Es gibt kein Konto und kein Tracking, und von selbst wird nichts davon hochgeladen. Mit dem
Netz hat die Vorschau nur hier zu tun:

- **Die Seite selbst** liefert GitHub Pages aus, wenn du sie online öffnest.
- **Karten:** Öffnest du eine Einheit mit GPS-Strecke, lädt dein Browser die Kartenbilder
  (Kacheln) von `sgx.geodatenzentrum.de` (Bundesamt für Kartographie und Geodäsie). Die
  Anfragen enthalten Kartenart, Zoomstufe und Kachelnummern, also den ungefähren Ort der
  Strecke; der Server sieht dabei wie bei jedem Abruf auch deine IP-Adresse. Die Strecke
  selbst und deine Trainings- und Gesundheitsdaten werden nicht gesendet. Mit „Keine Karte“
  über der Strecke schaltest du das ab; die Wahl wird im Browser gemerkt. Beim ersten
  Öffnen ist die Karte an.
- **Google Kalender, nur auf Klick:** Der Knopf „Google Kalender“ bei einem Event öffnet
  `calendar.google.com` und übergibt dabei Titel, Datum und Uhrzeit, Art, Distanz, Ziel,
  Notiz und Ort dieses Events. Ohne Klick wird nichts übergeben. Mit „.ics“ bekommst du
  stattdessen eine Datei, ohne dass Daten an Google gehen.
- **Nach Update suchen, nur auf Klick:** Der Knopf unter *Daten & Einstellungen → Version und
  Updates* lädt die kleine Datei `version.json` von `raw.githubusercontent.com` (GitHub), ohne
  Daten, Kennungen oder Cookies. „Neue Fassung herunterladen“ holt dort die neue `index.html`.
  Von selbst fragt die App nie nach Updates.
- **Feedback, nur auf Klick:** Die Links öffnen GitHub oder dein E-Mail-Programm und
  übergeben keine Einträge.

## Updates

Unter *Daten & Einstellungen → Version und Updates* siehst du deine Version
(Format `JJJJ.MM.TT.n`) und die Änderungsliste. **„Nach Update suchen“** fragt GitHub, aber nur,
wenn du klickst. Gibt es eine neuere Fassung, zeigt die App, was neu ist:

- **Online-Fassung** (GitHub Pages): Seite neu laden, notfalls mit Strg+F5.
- **Heruntergeladene Datei:** erst „Daten sichern (JSON exportieren)“, dann „Neue Fassung
  herunterladen“ und die alte HTML-Datei durch die neue ersetzen. Deine Daten bleiben erhalten,
  denn sie liegen im Browser-Speicher bzw. im Datenordner, nicht in der HTML-Datei. Öffne die
  neue Datei im selben Browser.

Für Beitragende: `version.json` muss zu `APP_VERSION` und `CHANGES` in `index.html` passen.
`python3 werkzeuge/version_pruefen.py` prüft das (läuft auch bei jedem Pull Request),
`--schreiben` erzeugt `version.json` neu.

## Feedback

Mich interessiert vor allem:

- Was gefällt dir, was ist unklar?
- Was fehlt dir für dein Training?
- Welche Uhr nutzt du?

Schreib mir an **[brams@posteo.de](mailto:brams@posteo.de?subject=SportCoach%20Feedback)**
oder nutze die [Feedback-Vorlage auf GitHub](https://github.com/ledbrainiac/SportCoach_Public/issues/new?template=feedback.yml).
Bitte schick keine Gesundheitsdaten mit.

## Wie es weitergeht

Aus dieser Vorschau entsteht eine neue App mit derselben Oberfläche: ein Kern in Rust,
erweiterbare Module, automatischer Abgleich mit COROS und Garmin und ein Coach, der
jede Empfehlung begründet. Zuerst für Linux und Windows, später für macOS, iOS und Android.

## Hinweis

SportCoach gibt Trainingsempfehlungen und stellt keine Diagnosen. Bei Beschwerden
wie Brustschmerz, Atemnot oder Fieber gehört die Entscheidung zu einer Ärztin oder
einem Arzt.

© 2026 ledbrainiac. Alle Rechte vorbehalten. Ansehen und Ausprobieren ausdrücklich erwünscht.

Die Formen der Körperfigur stammen aus MuscleMap (MIT-Lizenz): [LICENSE-MuscleMap.txt](LICENSE-MuscleMap.txt).

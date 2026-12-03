<p align="center">
  <img src="assets/logo.svg" width="72" alt="SportCoach logo">
</p>

<h1 align="center">SportCoach – public preview</h1>

<p align="center">
  <a href="README.md">Deutsch</a> · <b>English</b>
</p>

<p align="center">
  A personal running cockpit that brings together training, recovery and wellbeing
  and tells you every day whether today is a training day.<br>
  <strong><a href="https://ledbrainiac.github.io/SportCoach_Public/">Try it in your browser</a></strong>
  · <a href="mailto:brams@posteo.de?subject=SportCoach%20Feedback">Feedback by email</a>
  · <a href="https://github.com/ledbrainiac/SportCoach_Public/issues/new?template=feedback.yml">Feedback on GitHub</a>
</p>

<p align="center">
  <img src="docs/bilder/en/tour.gif" width="860" alt="Tour: Today, Recovery, Running, Load">
</p>

---

## What is this?

An early version of SportCoach to try out. The app starts with sample data so you can
see right away how it works. Click **“Remove demo”** to start with your own data:

- **Load FIT files from your watch:** under *Data & settings → Imports → Choose FIT files*.
  You can select several files at once; duplicates are detected.
- **Enter values by hand:** morning check-in, daily log, body map, sessions.

**The app is available in English and German.** It follows your browser language;
you can switch under *Data & settings*.

The preview is a single HTML file. You can also download it and open it locally.
On a computer it works best in Chrome or Edge: only there can you connect a data folder in
which the app stores your data as a file. In Firefox and Safari and on
[iPad and iPhone](#ipad-and-iphone) the data stays in the browser storage, and the JSON export
is your backup.

## A look inside

### Can I train today?

The home page combines load, HRV, resting heart rate and wellbeing into a readiness
score for the day, and shows your load ratio and the next seven days.

<img src="docs/bilder/en/today.png" alt="Today page with readiness, load ratio and week overview">

### Recovery on one timeline

HRV, resting heart rate, sleep and wellbeing are stacked on one time axis. Hover over
one chart and the cursor follows in all the others, so connections jump out.

<img src="docs/bilder/en/recovery.png" alt="Recovery page with metrics and trends">

<p align="center">
  <img src="docs/bilder/en/chart-cursor.gif" width="860" alt="Animated cursor moving over the resting heart rate chart with daily values">
</p>

### Running and load

<table>
  <tr>
    <td><img src="docs/bilder/en/running.png" alt="Running page with weekly volume, pace and prediction"></td>
    <td><img src="docs/bilder/en/load.png" alt="Load page with daily training load and load ratio"></td>
  </tr>
  <tr>
    <td align="center"><sub><b>Running:</b> volume against the plan, pace at the same heart rate, race prediction</sub></td>
    <td align="center"><sub><b>Load:</b> daily load, acute and chronic load, monotony</sub></td>
  </tr>
</table>

### Training overview

<table>
  <tr>
    <td><img src="docs/bilder/en/sessions.png" alt="List of recent runs"></td>
    <td><img src="docs/bilder/en/training.png" alt="Training time per week by type"></td>
  </tr>
  <tr>
    <td align="center"><sub><b>Sessions:</b> every run with distance, pace, heart rate and RPE</sub></td>
    <td align="center"><sub><b>Strength & training:</b> training time per week by type</sub></td>
  </tr>
  <tr>
    <td><img src="docs/bilder/en/calendar.png" alt="Monthly calendar with plan and sessions"></td>
    <td><img src="docs/bilder/en/records.png" alt="Personal bests and rankings"></td>
  </tr>
  <tr>
    <td align="center"><sub><b>Calendar:</b> plan, events and completed sessions for the month</sub></td>
    <td align="center"><sub><b>Records:</b> personal bests and top 10 per metric</sub></td>
  </tr>
</table>

### Experimental analyses

New ideas to try, such as heart rate drift, HRV variability, monotony and strain,
time to fall asleep, a fuelling log, a body map for aches and pains and the **form curve (E14)**:
fitness, fatigue and form, as history or projected from the active plan up to the chosen race.

<img src="docs/bilder/en/experimental.png" alt="Overview of experimental analyses">

### Dark or light

<p align="center">
  <img src="docs/bilder/en/dark-light.gif" width="860" alt="Switching between dark and light mode">
</p>

### On a phone and in three sizes

On narrow screens the icon sidebar stays on the left and scrolls by itself; a long press
shows an entry's name, and the framed icon at the bottom slides the sidebar in with labels.
The page itself only scrolls down; wide tables and the week strip are swiped sideways. The
**view size** (Small, Normal, Large) is switched with the “A A” icon at the bottom of the
sidebar, under *Data & settings* or in the command palette. The choice applies to that
device only and is remembered in the browser; two-finger zoom still works as well.

### Card IDs

Every card carries a short fixed ID by topic in its header, for example **L2** for the load
ratio or **R1** for HRV (L load, R recovery, F form & performance, G health, P planning,
D data; E1–E14 are cards in the test phase). The same thing has the same ID on every page.
Ctrl+K plus the ID jumps to the card; the full list is under *Data & settings → Card IDs*
and in [docs/kennungen.md](docs/kennungen.md) (German).

<sub>All images show the built-in sample data.</sub>

## iPad and iPhone

SportCoach also runs on iPad and iPhone, best as an app on the Home Screen:

1. Open **<https://ledbrainiac.github.io/SportCoach_Public/>** in **Safari**.
2. Tap the Share icon and choose **“Add to Home Screen”**.
3. Start SportCoach from the new icon. The app then opens without the address bar.

What is different there:

- **No data folder.** iPadOS and iOS do not give web pages access to a folder; this also applies
  to Chrome and Edge, which use the same engine as Safari there. Your data lives in the storage
  of the browser or of the Home Screen app.
- **Safari’s 7-day rule.** Safari may delete a website’s data if you do not open it for 7 days.
  This does not apply to an app on the Home Screen. That is why SportCoach shows a note about it
  once in Safari.
- **The Home Screen app starts with its own storage.** Take along what you entered in Safari
  before with *Export JSON* or *Export encrypted* there and *Import* in the app.
- **Backup via JSON export.** *Data & settings → Storage and security* shows whether the storage counts
  as persistent and when you last exported. If the last export is older than 7 days, the app
  reminds you on the *Today* page; “Back up now” opens the share sheet, choose “Save to Files”
  there. “Remind me later” hides the note for 3 days.
- **FIT files via the Files app.** Put your watch’s files into the Files app (for example iCloud
  Drive or “On My iPad”) and pick them under *Imports → Choose FIT files*.
- **Updates:** On start the app loads the current version from GitHub Pages. “Check for updates”
  works as on a computer. Without a network connection the app does not start, because it does
  not store itself on the device.

Everything else, such as maps, calendar and language, works as on a computer.

## Encryption

Under *Data & settings → Storage and security* you can encrypt your data with a passphrase.
SportCoach asks once, as soon as you remove the demo data or save your first own entry; you can
change it there at any time later.

- **What is protected:** when switched on, the browser storage holds only the encrypted form of
  your data, including the drafts of the day log and the body map. On opening and after
  15 minutes without input the app asks for the passphrase; “Lock now” does it by hand.
- **The passphrase:** 5–6 random words are the safest choice, “Generate a suggestion” draws
  them for you. It is not stored anywhere. **If you forget it, nobody can restore the data**,
  not even we can. So write it down.
- **Backup:** *Export encrypted* writes a file `sportcoach-YYYY-MM-DD.scx`. *Import* takes
  `.scx` and the previous JSON and asks whether the data on the device is replaced or merged.
  This is also how you move from a computer to an iPad.
- **Switching off** requires the passphrase.
- **On a computer with a connected data folder** the file in the folder stays readable; there
  the switch protects the browser storage, the drafts and the exports. Without a data folder,
  so also on iPad and iPhone, it applies to all data.
- **Under the hood:** AES-256-GCM; the key is derived from the passphrase with PBKDF2-SHA256
  (1,000,000 iterations) and exists only in memory. Everything runs in the browser (WebCrypto),
  without third-party libraries and without the network. The file format is described in
  [docs/export-format.md](docs/export-format.md) (German). A strict Content Security Policy
  allows the page no external scripts and network connections only to the two destinations
  named below (maps, version file).
- **Limits:** the browser offers encryption only over `https://` or `localhost`. Where it is
  missing (page opened over `http://` in a network), the switch is disabled and says so; the
  app never silently continues unencrypted. While the app is unlocked, the data is in the
  browser's memory. CSV and calendar exports are not encrypted.

## Privacy

Your entries stay in your browser, and optionally in a folder on your computer. The backup
reminder and the “persistent storage” status also work on your device only. There is
no account and no tracking, and none of it is uploaded on its own. The preview uses the
network only here:

- **The page itself** is served by GitHub Pages when you open it online.
- **Maps:** when you open a session with a GPS route, your browser loads the map images
  (tiles) from `sgx.geodatenzentrum.de` (German Federal Agency for Cartography and
  Geodesy). The requests contain the map type, zoom level and tile numbers, i.e. the
  approximate location of the route; as with any request, the server also sees your IP
  address. The route itself and your training and health data are not sent. “No map”
  above the route turns this off; the choice is remembered in your browser. The map is
  on the first time you open a route.
- **Google Calendar, only on click:** the “Google Calendar” button on an event opens
  `calendar.google.com` and passes on that event's title, date and time, type, distance,
  goal, note and location. Nothing is passed on without a click. With “.ics” you get a
  file instead, and no data goes to Google.
- **Check for updates, only on click:** the button under *Data & settings → Version and
  updates* loads the small file `version.json` from `raw.githubusercontent.com` (GitHub),
  without any data, identifiers or cookies. “Download new edition” fetches the new `index.html`
  from there. The app never checks for updates on its own.
- **Feedback, only on click:** the links open GitHub or your email program and pass on
  none of your entries.

## Updates

Under *Data & settings → Version and updates* you see your version (format `YYYY.MM.DD.n`)
and the change list. **“Check for updates”** asks GitHub, but only when you click. If there is
a newer edition, the app shows what is new:

- **Online edition** (GitHub Pages): reload the page, if needed with Ctrl+F5.
- **Downloaded file:** first “Back up data (export JSON)”, then “Download new edition” and
  replace the old HTML file with the new one. Your data is kept, because it lives in the
  browser storage or the data folder, not in the HTML file. Open the new file in the same
  browser.

For contributors: `version.json` must match `APP_VERSION` and `CHANGES` in `index.html`.
`python3 werkzeuge/version_pruefen.py` checks this (it also runs on every pull request);
`--schreiben` regenerates `version.json`.

## Feedback

I'm especially interested in:

- What do you like, what is unclear?
- What is missing for your training?
- Which watch do you use?

Write to **[brams@posteo.de](mailto:brams@posteo.de?subject=SportCoach%20Feedback)**
or use the [feedback template on GitHub](https://github.com/ledbrainiac/SportCoach_Public/issues/new?template=feedback.yml).
Please don't send any health data.

## What's next

This preview is the basis for a new app with the same interface: a core written in
Rust, extensible modules, automatic sync with COROS and Garmin, and a coach that
explains every recommendation. Linux and Windows first, later macOS, iOS and Android.

## Disclaimer

SportCoach gives training recommendations and does not provide diagnoses. For symptoms
such as chest pain, shortness of breath or fever, please see a doctor.

© 2026 ledbrainiac. All rights reserved. Viewing and trying it out is explicitly welcome.

The shapes of the body figure come from MuscleMap (MIT License): [LICENSE-MuscleMap.txt](LICENSE-MuscleMap.txt).

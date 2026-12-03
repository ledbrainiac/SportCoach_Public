# Dateiformat SCX1 (verschlüsselter Export, Endung `.scx`)

Stand 03.12.2026, Formatversion 1. Gilt für SportCoach im Browser und für spätere Apps, die dieselben Dateien lesen sollen.
In diesem Format liegen der verschlüsselte Export und, bei eingeschalteter Verschlüsselung, die Daten im Browser-Speicher.

## Aufbau der Datei

| Bytes | Inhalt |
|---|---|
| 0–3 | Kennung `SCX1` (ASCII: `53 43 58 31`) |
| 4–7 | Länge *n* des Kopfs in Bytes, vorzeichenlos 32 Bit, **big-endian**. Erlaubt: 2 … 4096 |
| 8 … 8+*n*−1 | Kopf: ein JSON-Objekt in UTF-8 (ohne BOM) |
| 8+*n* … Ende | Nutzdaten: AES-256-GCM-Chiffrat, die letzten 16 Bytes sind der Authentifizierungs-Tag |

Die Datei ist binär (kein Text, keine Zeilenenden).

## Kopf

```json
{"format":"sportcoach-export","v":1,
 "kdf":{"name":"PBKDF2-SHA256","iter":1000000,"salt":"<16 Bytes, base64>"},
 "cipher":{"name":"AES-256-GCM","nonce":"<12 Bytes, base64>"},
 "created":"2026-12-03T07:52:10.123Z","content":"gzip+json"}
```

- `format` muss `sportcoach-export` sein, `v` muss `1` sein. Eine höhere Version wird mit eigener Meldung abgelehnt („neuere Version“).
- `kdf.name` = `PBKDF2-SHA256`, `kdf.iter` = Anzahl der Iterationen. Geschrieben wird 1 000 000. Beim Lesen sind 100 000 … 10 000 000 erlaubt (ganze Zahl), alles andere wird abgelehnt.
- `kdf.salt` = 16 zufällige Bytes, `cipher.nonce` = 12 zufällige Bytes, beide base64 (Standard-Alphabet mit `+ /` und `=`-Auffüllung).
- `cipher.name` = `AES-256-GCM`, Tag 128 Bit.
- `created` = Zeitpunkt der Verschlüsselung, ISO 8601 in UTC. Nur zur Anzeige.
- `content` = `gzip+json`.
- Reihenfolge der Schlüssel und Leerraum im Kopf sind frei: Geprüft wird nie der neu erzeugte, sondern immer der gelesene Kopf, Byte für Byte (siehe AAD). Unbekannte zusätzliche Schlüssel werden beim Lesen ignoriert.

## Schlüssel

1. Passphrase: Unicode-Normalform **NFC**, Leerraum am Anfang und Ende entfernt, dann UTF-8.
2. Schlüssel (32 Bytes) = PBKDF2 mit HMAC-SHA-256, Salt und Iterationen aus dem Kopf.

Der Schlüssel wird nie gespeichert. In der Web-App ist er ein nicht exportierbarer `CryptoKey`, der nur im Arbeitsspeicher liegt. Die Passphrase wird nirgends gespeichert und nie ausgegeben.

## Verschlüsseln

1. Klartext = JSON-Text der Nutzdaten in UTF-8 (beim Export: die ganze Datenbank wie in `sportcoach-daten.json`).
2. gzip (RFC 1952).
3. AES-256-GCM mit dem Schlüssel und der Nonce aus dem Kopf.
   **AAD = alle Bytes vor dem Chiffrat**, also Kennung, Kopflänge und Kopf (Bytes 0 … 8+*n*−1) genau so, wie sie in der Datei stehen.
4. Datei = diese Bytes + Chiffrat mit angehängtem Tag.

Regeln für Zufallswerte (aus dem Zufallsgenerator des Systems, im Browser `crypto.getRandomValues`):

- **Nonce:** bei jeder Verschlüsselung neu, auch wenn Schlüssel und Salt gleich bleiben.
- **Salt:** neu bei jeder neuen Passphrase und bei jedem Export. Der Browser-Speicher behält seinen Salt, solange die Passphrase gleich bleibt (der Schlüssel aus dem Entsperren wird weiterverwendet, sonst müsste die Passphrase gespeichert werden).

## Entschlüsseln und Ablehnen

1. Kennung, Kopflänge und Kopf prüfen (siehe oben). Die Datei muss mindestens 8 + *n* + 16 Bytes haben.
2. Schlüssel ableiten, AES-GCM mit der AAD entschlüsseln, gzip entpacken, JSON lesen.

| Fall | Ergebnis |
|---|---|
| Kennung fehlt, Kopflänge unsinnig, Kopf kein JSON, falsche Namen, Salt/Nonce in falscher Länge, Iterationen außerhalb der Grenzen | abgelehnt: „keine gültige SportCoach-Datei oder beschädigt“ |
| `v` ≠ 1 | abgelehnt: „aus einer neueren Version“ |
| falsche Passphrase, veränderter Kopf, verändertes oder abgeschnittenes Chiffrat | abgelehnt: „Passphrase falsch oder Datei beschädigt oder verändert“. AES-GCM kann diese Fälle nicht unterscheiden, die Meldung nennt deshalb alle. |

In jedem dieser Fälle bleiben die vorhandenen Daten unberührt, es wird nichts teilweise geladen.

## Nutzdaten

- **Export:** das JSON-Objekt der Datenbank (`profile`, `checkins`, `sessions`, `events`, …), dasselbe wie im unverschlüsselten JSON-Export. Eine `.scx`-Datei ist damit ein vollständiger Ersatz für den JSON-Export.
- **Browser-Speicher** (nur Web-App, `localStorage`, jeweils die ganze SCX1-Datei als base64):
  - `sportcoach-cache-scx`: die Datenbank ohne Verlaufsdaten (`trace`, `route`), wie der bisherige Browser-Cache.
  - `sportcoach-entwuerfe-scx`: `{"eve":{…},"body":{…}}`, die ungespeicherten Entwürfe von Tagesprotokoll und Körperkarte.
  - `sportcoach-verschluesselung`: Einstellungen ohne Geheimnis, `{"on":true,"asked":true,"autoLock":true,"since":"2026-12-03"}`.

## Gegenprobe ohne die App

Python mit `hashlib` und `cryptography`:

```python
import sys, json, struct, base64, hashlib, gzip, unicodedata
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
raw = open(sys.argv[1], 'rb').read()
assert raw[:4] == b'SCX1'
n = struct.unpack('>I', raw[4:8])[0]
head = json.loads(raw[8:8 + n])
pw = unicodedata.normalize('NFC', sys.argv[2]).strip().encode()
key = hashlib.pbkdf2_hmac('sha256', pw, base64.b64decode(head['kdf']['salt']), head['kdf']['iter'], 32)
plain = AESGCM(key).decrypt(base64.b64decode(head['cipher']['nonce']), raw[8 + n:], raw[:8 + n])
data = json.loads(gzip.decompress(plain))
```

## Grenzen (ehrlich)

- Der Schutz hängt an der Passphrase. Empfohlen sind 5–6 zufällige Wörter (der Vorschlag der App zieht 6 Wörter aus einer Liste von rund 650, das sind etwa 56 Bit). Ohne Passphrase sind die Daten verloren, es gibt keinen Zweitschlüssel.
- Die Web-App kann alte unverschlüsselte Einträge im Browser-Speicher nur überschreiben und löschen. Ob der Browser die alten Blöcke sofort von der Platte entfernt, liegt nicht in ihrer Hand.
- Solange die App entsperrt ist, liegen die Daten entschlüsselt im Arbeitsspeicher des Browsers.
- Am Rechner mit verbundenem Datenordner bleiben `sportcoach-daten.json` und `backup/` im Ordner unverschlüsselt (dort können auch andere Programme lesen). Der Schalter schützt dort den Browser-Speicher, die Entwürfe und die Exporte. Ohne Datenordner gilt er für alle Daten.
- CSV-Export, Kalender-Datei und Plan-Exporte sind von Natur aus unverschlüsselt. Vor dem CSV-Export fragt die App bei eingeschalteter Verschlüsselung nach.

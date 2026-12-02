#!/usr/bin/env python3
"""Prüft, dass version.json zu APP_VERSION und CHANGES in index.html passt.

Aufruf (im Repo-Wurzelverzeichnis):
  python3 werkzeuge/version_pruefen.py             prüfen (Rückgabe 1 bei Abweichung)
  python3 werkzeuge/version_pruefen.py --schreiben version.json aus index.html neu schreiben

Regeln: APP_VERSION = JJJJ.MM.TT.n, CHANGES neueste zuerst mit {id, v, date, de, en},
ids eindeutig und klein-mit-Bindestrich, APP_VERSION = höchste v, date passt zu v.
Nur Standardbibliothek.
"""
import json, re, sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
HTML = WURZEL / 'index.html'
JSON = WURZEL / 'version.json'
DOWNLOAD = 'https://raw.githubusercontent.com/ledbrainiac/SportCoach_Public/main/index.html'
VER = re.compile(r'^\d{4}\.\d{2}\.\d{2}\.\d+$')
FELD = re.compile(r"(\w+):'((?:[^'\\]|\\.)*)'")


def js_text(t):
    return re.sub(r'\\(.)', r'\1', t)


def aus_html():
    s = HTML.read_text(encoding='utf-8')
    ed = re.search(r"^const APP_EDITION = '([^']*)';", s, re.M)
    ver = re.search(r"^const APP_VERSION = '([^']*)';", s, re.M)
    blk = re.search(r"^const CHANGES = \[\n(.*?)\n\];", s, re.M | re.S)
    if not (ed and ver and blk):
        sys.exit('APP_EDITION, APP_VERSION oder CHANGES in index.html nicht gefunden')
    changes = []
    for zeile in blk.group(1).splitlines():
        zeile = zeile.strip()
        if not zeile:
            continue
        f = {k: js_text(v) for k, v in FELD.findall(zeile)}
        changes.append({k: f.get(k) for k in ('id', 'v', 'date', 'de', 'en')})
    return ed.group(1), ver.group(1), changes


def schluessel(v):
    return tuple(int(x) for x in v.split('.'))


def pruefe_liste(edition, version, changes):
    fehler = []
    if edition != 'public':
        fehler.append(f'APP_EDITION ist {edition!r}, erwartet public')
    if not VER.match(version or ''):
        fehler.append(f'APP_VERSION {version!r} hat nicht das Format JJJJ.MM.TT.n')
        return fehler
    if not changes:
        fehler.append('CHANGES ist leer')
    ids = set()
    for i, c in enumerate(changes):
        wo = f'CHANGES[{i}] ({c.get("id")})'
        if any(not c.get(k) for k in ('id', 'v', 'date', 'de', 'en')):
            fehler.append(f'{wo}: Feld fehlt oder ist leer')
            continue
        if not re.match(r'^[a-z0-9]+(-[a-z0-9]+)*$', c['id']):
            fehler.append(f'{wo}: id nicht klein-mit-Bindestrich')
        if c['id'] in ids:
            fehler.append(f'{wo}: id doppelt')
        ids.add(c['id'])
        if not VER.match(c['v']):
            fehler.append(f'{wo}: v {c["v"]!r} hat nicht das Format JJJJ.MM.TT.n')
            continue
        if c['date'] != '-'.join(c['v'].split('.')[:3]):
            fehler.append(f'{wo}: date {c["date"]} passt nicht zu v {c["v"]}')
        if i and VER.match(changes[i - 1]['v'] or '') and schluessel(c['v']) > schluessel(changes[i - 1]['v']):
            fehler.append(f'{wo}: nicht neueste zuerst')
    gueltig = [c['v'] for c in changes if c.get('v') and VER.match(c['v'])]
    if gueltig and max(gueltig, key=schluessel) != version:
        fehler.append(f'APP_VERSION {version} ist nicht die höchste v in CHANGES ({max(gueltig, key=schluessel)})')
    return fehler


def soll(edition, version, changes):
    return {'edition': edition, 'version': version, 'date': '-'.join(version.split('.')[:3]),
            'download': DOWNLOAD, 'changes': changes}


def main():
    edition, version, changes = aus_html()
    fehler = pruefe_liste(edition, version, changes)
    erwartet = soll(edition, version, changes)
    if '--schreiben' in sys.argv[1:]:
        if fehler:
            print('\n'.join('FEHLER: ' + f for f in fehler))
            return 1
        JSON.write_text(json.dumps(erwartet, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print(f'version.json geschrieben: {version}, {len(changes)} Einträge')
        return 0
    try:
        ist = json.loads(JSON.read_text(encoding='utf-8'))
    except (OSError, ValueError) as e:
        fehler.append(f'version.json nicht lesbar: {e}')
        ist = None
    if ist is not None and ist != erwartet:
        for k in erwartet:
            if ist.get(k) != erwartet[k]:
                fehler.append(f'version.json: Feld {k} weicht von index.html ab')
        for k in ist:
            if k not in erwartet:
                fehler.append(f'version.json: unbekanntes Feld {k}')
        fehler.append('Abhilfe: python3 werkzeuge/version_pruefen.py --schreiben')
    if fehler:
        print('\n'.join('FEHLER: ' + f for f in fehler))
        return 1
    print(f'ok: version.json passt zu index.html ({version}, {len(changes)} Einträge)')
    return 0


if __name__ == '__main__':
    sys.exit(main())

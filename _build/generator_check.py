#!/usr/bin/env python3
"""Prueft, ob ein Generator unter _build/ noch zur lebenden Seite passt.

Laeuft den Generator in einem Wegwerf-Checkout von HEAD und vergleicht danach
den Arbeitsbaum. Schreibt der Generator etwas anderes als das, was im Repo
steht, gilt er als veraltet und darf nicht auf die Seiten losgelassen werden.

Aufruf:
    python3 _build/generator_check.py --script hub_nl.py
    python3 _build/generator_check.py --all
    python3 _build/generator_check.py --all --json
"""
import argparse, json, os, shutil, subprocess, sys, tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WT = '/tmp/generator_check_wt'

def git(*args, cwd=None):
    return subprocess.run(['git'] + list(args), cwd=cwd or REPO,
                          capture_output=True, text=True)

def worktree_neu():
    if os.path.isdir(WT):
        git('worktree', 'remove', '--force', WT)
        shutil.rmtree(WT, ignore_errors=True)
    r = git('worktree', 'add', '--detach', WT, 'HEAD')
    if r.returncode:
        sys.exit('worktree nicht angelegt: ' + r.stderr.strip())
    return WT

def zuruecksetzen(wt):
    git('checkout', '--', '.', cwd=wt)
    git('clean', '-fdq', cwd=wt)

def pruefe(wt, skript, extra=(), timeout=90):
    pfad = os.path.join(wt, '_build', skript)
    if not os.path.exists(pfad):
        return {'skript': skript, 'status': 'fehlt'}
    zuruecksetzen(wt)
    try:
        r = subprocess.run([sys.executable, pfad] + list(extra), cwd=wt,
                           capture_output=True, text=True, timeout=timeout)
        code, err = r.returncode, (r.stderr or '').strip().split('\n')[-1][:160]
    except subprocess.TimeoutExpired:
        code, err = -1, 'Zeitlimit'
    st = git('status', '--porcelain', cwd=wt)
    geaendert = [z[2:].strip().strip('"') for z in st.stdout.strip().split('\n') if z.strip()]
    if code != 0 and not geaendert:
        return {'skript': skript, 'status': 'fehler', 'meldung': err, 'code': code}
    if not geaendert:
        return {'skript': skript, 'status': 'aktuell', 'dateien': 0}
    return {'skript': skript, 'status': 'veraltet', 'dateien': len(geaendert),
            'beispiele': geaendert[:6], 'code': code, 'meldung': err}

def liste(name):
    pfad = os.path.join(REPO, '_build', name)
    if not os.path.exists(pfad):
        return set()
    return {z.strip() for z in open(pfad, encoding='utf-8')
            if z.strip() and not z.strip().startswith('#')}

def kandidaten():
    namen = []
    for f in sorted(os.listdir(os.path.join(REPO, '_build'))):
        if not f.endswith('.py') or f.startswith('_'):
            continue
        if f in ('generator_check.py', 'consistency.py', 'counts.py'):
            continue
        s = open(os.path.join(REPO, '_build', f), encoding='utf-8', errors='ignore').read()
        if '.html' in s and ('write' in s or 'open(' in s):
            namen.append(f)
    return namen

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--script')
    ap.add_argument('--all', action='store_true')
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--timeout', type=int, default=90)
    ap.add_argument('--nur-neue', action='store_true',
                    help='nur Generatoren pruefen, die nicht auf der Allowlist stehen')
    a = ap.parse_args()
    wt = worktree_neu()
    try:
        skripte = [a.script] if a.script else (kandidaten() if a.all else [])
        if a.nur_neue:
            bekannt = liste('generator_allowlist.txt')
            skripte = [s for s in skripte if s not in bekannt]
        ergebnisse = [pruefe(wt, s, timeout=a.timeout) for s in skripte]
    finally:
        git('worktree', 'remove', '--force', WT)
    bekannt = liste('generator_allowlist.txt')
    ungeprueft_liste = liste('generator_ungeprueft.txt')
    neu_veraltet = []
    for e in ergebnisse:
        if e['status'] == 'veraltet':
            e['bekannt'] = e['skript'] in bekannt
            if not e['bekannt']:
                neu_veraltet.append(e['skript'])
        elif e['status'] in ('fehler', 'fehlt'):
            e['ungeprueft'] = True
    if a.json:
        print(json.dumps(ergebnisse, ensure_ascii=False, indent=1))
    else:
        for e in ergebnisse:
            if e['status'] == 'aktuell':
                print('  aktuell     %s' % e['skript'])
            elif e['status'] == 'veraltet':
                marke = 'bekannt' if e.get('bekannt') else 'NEU VERALTET'
                print('  %-11s %-28s %3d Dateien  %s' % (marke, e['skript'], e['dateien'],
                      ', '.join(e.get('beispiele', [])[:3])))
            elif e['status'] == 'fehler':
                print('  ungeprueft  %-28s %s' % (e['skript'], e.get('meldung', '')[:80]))
            else:
                print('  %s %s' % (e['status'], e['skript']))
        n_v = sum(1 for e in ergebnisse if e['status'] == 'veraltet')
        n_a = sum(1 for e in ergebnisse if e['status'] == 'aktuell')
        n_f = sum(1 for e in ergebnisse if e['status'] in ('fehler', 'fehlt'))
        print('\nGesamt: %d geprueft, %d aktuell, %d veraltet (%d davon neu), %d ungeprueft' %
              (len(ergebnisse), n_a, n_v, len(neu_veraltet), n_f))
        if neu_veraltet:
            print('\nHALT: diese Generatoren sind veraltet und stehen nicht auf der Allowlist:')
            for s2 in neu_veraltet:
                print('  -', s2)
            print('Entweder den Generator reparieren oder ihn mit Datum und Grund in')
            print('_build/generator_allowlist.txt eintragen.')
        elif n_v:
            print('Alle veralteten Generatoren stehen auf der Allowlist, kein Halt.')
    sys.exit(1 if neu_veraltet else 0)
    for e in ergebnisse:
        if e['status'] == 'aktuell':
            print('  aktuell   %s' % e['skript'])
        elif e['status'] == 'veraltet':
            print('  VERALTET  %-28s %3d Dateien  %s' % (e['skript'], e['dateien'], ', '.join(e.get('beispiele', [])[:3])))
        elif e['status'] == 'fehler':
            print('  Fehler    %-28s %s' % (e['skript'], e.get('meldung', '')[:90]))
        else:
            print('  %s %s' % (e['status'], e['skript']))
    if a.all:
        n_v = sum(1 for e in ergebnisse if e['status'] == 'veraltet')
        n_a = sum(1 for e in ergebnisse if e['status'] == 'aktuell')
        n_f = sum(1 for e in ergebnisse if e['status'] == 'fehler')
        print('\nGesamt: %d geprueft, %d aktuell, %d veraltet, %d nicht lauffaehig' %
              (len(ergebnisse), n_a, n_v, n_f))

if __name__ == '__main__':
    main()

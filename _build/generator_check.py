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
    a = ap.parse_args()
    wt = worktree_neu()
    try:
        skripte = [a.script] if a.script else (kandidaten() if a.all else [])
        ergebnisse = [pruefe(wt, s, timeout=a.timeout) for s in skripte]
    finally:
        git('worktree', 'remove', '--force', WT)
    if a.json:
        print(json.dumps(ergebnisse, ensure_ascii=False, indent=1)); return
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

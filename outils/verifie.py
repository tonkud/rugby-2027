#!/usr/bin/env python3
"""Contrôle data.json avant l'envoi : python3 outils/verifie.py [nouveau] [ancien]
Sans « ancien », compare à la version déjà en ligne (git show HEAD:data.json). Code de sortie 1 = ne pas envoyer."""
import datetime, json, re, subprocess, sys
E, A = [], []                                  # erreurs (bloquantes), avertissements
COMPS = ('six', 'cc', 'top', 'rc', 'prepa', 'cdm')
TV = re.compile(r'(France [234]|France TV|TF1|TMC|TFX|Groupe TF1|beIN Sports( \d+)?|Canal\+( [\w+ ]+)?)[?~]?')
ent = lambda x: isinstance(x, int) and not isinstance(x, bool)
def date(x, f):
    try: return datetime.datetime.strptime(x, f)
    except (TypeError, ValueError): return None
def equipes(d): return {m.get(k) for c in d['comps'].values() for m in c['matches'].values() for k in 'ha' if m.get(k)} | {r['t'] for c in d['comps'].values() for t in c['tables'] for r in t['rows']}
def chaines(ou, l):
    if l is None: return
    if not isinstance(l, list) or not l: E.append(f'{ou} : tv doit être une liste non vide'); return
    for x in l:
        if not isinstance(x, str) or not TV.fullmatch(x): E.append(f'{ou} : chaîne inconnue {x!r}')
def controle(d, old):
    if set(d.get('comps', {})) != set(COMPS): E.append(f"compétitions : {sorted(d.get('comps', {}))}"); return
    for c, v in d['comps'].items():
        for k in ('name', 'short', 'note'):
            if not isinstance(v.get(k), str) or not v[k]: E.append(f'{c} : {k} manquant')
        if not ent(v.get('order')): E.append(f'{c} : order manquant')
        if not isinstance(v.get('matches'), dict) or not v['matches']: E.append(f'{c} : aucun match'); continue
        if not isinstance(v.get('tables'), list): E.append(f'{c} : tables manquant'); continue
        if not date(v.get('updatedAt'), '%Y-%m-%dT%H:%MZ'): E.append(f'{c} : updatedAt invalide')
        chaines(c, v.get('tv'))
        for i, m in v['matches'].items():
            o = f'{c}/{i}'
            if not re.fullmatch(r'[a-z0-9-]{2,20}', i): E.append(f'{o} : identifiant invalide')
            if not isinstance(m.get('r'), str): E.append(f'{o} : tour manquant')
            if 't' in m and not date(m['t'], '%Y-%m-%dT%H:%MZ'): E.append(f"{o} : horaire invalide {m['t']!r}")
            if 't' not in m and not date(m.get('d'), '%Y-%m-%d'): E.append(f'{o} : ni horaire ni date')
            if 'd2' in m and not date(m['d2'], '%Y-%m-%d'): E.append(f'{o} : d2 invalide')
            if not (m.get('h') and m.get('a')) and not m.get('x'): E.append(f'{o} : ni affiche ni texte')
            if ('hs' in m) != ('as' in m): E.append(f'{o} : score incomplet')
            if 'hs' in m and not all(ent(m.get(k)) and 0 <= m[k] <= 200 for k in ('hs', 'as')): E.append(f"{o} : score invalide {m.get('hs')!r} – {m.get('as')!r}")
            if 'hs' in m and (t := date(m.get('t'), '%Y-%m-%dT%H:%MZ')) and t > datetime.datetime.utcnow(): E.append(f'{o} : score avant le coup d’envoi')
            chaines(o, m.get('tv'))
        for t in v['tables']:
            if not t.get('name') or not t.get('rows'): E.append(f'{c} : tableau vide'); continue
            for r in t['rows']:
                o = f"{c}, {t['name']}, {r.get('t')}"
                if not r.get('t') or not all(ent(r.get(k)) for k in ('j', 'g', 'n', 'p', 'pf', 'pa', 'b', 'pts')): E.append(f'{o} : ligne incomplète'); continue
                if r['g'] + r['n'] + r['p'] != r['j']: E.append(f'{o} : victoires, nuls et défaites ne font pas {r["j"]} matchs')
                if r['pts'] - (4 * r['g'] + 2 * r['n'] + r['b']) not in ((0, 3) if c == 'six' else (0,)): (A if c == 'top' else E).append(f'{o} : total de points incohérent')
    b = d.get('bleus') or {}; P = b.get('players') or {}
    if not P: E.append('équipe de France : aucun joueur')
    for k, t in (b.get('teams') or {}).items():
        n = [*t.get('xv', []), *t.get('subs', [])]
        if len(t.get('xv', [])) != 15 or len(set(n)) != len(n): E.append(f'composition {k} : 15 titulaires sans doublon attendus')
        if x := [s for s in n if s not in P]: E.append(f'composition {k} : joueurs sans fiche {x}')
    s = date((d.get('status') or {}).get('checkedAt'), '%Y-%m-%dT%H:%MZ')
    if not s: E.append('status.checkedAt invalide')
    elif s > datetime.datetime.utcnow() + datetime.timedelta(minutes=10): E.append('status.checkedAt dans le futur')
    if E or not old: return
    for c, v in old['comps'].items():
        for i, m in v['matches'].items():
            n = d['comps'][c]['matches'].get(i)
            if m.get('h') and not n: E.append(f"{c}/{i} : {m['h']} – {m['a']} a disparu")
            elif 'hs' in m and 'hs' not in n: E.append(f'{c}/{i} : le score a disparu')
            elif 'hs' in m and (m['hs'], m['as']) != (n['hs'], n['as']): A.append(f"{c}/{i} : score changé, {m['hs']} – {m['as']} devient {n['hs']} – {n['as']}")
        for t, u in zip(v['tables'], d['comps'][c]['tables']):
            if len(u['rows']) != len(t['rows']): E.append(f"{c}, {t['name']} : {len(t['rows'])} lignes avant, {len(u['rows'])} maintenant")
        if len(d['comps'][c]['tables']) < len(v['tables']): E.append(f'{c} : un classement a disparu')
    if x := equipes(d) - equipes(old): E.append(f'noms d’équipes inconnus : {sorted(x)}')
    if len(P) < len(old['bleus']['players']): E.append('équipe de France : des joueurs ont disparu')
    if (d['status']['checkedAt']) < old['status']['checkedAt']: E.append('données plus anciennes que celles en ligne')
def main():
    f = sys.argv[1] if len(sys.argv) > 1 else 'data.json'
    try: d = json.load(open(f, encoding='utf-8'))
    except (OSError, ValueError) as e: print('ERREUR : fichier illisible,', e); return 1
    try: old = json.load(open(sys.argv[2], encoding='utf-8')) if len(sys.argv) > 2 else json.loads(subprocess.run(['git', 'show', 'HEAD:data.json'], capture_output=True, check=True).stdout)
    except (OSError, ValueError, subprocess.CalledProcessError): old = None; A.append('pas d’ancienne version pour comparer')
    try: controle(d, old)
    except Exception as e: E.append(f'structure inattendue : {type(e).__name__} {e}')
    for x in A: print('à vérifier :', x)
    for x in E: print('ERREUR :', x)
    print('À NE PAS ENVOYER' if E else f"OK : {sum(len(c['matches']) for c in d['comps'].values())} matchs, {len(d['bleus']['players'])} joueurs")
    return 1 if E else 0
if __name__ == '__main__': sys.exit(main())

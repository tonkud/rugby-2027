#!/usr/bin/env python3
"""Essaie des modifications sur une copie, AVANT de les écrire dans la base de la page Claude.

Depuis le clone du dépôt :  python3 outils/essai.py <export comps> <export meta> <ecritures.json>

- exports : fichiers de db_list (as_file:true) des collections comps et meta, un objet JSON par ligne.
- ecritures.json, à ranger HORS du clone : {"comps/six": {…champs à fusionner…}, "meta/bleus": {…}}
  Même règle que l'op « merge » de la base : fusion profonde, tableau remplacé en entier, {"__delete__": true} retire un champ.

Si tout est bon : code de sortie 0, et un fichier par document à côté de ecritures.json, à envoyer tel quel à la base.
Sinon : code de sortie 1, aucun fichier, rien ne doit être écrit."""
import json, os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verifie

COMPS, META = [f'comps/{c}' for c in verifie.COMPS], ['meta/bleus', 'meta/status']

def export(f):
    o = {}
    for l in open(f, encoding='utf-8'):
        try: x = json.loads(l)
        except ValueError: continue
        if isinstance(x, dict) and 'id' in x and isinstance(x.get('data'), dict): o[x['id'].split('/')[-1]] = x
    return o

def fusion(a, b):
    if b == {'__delete__': True}: return None
    if not isinstance(b, dict): return b
    r = dict(a) if isinstance(a, dict) else {}
    for k, v in b.items():
        if v == {'__delete__': True}: r.pop(k, None)
        else: r[k] = fusion(r.get(k), v)
    return r

def main():
    if len(sys.argv) != 4: print(__doc__); return 1
    fc, fm, fe = sys.argv[1:]
    try:
        docs = {**{'comps/' + k: v for k, v in export(fc).items()}, **{'meta/' + k: v for k, v in export(fm).items()}}
        ecr = json.load(open(fe, encoding='utf-8'))
    except (OSError, ValueError) as e: print('ERREUR : fichier illisible,', e, '\nRIEN À ÉCRIRE'); return 1
    dossier = os.path.dirname(os.path.abspath(fe)); nom = lambda k: os.path.join(dossier, k.replace('/', '-') + '.json')
    for k in COMPS + META:                       # pas de fichier d'un essai précédent
        if os.path.exists(nom(k)): os.remove(nom(k))
    pb = [f'{k} absent de l’export' for k in COMPS + META if k not in docs]
    if not isinstance(ecr, dict) or not ecr: pb.append('aucune écriture')
    else:
        pb += [f'document inconnu : {k}' for k in ecr if k not in COMPS + META]
        pb += [f'{k} : objet attendu' for k, v in ecr.items() if not isinstance(v, dict) or v == {'__delete__': True}]
        pb += [f'{k} : h2h ne se modifie pas' for k, v in ecr.items() if isinstance(v, dict) and 'h2h' in v]
    if pb: print(*('ERREUR : ' + x for x in pb), 'RIEN À ÉCRIRE', sep='\n'); return 1
    new = {k: fusion(docs[k]['data'], ecr[k]) if k in ecr else docs[k]['data'] for k in COMPS + META}
    d = {'comps': {k[6:]: new[k] for k in COMPS}, 'bleus': new['meta/bleus'], 'status': new['meta/status']}
    with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False, encoding='utf-8') as t: json.dump(d, t, ensure_ascii=False)
    sys.argv = ['verifie.py', t.name]
    try: mal = verifie.main()
    finally: os.remove(t.name)
    if mal: print('RIEN À ÉCRIRE : corrige ecritures.json, puis relance cet essai'); return 1
    print('ÉCRITURES ACCEPTÉES, à envoyer avec op « merge » :')
    for k, v in ecr.items():
        json.dump(v, open(nom(k), 'w', encoding='utf-8'), ensure_ascii=False)
        print(f"- {k} | ifVersion {docs[k].get('version')} | {nom(k)}")
    return 0

if __name__ == '__main__': sys.exit(main())

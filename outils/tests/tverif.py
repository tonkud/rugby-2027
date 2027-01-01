import json,copy,subprocess
D=json.load(open('site/data.json'))
def t(n,f,raw=None):
    d=copy.deepcopy(D); f(d); open('/tmp/n.json','w').write(raw or json.dumps(d)); r=subprocess.run(['python3','-W','ignore','outils/verifie.py','/tmp/n.json','site/data.json'],capture_output=True,text=True); print(r.returncode,n,'|',r.stdout.strip().replace('\n',' / ')[:230],r.stderr[:200])
M=lambda d,c,i:d['comps'][c]['matches'][i]
t('inchange',lambda d:0); t('tronque',lambda d:0,json.dumps(D)[:9000])
t('score ok',lambda d:M(d,'cc','cc24').update(hs=53)); t('score futur',lambda d:M(d,'cc','cc25').update(hs=20,**{'as':10}))
t('score texte',lambda d:M(d,'cc','cc24').update(hs='53')); t('score perdu',lambda d:M(d,'cc','cc24').pop('hs') and M(d,'cc','cc24').pop('as'))
t('match perdu',lambda d:d['comps']['six']['matches'].pop('six03')); t('emplacement remplace',lambda d:(d['comps']['cc']['matches'].pop('cc8'),d['comps']['cc']['matches'].update(cc8a=dict(r='8es de finale',t='2027-04-03T14:00Z',h='Toulouse',a='Bath',tv=['France 2','beIN Sports']))))
t('equipe inconnue',lambda d:M(d,'six','six03').update(a='Galles')); t('points',lambda d:d['comps']['cc']['tables'][0]['rows'][0].update(pts=11)); t('ligne en moins',lambda d:d['comps']['top']['tables'][0]['rows'].pop())
t('chaine',lambda d:M(d,'six','six03').update(tv=['M6'])); t('chaine ok',lambda d:M(d,'six','six03').update(tv=['France 2'])); t('bleus vide',lambda d:d['bleus'].update(players={})); t('tables null',lambda d:d['comps']['cc'].update(tables=None)); t('comp en moins',lambda d:d['comps'].pop('rc'))

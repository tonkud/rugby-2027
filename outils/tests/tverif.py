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

ST=dict(mt=[24,27],es=[7,6],tr=[4,5],pe=[1,2],dr=[0,0],po=[50,50],oc=[56,44],me=[419,323],pl=[84,89],ml=['2/3','4/7'],to=['12/12','11/11'],pc=[11,11],cj=[1,1],cr=[0,0],src=dict(n='ESPN',u='https://www.espn.co.uk/x'))
def S(**k): return lambda d:M(d,'six','six06').update(t='2026-12-20T15:10Z',hs=46,st={**ST,**k},**{'as':48})
t('stats ok (essai de penalite)',S()); t('possession',S(po=[60,50])); t('points faux',S(pe=[2,2])); t('inverse',S(es=[6,7],tr=[5,4],pe=[2,1])); t('cle inconnue',S(xx=[1,2])); t('touche',S(to=['13/12','1/1'])); t('sans score',lambda d:M(d,'six','six06').update(st=ST)); t('historique perdu',lambda d:d['comps']['six'].pop('h2h'))

t('hx ok',lambda d:M(d,'cdm','cdm39').update(h='France',a='Irlande',hx=[dict(d='2024-02-02',h='France',hs=17,a='Irlande',**{'as':38},c='Six Nations')])); t('hx faux',lambda d:M(d,'cdm','cdm39').update(hx=[['2024-02-02','France',17]])); t('stats cdm',lambda d:M(d,'cdm','cdm04').update(t='2026-12-20T15:10Z',hs=46,st=ST,**{'as':48}))

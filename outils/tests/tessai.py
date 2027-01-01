# Essais de outils/essai.py : python3 tests/tessai.py <clone> <export comps> <export meta>
import json,subprocess,sys,tempfile,os,glob
clone,fc,fm=sys.argv[1:]; W=tempfile.mkdtemp(); ko=0
T='2026-12-20T15:10Z'; L=[json.loads(l) for l in open(fc) if l.strip()]; C={x['id'].split('/')[-1]:x['data'] for x in L}
tab=json.loads(json.dumps(C['six']['tables'])); r=tab[0]['rows'][0]; r.update(j=1,g=1,pf=46,pa=20,b=1,pts=5)
def t(n,e,ok):
    global ko
    json.dump(e,open(W+'/ecritures.json','w')); p=subprocess.run([sys.executable,'-W','ignore','outils/essai.py',fc,fm,W+'/ecritures.json'],cwd=clone,capture_output=True,text=True)
    f=sorted(os.path.basename(x) for x in glob.glob(W+'/*.json') if not x.endswith('ecritures.json')); bon=(p.returncode==0)==ok and bool(f)==ok; ko+=not bon
    print('ok   ' if bon else 'ECHEC',n,f,'|',p.stdout.strip().replace('\n',' / ')[:150],p.stderr[-200:])
t('score',{'comps/six':{'matches':{'six06':{'t':T,'hs':46,'as':20}},'updatedAt':'2027-02-13T22:40Z'}},True)
t('score et classement',{'comps/six':{'matches':{'six06':{'t':T,'hs':46,'as':20}},'tables':tab}},True)
t('deux documents',{'comps/six':{'matches':{'six06':{'t':T,'hs':46,'as':20}}},'meta/bleus':{'statsAt':'2027-02-14'}},True)
t('horaire trouve',{'comps/prepa':{'matches':{'pr2':{'t':'2027-09-04T19:10Z','d':{'__delete__':True},'pv':{'__delete__':True}}}}},True)
t('affiche de 8e',{'comps/cdm':{'matches':{'cdm39':{'h':'France','a':'Irlande'}}}},True)
t('score en texte',{'comps/six':{'matches':{'six06':{'t':T,'hs':'46','as':20}}}},False)
t('score avant le match',{'comps/six':{'matches':{'six06':{'hs':46,'as':20}}}},False)
t('demi-score',{'comps/six':{'matches':{'six06':{'t':T,'hs':46}}}},False)
bad=json.loads(json.dumps(tab)); bad[0]['rows'][0]['pts']=9; t('points faux',{'comps/six':{'tables':bad}},False)
bad=json.loads(json.dumps(tab)); bad[0]['rows'].pop(); t('equipe oubliee',{'comps/six':{'tables':bad}},False)
t('equipe mal orthographiee',{'comps/cdm':{'matches':{'cdm39':{'h':'Frnace','a':'Irlande'}}}},False)
t('match supprime',{'comps/six':{'matches':{'six06':{'__delete__':True}}}},False)
t('chaine inconnue',{'comps/six':{'matches':{'six06':{'tv':['M6']}}}},False)
t('historique',{'comps/six':{'h2h':[]}},False); t('document inconnu',{'photos/x':{'a':1}},False); t('vide',{},False)
open(W+'/ecritures.json','w').write('{'); print('illisible',subprocess.run([sys.executable,'outils/essai.py',fc,fm,W+'/ecritures.json'],cwd=clone,capture_output=True,text=True).stdout.strip().replace('\n',' / '))
print('ECHECS',ko)

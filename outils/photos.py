# Réunit les images, puis les chiffre dans site/portraits.enc (AES-256-GCM, clé PBKDF2 du code famille).
# Le code et le sel sont conservés hors du dépôt : même clé à chaque ajout, seul l'IV change.
import json,glob,os,secrets,hashlib,unicodedata,re
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
IT=600000
norm=lambda s:' '.join(re.findall('[a-z]+',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))))
T='/tmp/claude-tool-results/dda7346e-96de-5c07-8042-4e855fa1bd7e/'
if not os.path.exists('img/index.json'):
    L=[json.loads(l) for l in open(T+'mcp-claude-artifacts-blob-1798825385883-96rfj7-98b060a2.txt') if l.strip()]
    o=[d['id'] for d in L]; f=['aldegheri-dorian','club-bath']; o=f+[i for i in o if i not in f]
    fs=sorted([p for p in glob.glob(T+'mcp-claude-artifacts-blob-17988254*.*') if p.endswith(('.jpg','.png'))],key=lambda p:int(p.split('blob-')[1].split('-')[0]))
    assert len(fs)==len(o)==90,(len(fs),len(o))
    os.makedirs('img',exist_ok=True); ix={}
    for i,p in zip(o,fs):
        b=open(p,'rb').read(); e=p[-3:]; assert (e=='png')==i.startswith('club-'),(i,p); open(f'img/{i}.{e}','wb').write(b); ix[i]=f'{i}.{e}'
    json.dump(ix,open('img/index.json','w'))
    sha=lambda i:hashlib.sha256(open('img/'+ix[i],'rb').read()).hexdigest()[:8]
    for i,h in {'aldegheri-dorian':'65af29bd','club-bath':'510168ea','alldritt-gregory':'4291fe4b','bielle-biarrey-louis':'770f3870','club-bayonne':'bbc2d607','club-glasgow':'4ead0a64','club-toulouse':'22758ec2','club-vannes':'6bc3e427','cros-francois':'04cab596','dupont-antoine':'a1ebf975','jalibert-matthieu':'2d96acd2','lucu-maxime':'c55e0847','ntamack-romain':'e2a591e3','ramos-thomas-2':'2f621b4d','verhaeghe-florian':'b763a723','wardi-reda':'84108dad','woki-cameron':'9f1ac823'}.items(): assert sha(i)==h,(i,sha(i),h)
    print('correspondances vérifiées')
if not os.path.exists('code.json'):
    W=[norm(w) for w in json.load(open('/home/claude/bippkg/package/src/wordlists/french.json'))]; assert len(set(W))>2000
    json.dump(dict(code=' '.join(secrets.choice(W) for _ in range(6)),salt=secrets.token_hex(16)),open('code.json','w'))
c=json.load(open('code.json')); salt=bytes.fromhex(c['salt']); key=hashlib.pbkdf2_hmac('sha256',norm(c['code']).encode(),salt,IT)
ix=json.load(open('img/index.json')); head={}; body=b''
for i,n in sorted(ix.items()): b=open('img/'+n,'rb').read(); head[i]=[len(body),len(b),{'png':'image/png','svg':'image/svg+xml','webp':'image/webp'}.get(n.rsplit('.')[-1],'image/jpeg')]; body+=b
h=json.dumps(head,separators=(',',':')).encode(); iv=secrets.token_bytes(12)
open('site/portraits.enc','wb').write(b'R27P'+salt+iv+AESGCM(key).encrypt(iv,len(h).to_bytes(4,'big')+h+body,None))
print(len(ix),'images',os.path.getsize('site/portraits.enc'),'octets')

# Réunit les images, puis les chiffre dans site/photos.enc (AES-256-GCM, clé PBKDF2 du code famille).
# Le code et le sel sont conservés hors du dépôt : même clé à chaque ajout, seul l'IV change.
import json,glob,os,secrets,hashlib,unicodedata,re
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
IT=600000
norm=lambda s:' '.join(re.findall('[a-z]+',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))))
if not os.path.exists('code.json'): raise SystemExit('code.json manquant : voir LISEZMOI.md')
c=json.load(open('code.json')); salt=bytes.fromhex(c['salt']); key=hashlib.pbkdf2_hmac('sha256',norm(c['code']).encode(),salt,IT)
ix=json.load(open('img/index.json')); head={}; body=b''
for i,n in sorted(ix.items()): b=open('img/'+n,'rb').read(); head[i]=[len(body),len(b),{'png':'image/png','svg':'image/svg+xml','webp':'image/webp'}.get(n.rsplit('.')[-1],'image/jpeg')]; body+=b
h=json.dumps(head,separators=(',',':')).encode(); iv=secrets.token_bytes(12)
open('site/photos.enc','wb').write(b'R27P'+salt+iv+AESGCM(key).encrypt(iv,len(h).to_bytes(4,'big')+h+body,None))
print(len(ix),'images',os.path.getsize('site/photos.enc'),'octets')

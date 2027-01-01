# Historique des affiches du Tournoi : calcule les 5 dernières confrontations et contrôle les scores par les totaux officiels.
import json
N=dict(F='France',E='Angleterre',I='Irlande',S='Écosse',T='Italie',G='Pays de Galles')
R={2021:"02-06 T10-50F|02-06 E6-11S|02-07 G21-16I|02-13 E41-18T|02-13 S24-25G|02-14 I13-15F|02-27 T10-48I|02-27 G40-24E|03-13 T7-48G|03-13 E23-20F|03-14 S24-27I|03-20 S52-10T|03-20 I32-18E|03-20 F32-30G|03-26 F23-27S",
2022:"02-05 I29-7G|02-05 S20-17E|02-06 F37-10T|02-12 G20-17S|02-12 F30-24I|02-13 T0-33E|02-26 S17-36F|02-26 E23-19G|02-27 I57-6T|03-11 G9-13F|03-12 T22-33S|03-12 E15-32I|03-19 G21-22T|03-19 I26-5S|03-19 F25-13E",
2023:"02-04 G10-34I|02-04 E23-29S|02-05 T24-29F|02-11 I32-19F|02-11 S35-7G|02-12 E31-14T|02-25 T20-34I|02-25 G10-20E|02-26 F32-21S|03-11 T17-29G|03-11 E10-53F|03-12 S7-22I|03-18 S26-14T|03-18 F41-28G|03-18 I29-16E",
2024:"02-02 F17-38I|02-03 T24-27E|02-03 G26-27S|02-10 S16-20F|02-10 E16-14G|02-11 I36-0T|02-24 I31-7G|02-24 S30-21E|02-25 F13-13T|03-09 T31-29S|03-09 E23-22I|03-10 G24-45F|03-16 G21-24T|03-16 I17-13S|03-16 F33-31E",
2025:"01-31 F43-0G|02-01 S31-19T|02-01 I27-22E|02-08 T22-15G|02-08 E26-25F|02-09 S18-32I|02-22 G18-27I|02-22 E16-15S|02-23 T24-73F|03-08 I27-42F|03-08 S35-29G|03-09 E47-24T|03-15 T17-22I|03-15 G14-68E|03-15 F35-16S",
2026:"02-05 F36-14I|02-07 T18-15S|02-07 E48-7G|02-14 I20-13T|02-14 S31-20E|02-15 G12-54F|02-21 E21-42I|02-21 G23-26S|02-22 F33-8T|03-06 I27-17G|03-07 S50-40F|03-07 T23-18E|03-14 I43-21S|03-14 G31-17T|03-14 F48-46E"}
TOT={2021:dict(T=(55,239),E=(112,121),I=(136,88),S=(138,91),F=(140,103),G=(164,103)),2022:dict(T=(60,181),G=(76,104),E=(101,96),S=(92,121),I=(168,63),F=(141,73)),2023:dict(T=(89,149),G=(84,147),E=(100,135),S=(118,98),F=(174,115),I=(151,72)),
2024:dict(I=(144,60),F=(128,122),E=(118,123),S=(115,115),T=(92,126),G=(92,143)),2025:dict(F=(218,93),E=(179,105),I=(135,117),S=(115,131),T=(106,188),G=(76,195)),2026:dict(F=(211,130),I=(146,108),S=(143,144),T=(79,117),E=(153,151),G=(90,172))}
import re
L=[]
for y,t in R.items():
    tot={k:[0,0] for k in N}; n={}
    for x in t.split('|'):
        d,h,hs,as_,a=re.fullmatch(r'(\d\d-\d\d) (\w)(\d+)-(\d+)(\w)',x).groups(); hs,as_=int(hs),int(as_)
        for k,f,c in((h,hs,as_),(a,as_,hs)): tot[k][0]+=f; tot[k][1]+=c; n[k]=n.get(k,0)+1
        L.append([f'{y}-{d}',N[h],hs,N[a],as_,'Six Nations'])
    assert set(n.values())=={5}; bad={N[k]:(v,TOT[y][k]) for k,v in tot.items() if tuple(v)!=TOT[y][k]}; print(y,'totaux conformes' if not bad else bad)
for d,h,hs,a,as_,c in(('2023-07-29','S',25,'T',13,'Préparation'),('2023-08-05','S',25,'F',21,'Préparation'),('2023-08-05','G',20,'E',9,'Préparation'),('2023-08-05','I',33,'T',17,'Préparation'),('2023-08-12','E',19,'G',17,'Préparation'),('2023-08-12','F',30,'S',27,'Préparation'),('2023-08-19','I',29,'E',10,'Préparation'),('2023-10-06','F',60,'T',7,'Coupe du monde'),('2023-10-07','I',36,'S',14,'Coupe du monde')): L.append([d,N[h],hs,N[a],as_,c])
H={}
for m in sorted(L,reverse=True): H.setdefault('|'.join(sorted((m[1],m[3]))),[]).append(m)
H={k:v[:6] for k,v in sorted(H.items())}; assert len(H)==15 and all(len(v)==6 for v in H.values())
json.dump(H,open('h2h.json','w'),ensure_ascii=False,separators=(',',':'))
for k,v in H.items(): print(k,'|',', '.join(f'{m[0][:7]} {m[1][:3]} {m[2]}-{m[4]} {m[3][:3]}'+('' if m[5][0]=='S' else ' ('+m[5]+')') for m in v))

L2=sorted([dict(d=m[0],h=m[1],hs=m[2],a=m[3],**{'as':m[4]},c=m[5]) for v in H.values() for m in v],key=lambda x:x['d'],reverse=True)
json.dump({'h2h':L2},open('h2h-doc.json','w'),ensure_ascii=False,separators=(',',':')); print(len(L2))

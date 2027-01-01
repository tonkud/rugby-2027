# Historique des affiches de poule de la Coupe du monde 2027 : jusqu'à cinq dernières confrontations par affiche.
import json
T=dict(AUS='Australie',HKG='Hong Kong',NZL='Nouvelle-Zélande',CHI='Chili',RSA='Afrique du Sud',ITA='Italie',GEO='Géorgie',ROU='Roumanie',ARG='Argentine',FIJ='Fidji',ESP='Espagne',CAN='Canada',IRE='Irlande',SCO='Écosse',URU='Uruguay',POR='Portugal',FRA='France',JPN='Japon',USA='États-Unis',SAM='Samoa',ENG='Angleterre',WAL='Pays de Galles',TGA='Tonga',ZIM='Zimbabwe')
C=dict(b='Bledisloe Cup',rc='Rugby Championship',nc='Championnat des nations',nn='Nations Cup',t='Test-match',p='Préparation',cm='Coupe du monde',q='Qualification Coupe du monde',pnc='Pacific Nations Cup',e='Rugby Europe Championship')
S="""2026-10-17 AUS 21-43 NZL b|2026-10-10 NZL 50-19 AUS b|2025-10-04 AUS 14-28 NZL rc|2025-09-27 NZL 33-24 AUS rc|2024-09-28 NZL 33-13 AUS rc
2026-07-11 CHI 38-17 HKG nn|2024-07-06 CHI 22-17 HKG t|2017-11-14 HKG 13-6 CHI t
2026-11-07 ITA 7-66 RSA nc|2025-11-15 ITA 14-32 RSA t|2025-07-12 RSA 45-0 ITA t|2025-07-05 RSA 42-24 ITA t|2022-11-19 ITA 21-63 RSA t
2026-03-08 GEO 53-30 ROU e|2025-03-02 GEO 43-5 ROU e|2024-03-02 GEO 43-5 ROU e|2023-08-12 GEO 56-6 ROU p|2023-03-05 GEO 31-7 ROU e
2025-07-19 RSA 55-10 GEO t|2021-07-02 RSA 40-9 GEO t|2003-10-24 RSA 46-19 GEO cm
2023-08-19 ITA 57-7 ROU p|2022-07-01 ROU 13-45 ITA t|2015-10-11 ITA 32-22 ROU cm|2007-09-12 ITA 24-18 ROU cm|2004-06-26 ROU 25-24 ITA t
2024-11-17 ITA 20-17 GEO t|2022-07-10 GEO 28-19 ITA t|2018-11-10 ITA 28-17 GEO t|2003-09-06 ITA 31-22 GEO p
2023-09-17 RSA 76-0 ROU cm|1995-05-30 RSA 21-8 ROU cm
2025-11-22 ESP 33-41 FIJ t|2024-11-16 ESP 19-33 FIJ t|2021-11-06 ESP 13-43 FIJ t
2003-08-30 ARG 62-22 CAN t|2001-05-26 CAN 6-20 ARG t|1998-08-22 ARG 54-28 CAN q|1996-09-21 CAN 21-41 ARG t|1995-03-10 ARG 29-26 CAN t
2026-09-12 FIJ 45-29 CAN pnc|2025-09-14 FIJ 63-10 CAN pnc|2019-08-03 FIJ 38-13 CAN pnc|2017-11-25 FIJ 57-17 CAN t|2015-09-06 FIJ 47-18 CAN p
2023-08-26 ESP 3-62 ARG p|1992-10-24 ESP 34-43 ARG t|1992-09-26 ARG 38-10 ESP t|1987-08-17 ARG 40-12 ESP t|1982-11-23 ESP 19-28 ARG t
2003-08-18 ARG 49-30 FIJ p|1987-05-24 FIJ 28-9 ARG cm|1980-11-08 ARG 38-16 FIJ t|1980-11-01 ARG 34-22 FIJ t
2026-07-04 CAN 42-42 ESP nn|2025-07-18 CAN 23-24 ESP t|2023-11-11 ESP 42-20 CAN t|2022-07-10 CAN 34-57 ESP t|2017-11-18 ESP 27-37 CAN t
2024-07-27 URU 19-31 SCO t|1999-10-08 SCO 43-12 URU cm
2025-07-12 POR 7-106 IRE t
2025-11-08 POR 8-26 URU t|2012-11-12 URU 21-32 POR t|2012-06-17 POR 7-35 URU t|2011-11-13 POR 9-16 URU t|2007-03-24 URU 18-12 POR q
2024-11-16 SCO 59-21 POR t|2007-09-09 SCO 56-10 POR cm|1998-11-28 SCO 85-11 POR q
2019-10-02 FRA 33-9 USA cm|2004-07-03 USA 31-39 FRA t|2003-10-31 FRA 41-14 USA cm|1991-07-20 USA 3-10 FRA t|1991-07-13 USA 9-41 FRA t
2024-09-15 JPN 49-27 SAM pnc|2023-09-28 JPN 28-22 SAM cm|2023-07-22 JPN 22-24 SAM p|2019-10-05 JPN 38-19 SAM cm|2015-10-03 JPN 26-5 SAM cm
2025-09-14 USA 29-13 SAM pnc|2024-09-21 SAM 18-13 USA pnc|2019-08-03 USA 13-10 SAM pnc|2018-11-10 USA 30-29 SAM t|2015-09-20 SAM 25-16 USA cm
2026-07-18 JPN 15-42 FRA nc|2024-11-09 FRA 52-12 JPN t|2022-11-20 FRA 35-17 JPN t|2022-07-09 JPN 15-20 FRA t|2022-07-02 JPN 23-42 FRA t
2026-09-12 JPN 63-14 USA pnc|2025-09-06 USA 21-47 JPN pnc|2024-09-07 JPN 41-24 USA pnc|2019-08-10 USA 20-34 JPN pnc|2015-10-11 USA 18-28 JPN cm
2016-11-12 FRA 52-8 SAM t|2012-11-24 FRA 22-14 SAM t|2009-11-21 FRA 43-5 SAM t|1999-06-12 SAM 22-39 FRA t
1998-06-06 ZIM 11-49 WAL t|1993-05-29 ZIM 13-42 WAL t|1993-05-22 ZIM 14-35 WAL t
2021-11-06 ENG 69-3 TGA t|2019-09-22 ENG 35-3 TGA cm|2007-09-28 ENG 36-20 TGA cm|1999-10-15 ENG 101-10 TGA cm
2018-11-17 WAL 74-24 TGA t|2017-06-16 TGA 6-24 WAL t|2013-11-22 WAL 17-7 TGA t|2003-10-19 WAL 27-20 TGA cm|2001-11-17 WAL 51-7 TGA t
2026-07-04 TGA 36-26 ZIM nn|1997-05-17 ZIM 13-42 TGA t"""
L=[]
for l in S.split('\n'):
    p=None
    for x in l.split('|'):
        d,h,sc,a,c=x.split(); hs,as_=map(int,sc.split('-')); assert p in(None,{h,a}),x; p={h,a}; L.append({'d':d,'h':T[h],'hs':hs,'a':T[a],'as':as_,'c':C[c]})
JAMAIS=[('AUS','HKG'),('AUS','CHI'),('NZL','CHI'),('NZL','HKG'),('IRE','URU'),('ENG','ZIM')]   # source : World Rugby
AILLEURS=[('ENG','WAL'),('IRE','SCO')]                                                        # déjà dans l'historique du Six Nations
M=json.load(open('data.json'))['comps']['cdm']['matches']; vus={frozenset((x['h'],x['a'])) for x in L}|{frozenset(T[y] for y in z) for z in AILLEURS}; non={frozenset(T[y] for y in z) for z in JAMAIS}
pool={k:frozenset((m['h'],m['a'])) for k,m in M.items() if m['r'].startswith('Poule')}; assert len(pool)==36 and not vus&non
print('sans donnée:',[set(v) for v in pool.values() if v not in vus|non],'| hors poules:',[set(v) for v in vus-set(pool.values())])
fr=[x for x in L if {x['h'],x['a']}=={'France','États-Unis'}]; f=lambda t:sum(x['hs'] if x['h']==t else x['as'] for x in fr); print('France–États-Unis + 1976 (33-14) :',f('France')+33,f('États-Unis')+14,'attendu 197 80 (Rugby Database)')
L.sort(key=lambda x:(x['d'],x['h']),reverse=True)
json.dump({'h2h':L,'matches':{k:{'hx':[]} for k,v in pool.items() if v in non}},open('cdm-doc.json','w'),ensure_ascii=False,separators=(',',':')); print(len(L),'matchs,',[k for k,v in pool.items() if v in non])

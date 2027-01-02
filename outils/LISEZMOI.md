# Outils de l'app Rugby 2027

L'app est fabriquée à partir de la page Claude « Saison rugby 2027 », qui reste la référence. On modifie la page, puis on reconstruit l'app.

## Reconstruire l'app

1. Récupérer le fichier `index.html` de la page Claude.
2. `outils/construire.sh index.html` (il faut Python 3 et Pillow).
3. Copier le contenu de `site/` à la racine du dépôt, **sauf `data.json`**, tenu à jour par la tâche automatique.

## Fichiers

- `public.py` : page Claude vers version en lecture seule, qui garde la dernière bonne version des données sur le téléphone.
- `site.py` : réglages iPhone, polices, icône, code famille.
- `alertes.py`, `alertes-url.txt` : cloches et adresse du service d'alertes (code du service dans `worker/`).
- `photos.py` : chiffre les photos, les écussons et les logos (`comp-bleus`, `comp-six`, `comp-cc`, `comp-top`, `comp-rc`, `comp-cdm`) dans `portraits.enc`.
- `essai.py` : essaie des modifications sur une copie, avec `verifie.py`, avant de les écrire dans la page Claude.
- `verifie.py` : contrôle `data.json` avant chaque envoi. `python3 outils/verifie.py data.json` doit répondre OK.
- `historique-six-nations.py`, `historique-coupe-du-monde.py`, `statistiques-six-nations-2026.py` : données des fiches de match, avec leurs contrôles.
- `tests/` : essais automatiques (Playwright), à lancer depuis le dossier de travail.

## Photos

Ni le code famille ni les images d'origine ne sont ici. Pour ajouter une photo, il faut recréer dans le dossier de travail :

- `img/` avec les images de la page Claude, et `img/index.json` : `{"slug": "slug.jpg", …}` ;
- `code.json` : `{"code": "<les six mots>", "salt": "<sel>"}`. Le sel se lit dans `portraits.enc`, octets 4 à 19, en hexadécimal. Garder le même sel évite à chacun de ressaisir le code.

## À la racine

`sw.js` ouvre l'app sans réseau et affiche les alertes. Pour forcer l'effacement des fichiers gardés sur les téléphones, changer `rugby-1` en `rugby-2`.

## Fiches des équipes

`equipes-info.py` contient l’entraîneur, le staff et le texte « À propos » des 54 équipes. Le lancer dans le dossier de travail met à jour la ligne `const INFO=` de la page ; changer aussi la date de relevé dans le script. La photo d’un entraîneur est rangée sous `coach-<nom>`.
- `chargement.py` : chargement des images dans l'app. À lancer à la racine du dépôt avant chaque envoi qui change la page ou les images (`python3 outils/chargement.py`) : il écrit `version.json`, qui signale aux téléphones ce qui a changé.

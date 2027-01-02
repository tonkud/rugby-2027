#!/bin/sh
# Reconstruit l'app : outils/construire.sh <page index.html de Claude> [dossier de travail]
# Le résultat est dans <dossier>/site. data.json et les images chiffrées viennent du dépôt, sans changement.
set -e
depot=$(cd "$(dirname "$0")/.." && pwd); page=$(realpath "$1"); w=${2:-$(mktemp -d)}
mkdir -p "$w/site" "$w/pub" "$w/polices"; cp "$page" "$w/index.html"
cp "$depot"/outils/*.py "$depot"/outils/alertes-url.txt "$w/"; cp "$depot/sw.js" "$w/"
cp "$depot"/*.woff2 "$w/polices/"; cp "$depot"/ballon-*.png "$depot"/*.enc "$w/site/"; cp "$depot/data.json" "$w/pub/"
cd "$w" && python3 public.py && python3 site.py && echo "Site reconstruit : $w/site"

#!/bin/bash
# Osveži podatke in ponovno zgradi stran.
#   ./tools/update.sh          – uporabi predpomnjene podatke (hitro)
#   ./tools/update.sh --force  – na novo prenese patch notes, poe2db in drevo pasivk (po izidu 1.0)
set -e
cd "$(dirname "$0")"
FORCE=""
[ "$1" == "--force" ] && FORCE="--force"
python3 patch.py $FORCE
python3 fetch_poe2db.py $FORCE
python3 tree.py $FORCE        # pred build_data: ta vzame ascendancy skille iz uradnega treeja
python3 build_data.py
python3 build_site.py
echo "Končano. Preveri docs/ in potem: git add -A && git commit -m 'Osvežitev podatkov' && git push"

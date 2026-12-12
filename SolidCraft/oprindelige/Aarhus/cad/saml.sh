#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 cad/koer.py
python3 cad/hel.py
solidcraft-cli run build/alle.json --save build/samlet.sc --quiet --json-out build/fuld.json
solidcraft-cli eval build/samlet.sc --quiet --json-out build/gemte.json
python3 cad/visninger.py
solidcraft-cli eval model/AarhusRaadhus.sc --quiet --json-out build/kontrol.json

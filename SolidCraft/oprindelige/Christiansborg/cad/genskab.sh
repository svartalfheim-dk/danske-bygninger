#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 cad/byg.py
bash cad/samlet.sh
python3 cad/visninger.py
bash cad/slutkontrol.sh
(cd site && npm ci && npm run pack && npm run build)

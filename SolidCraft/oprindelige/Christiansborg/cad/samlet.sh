#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 cad/hel.py
solidcraft-cli run build/alle.json --quiet --save model/Christiansborg.sc --json-out build/fuld.json
solidcraft-cli eval model/Christiansborg.sc --json-out build/gemte.json --quiet

#!/bin/bash
set -eu
python3 cad/saml.py "$@"
time solidcraft-cli run build/saml.json --save model/Christiansborg.sc --quiet --json-out build/samlet.json
time solidcraft-cli snapshot model/Christiansborg.sc --no-grid --no-axes --width 1500 --height 1050 --out checks/SolidCraft.png

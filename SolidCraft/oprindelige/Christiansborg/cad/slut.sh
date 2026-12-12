#!/bin/bash
set -e
python3 cad/byg.py
(cd site && node pack.mjs >../build/packlog) &
bash cad/saml.sh
solidcraft-cli eval model/Christiansborg.sc --json-out build/gemte.json --quiet
solidcraft-cli snapshot model/Christiansborg.sc --camera '{"target":[-5,-102,11],"yaw":0.65,"pitch":0.61,"distance":451,"fov":0.68}' --width 2400 --height 1750 --out checks/hel.png --no-grid --no-axes
wait

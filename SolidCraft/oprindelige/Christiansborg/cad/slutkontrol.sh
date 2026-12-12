#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
cp build/samlet.sc model/Christiansborg.sc
solidcraft-cli eval model/Christiansborg.sc --json-out build/gemte.json --quiet
solidcraft-cli snapshot model/Christiansborg.sc --camera '{"target":[-5,-102,11],"yaw":0.65,"pitch":0.61,"distance":451,"fov":0.68}' --width 2400 --height 1750 --out checks/hel.png --no-grid --no-axes
solidcraft-cli snapshot model/Christiansborg.sc --view top --no-grid --no-axes --width 1550 --height 2110 --out checks/Plan.png
solidcraft-cli snapshot build/vis.json --in model/Christiansborg.sc --camera '{"target":[-8,-114,21],"yaw":0.63,"pitch":0.64,"distance":720,"fov":0.68}' --width 2120 --height 1600 --out checks/Dele.png --no-grid --no-axes
for k in ridder ridderluk salen salluk; do
 solidcraft-cli eval "model/$k.sc" --json-out "build/gemt_$k.json" --quiet
done
solidcraft-cli eval model/taarn.sc --param Topkote=107 --json-out build/107.json --quiet
solidcraft-cli eval model/taarn.sc --json-out build/106.json --quiet

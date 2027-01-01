#!/usr/bin/env bash
# osm_laden.sh region ziel: OSM-Rohdaten von Geofabrik laden und mit deren Pruefsumme vergleichen (bis zu drei Versuche)
set -euo pipefail
U="https://download.geofabrik.de/$1-latest.osm.pbf"
for v in 1 2 3; do
  rm -f "$2"
  if curl -fsSL --retry 5 --retry-all-errors -o "$2" "$U" && SOLL=$(curl -fsSL --retry 3 "$U.md5" | cut -d' ' -f1) && [ "$(md5sum "$2" | cut -d' ' -f1)" = "$SOLL" ]; then ls -la "$2"; exit 0; fi
  echo "::warning::$1: Versuch $v fehlgeschlagen oder Pruefsumme falsch"; sleep $((v * 60))
done
echo "::error::$1 liess sich nicht vollstaendig laden"; exit 1

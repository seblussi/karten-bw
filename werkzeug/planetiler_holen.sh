#!/usr/bin/env bash
# Kartenwerkzeug in fester, gepruefter Version. Nie "latest": Im Dezember 2026 verlangte eine neue Version ploetzlich Java 25, der Bau
# scheiterte. Beim Hochziehen Version, Pruefsumme und (falls noetig) Java in den Ablaeufen zusammen aendern und auf einem Zweig testen.
set -euo pipefail
VERSION=v0.12.0
SUMME=ac28bc89eeca0067519fcb98996a6b4ed662e1c0cd3afdb2952e7174c19f6352
curl -fsSL --retry 5 --retry-all-errors -o planetiler.jar "https://github.com/onthegomap/planetiler/releases/download/$VERSION/planetiler.jar"
echo "$SUMME  planetiler.jar" | sha256sum -c -

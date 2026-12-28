#!/bin/bash
# Użycie: wrzuc.sh PLIK.mp4 NAZWA.mp4  -> wypisuje publiczny link. Gałąź "filmy" trzyma tylko ostatni film (repo nie puchnie).
set -e
R="$(cd "$(dirname "$0")/.." && pwd)"; T=$(mktemp -d); cp "$1" "$T/$2"
git -C "$T" init -q -b filmy; git -C "$T" add -A; git -C "$T" -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "$2"
git -C "$T" push -qf "$(git -C "$R" remote get-url origin)" filmy:filmy
echo "https://raw.githubusercontent.com/biuroclaudeph-dot/rolki/$(git -C "$T" rev-parse HEAD)/$2"

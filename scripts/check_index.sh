#!/usr/bin/env bash
# Checks that every entry folder is listed in README.md and has README.md and
# a notebook named after the folder, and that every listed entry exists.
set -euo pipefail
cd "$(dirname "$0")/.."
status=0
for d in */; do
  d=${d%/}
  case "$d" in scripts|macro-main|cache) continue ;; esac
  grep -q "](${d}/)" README.md || { echo "not in README.md: $d"; status=1; }
  for f in README.md "$d.ipynb"; do [ -f "$d/$f" ] || { echo "no $f in: $d"; status=1; }; done
done
for d in $(grep -o '](\([a-z0-9-]*\)/)' README.md | sed 's/](\(.*\)\/)/\1/' | sort -u); do
  [ -d "$d" ] || { echo "listed in README.md but missing: $d"; status=1; }
done
[ $status -eq 0 ] && echo "index complete"
exit $status

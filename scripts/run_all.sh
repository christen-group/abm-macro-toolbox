#!/usr/bin/env bash
# Runs every notebook from top to bottom and stores its output (checks that all still work).
set -euo pipefail
cd "$(dirname "$0")/.."
for nb in */*.ipynb; do
  echo "== $nb"
  uv run --project macro-main --with nbconvert --with ipykernel \
    jupyter nbconvert --to notebook --execute --inplace "$nb"
done

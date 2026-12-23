#!/usr/bin/env bash
# Clones the INET Oxford macromodel at the version these notebooks were tested with
# and installs it with uv (https://docs.astral.sh/uv/). Run once from the top folder.
set -euo pipefail
cd "$(dirname "$0")/.."
COMMIT=bd53010c6ec473626d0371615a1970161e077bae   # macro-main, 23 Nov 2026
if [ ! -d macro-main ]; then
  git clone https://github.com/INET-Complexity/macro-main.git macro-main
fi
git -C macro-main checkout --quiet "$COMMIT"
(cd macro-main && uv sync --python 3.12)
echo "Done. Start the notebooks with:"
echo "  uv run --project macro-main --with jupyterlab jupyter lab"

#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

# Keep generated HTML, assets and source scripts consistently readable.
npx --yes prettier@3.10.3 --write '**/*.{html,css,js,mjs,json}'
npx --yes prettier@3.10.3 --parser html --write assets/favicon.svg
uvx --from ruff ruff format scripts

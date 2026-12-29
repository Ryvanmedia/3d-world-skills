#!/usr/bin/env bash
# Makes one .zip per skill in dist/, for uploading skills in the Claude apps. Usage: bash tools/zip-skills.sh
cd "$(dirname "$0")/.." || exit 1
mkdir -p dist
for d in skills/*/; do n=$(basename "$d"); (cd skills && zip -qr "../dist/$n.zip" "$n"); done
ls dist | wc -l | xargs echo "skills zipped into dist/:"

#!/bin/bash
# Sheets trial build: renders into sad2021tw/output/sheets/ and touches
# nothing else. Optional argument: a filter for a few pages, e.g.
#   bash sheets.sh "[[Vernacular]] [[Adhocism]]"
# See $:/wjerk/sheets/README.
set -e
cd "$(dirname "$0")"
FILTER="${1:-[!is[system]] +[!tag[private]] +[!tag[hide]] +[!prefix[.]]}"
TW="${TIDDLYWIKI:-tiddlywiki}"
rm -rf sad2021tw/output/sheets
"$TW" sad2021tw \
  --output sad2021tw/output/sheets \
  --render "$FILTER" '[encodeuri[]addsuffix[.html]]' text/plain '$:/wjerk/sheets/tiddler.html' \
  --render '[list[$:/wjerk/sheets/kinds]]' '[encodeuri[]addsuffix[.html]]' text/plain '$:/wjerk/sheets/tiddler.html' \
  --render '$:/wjerk/sheets/index.html' index.html text/plain \
  --render '[[$:/wjerk/sheets/rooms]indexes[]]' '[encodeuri[]addsuffix[.html]]' text/plain '$:/wjerk/sheets/tiddler.html' \
  --render '$:/wjerk/sheets/swatches.html' swatches.html text/plain \
  --render '$:/wjerk/sheets/sheets.css' sheets.css text/plain '$:/core/templates/plain-text-tiddler' \
  2>&1 | grep -v '^syncer' || true
python3 sad2021tw/scripts/sheets-post.py sad2021tw/tiddlers sad2021tw/output/sheets

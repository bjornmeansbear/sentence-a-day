#!/bin/bash
# Start the editable wiki and open it on the Wjorkbench page. Ctrl-C stops it.
#   bash wjorkbench.sh

cd "$(dirname "$0")"          # work from this script's folder, wherever you call it from
url="http://localhost:8080/#Wjorkbench"

# pgrep looks for a running program; if the wiki is already up, just open the page
if pgrep -f "tiddlywiki sad2021tw" > /dev/null; then
  open "$url"
  exit
fi

# the ( ... ) & runs in the background: wait for the server, then open the browser
(sleep 2; open "$url") &
tiddlywiki sad2021tw --listen

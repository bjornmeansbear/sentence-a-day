#!/bin/bash
# Put a picture on images.wjerk.shop in two sizes, and print the line to paste.
#
#   bash sad2021tw/scripts/add-image.sh "path/to/picture.jpg" 2010-rocket-surgery
#   bash sad2021tw/scripts/add-image.sh "path/to/picture.jpg" 2010-rocket-surgery --dry-run
#
# The original stays where it is. A line in the list (LIST, below) says where
# that was. Anything uploaded is public straight away, so check it first:
# no names or faces of the kids, nothing private.
#
# Never reuse a name for a different picture. Browsers keep old copies for a
# long time (a year, see cache-control below), so a new picture needs a new name.

set -euo pipefail   # stop at the first error, an unset variable, or a failed pipe

original="${1:?Which picture? Give its path first.}"      # ${1:?...} = stop with this message if it's missing
name="${2:?What should it be called? For example 2009-motofone.}"
dry="${3:-}"                                              # ${3:-} = empty if you leave it off

BUCKET="images"
SITE="https://images.wjerk.shop"
export CLOUDFLARE_ACCOUNT_ID="04b8381616db8b4cf5ca0bac4f1f675a"   # the account named OOKB
export WRANGLER_HIDE_BANNER=true
DROPBOX="$HOME/Library/CloudStorage/Dropbox"
LIST="$DROPBOX/1 Work/images-wjerk-shop.txt"              # in Dropbox, so both computers share it

[ -f "$original" ] || { echo "Can't find: $original"; exit 1; }
[[ "$name" =~ ^[a-z0-9-]+$ ]] || { echo "Use only small letters, numbers and dashes in the name."; exit 1; }
if [ -f "$LIST" ] && grep -q "^$name |" "$LIST"; then     # -q = quiet, just answer yes or no
  echo "\"$name\" is taken. Try \"$name-2\"."; exit 1
fi

work="$(mktemp -d)"                 # a temporary folder...
trap 'rm -rf "$work"' EXIT          # ...deleted when the script ends, however it ends

# "600x900>" means: fit inside 600 by 900 pixels, but never make a smaller
# picture bigger. -colorspace sRGB turns print colors into screen colors.
# -auto-orient turns phone photos the right way up. -strip removes hidden
# details, such as where a photo was taken. [0] takes the first page or layer.
magick "${original}[0]" -auto-orient -colorspace sRGB -resize "600x900>"   -strip -quality 82 "$work/$name-small.webp"
magick "${original}[0]" -auto-orient -colorspace sRGB -resize "1600x1600>" -strip -quality 82 "$work/$name-large.webp"
ls -lh "$work" | awk 'NR>1 {print "  " $9 "  " $5}'       # show each file and its size

if [ "$dry" = "--dry-run" ]; then echo "Dry run: nothing uploaded."; exit 0; fi

for size in small large; do
  npx --yes wrangler r2 object put "$BUCKET/$name-$size.webp" --remote \
    --file "$work/$name-$size.webp" --content-type image/webp \
    --cache-control "public, max-age=31536000, immutable" > /dev/null
done

echo "$name | ${original/#$DROPBOX\//}" >> "$LIST"        # shorten the path if it's in Dropbox

echo
echo "Live now. Paste this, and write the alt text:"
echo
echo "<a href=\"$SITE/$name-large.webp\"><\$image source=\"$SITE/$name-small.webp\" alt=\"\"/></a>"

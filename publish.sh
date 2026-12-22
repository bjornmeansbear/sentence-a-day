#!/bin/bash
# The "shebang" — tells the OS to run this file with bash, so you can execute
# it directly (./publish.sh) instead of typing `bash publish.sh` every time.

set -e
# Abort the whole script the instant any command fails (non-zero exit code).
# Without this, bash just shrugs off a failure and keeps going to the next
# line — which is exactly how the old build.sh silently produced broken
# output for months. `set -e` turns "silent partial failure" into "loud stop".

cd "$(dirname "$0")"
# Run from the folder this script lives in, so `bash build.sh` and the
# sad2021tw/... paths below work no matter where you launched it from.

BJORNPAEDIA_DIR="${BJORNPAEDIA_DIR:-$HOME/Code/bjornpaedia}"
# Variable assignment with a fallback default: ${VAR:-default} means "use
# $BJORNPAEDIA_DIR if it's already set in the environment, otherwise use
# $HOME/Code/bjornpaedia". This lets you override the target repo location
# for one run without editing the script, e.g.:
#   BJORNPAEDIA_DIR=/some/other/path bash publish.sh

if [ ! -d "$BJORNPAEDIA_DIR" ]; then
  # `-d` tests "does this path exist AND is it a directory". `!` negates it.
  echo "bjornpaedia repo not found at $BJORNPAEDIA_DIR (set BJORNPAEDIA_DIR to override)"
  exit 1
  # Explicit non-zero exit — fail loudly with a clear reason rather than
  # letting later commands crash with a confusing "no such file" error.
fi

echo "== Building sad2021tw =="
bash build.sh
# Runs the whole other script as a subprocess. Because of `set -e` above, if
# build.sh exits non-zero (e.g. TiddlyWiki crashes mid-render), this script
# stops right here — nothing gets synced or published from a broken build.

echo "== Syncing static/ into $BJORNPAEDIA_DIR =="
rsync -av --delete sad2021tw/output/static/ "$BJORNPAEDIA_DIR/static/"
# rsync copies files, but smarter than `cp`: it only touches files that
# actually changed, and prints what it does.
#   -a  "archive" mode — recurse into subfolders, preserve timestamps/perms
#   -v  verbose — print each file as it's copied/deleted
#   --delete  remove files in the destination that no longer exist in the
#             source. This is what purges stale/renamed/newly-private
#             tiddler pages from bjornpaedia automatically.
# Trailing slashes on both paths matter: `static/` (with slash) means "the
# *contents* of this folder", not the folder itself.

echo "== Copying index.html =="
rm -f "$BJORNPAEDIA_DIR/static.html" "$BJORNPAEDIA_DIR/alltiddlers.html"
# These two used to be separate build outputs (a "live" interactive wiki
# homepage and a single-file all-tiddlers dump). Both embedded the full
# text of every tiddler with no way to exclude private/hide-tagged ones —
# confirmed leaking a private-tagged entry into the published site. They've
# been retired; this cleans up the stale copies already committed here so
# the leak doesn't linger in the working tree (its git history was scrubbed
# on 2026-10-08).
cp sad2021tw/output/index.html "$BJORNPAEDIA_DIR/"
cp sad2021tw/output/search.html "$BJORNPAEDIA_DIR/"
# search.html is where the sidebar search on every page lands (?q=word):
# the same search box and list as the homepage, without the rest of it.
# `index.html` is now rendered straight from the static (filtered) build —
# same private/hide exclusion as everything in static/. Plain `cp` because
# it's one file, always overwritten wholesale.

cp sad2021tw/output/404.html "$BJORNPAEDIA_DIR/"
# the list of pages for search engines, and the file that tells them where it is
cp sad2021tw/output/sitemap.xml sad2021tw/output/robots.txt "$BJORNPAEDIA_DIR/"
# GitHub Pages automatically serves a repo-root 404.html for any unresolved
# path — this is what turns a dead/TBA link into the custom "not written
# yet" page instead of GitHub's generic 404.

cp sad2021tw/output/favicon.svg sad2021tw/output/favicon.ico sad2021tw/output/apple-touch-icon.png "$BJORNPAEDIA_DIR/"
# The tab icon (SVG, plus an .ico fallback for older browsers) and the iOS
# home-screen icon. They sit at the repo root because every page links to them
# with an absolute path (/favicon.svg); the rsync --delete above only touches
# static/, so these are never wiped. build.sh puts them in output/ first.

echo "== Syncing vendor/ (list.min.js for homepage search) =="
mkdir -p "$BJORNPAEDIA_DIR/vendor"
# `mkdir -p` creates the directory if it doesn't exist yet, and does nothing
# (no error) if it already does — safe to run every time.
cp sad2021tw/output/vendor/list.min.js "$BJORNPAEDIA_DIR/vendor/"
# The homepage's search box (see IndexPageBody.tid) is powered by List.js,
# a small third-party library, referenced as <script src="vendor/list.min.js">.
# It used to live only in the bjornpaedia repo itself, with nothing in
# sentence-a-day to rebuild it from — vendoring it here and copying it on
# every publish means the search feature is no longer a step you'd have to
# remember to redo by hand if bjornpaedia were ever wiped and re-cloned.
# (build.sh copies it from sad2021tw/vendor/ into output/, so everything
# published comes out of the one output folder.)

cd "$BJORNPAEDIA_DIR"
# Switch the shell's working directory into the target repo. Every command
# from here on runs as if you'd `cd`'d there yourself in the terminal.

git add -A
# Stage every change in bjornpaedia — new files, edits, and deletions alike
# (the rsync --delete above already removed files on disk; `git add -A` is
# what tells git those removals should be part of the next commit).

echo
echo "== bjornpaedia git status =="
git status
# Print exactly what's about to be committed, so you can eyeball it before
# anything is written to git history or pushed anywhere.

if git diff --cached --quiet; then
  # `git diff --cached` compares what's staged against the last commit;
  # --quiet prints nothing and just reports "same" (success) or "different".
  # Same means this build matches what is already published, and asking git
  # to commit nothing would stop the script with an error.
  echo "Nothing changed since the last publish. Done."
  exit 0
fi

echo
read -p "Commit and push bjornpaedia? [y/N] " confirm
# `read -p "prompt" varname` prints the prompt and pauses the script,
# waiting for you to type a response and hit enter. Whatever you type gets
# stored in the shell variable $confirm. This is the script's only
# interactive moment — everything before it runs unattended.

if [[ "$confirm" =~ ^[Yy]$ ]]; then
  # `[[ ... =~ regex ]]` tests $confirm against a regular expression:
  #   ^        start of string
  #   [Yy]     a single "Y" or "y"
  #   $        end of string
  # So this matches only if you typed exactly "y" or "Y" — anything else
  # (blank, "n", "yes", a typo) falls through to the else branch, which is
  # the safe default given this step pushes to a public, deployed repo.
  git commit -m "Publish update from sentence-a-day"
  git push
  echo "Pushed. GitHub Pages will deploy bjornpaedia.wjerk.shop shortly."
else
  echo "Left uncommitted in $BJORNPAEDIA_DIR — review and commit manually when ready."
  # Nothing is lost here — `git add -A` already staged everything, so you
  # can inspect it (`git diff --cached`), amend the commit message, or just
  # come back and commit later.
fi

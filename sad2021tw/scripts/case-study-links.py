#!/usr/bin/env python3
"""Give each wiki tiddler a link to its Wjerk case study.

The pairing of case study and wiki page is written down in ONE place:
~/Code/a.wjerk.shop/connections.json. Each case study there can list tiddlers
under two keys:

  "tiddler"  the write-ups. Linked BOTH ways: the a.wjerk.shop build prints
             "Essay: ..." on the case study page, and this script links the
             tiddler back to the case study.
  "related"  pages that touch on the project. Linked ONE way: the tiddler
             points to the case study, and the case study page is unchanged.

This script reads that file and sets a `casestudy` field on each named
tiddler. A tiddler named under several case studies gets all of them:

    casestudy: [[Chair-ness at a.wjerk.shop|https://a.wjerk.shop/case-study-chairness]]

A tiddler that is no longer named anywhere in the file has its field removed,
so the file stays the single record of what is connected.

MetaInfoFields lists `casestudy`, so the field prints as a "Case study" row in
the top matter of the tiddler, in the wiki and on the published site.

So to connect a new pair: add the tiddler's title to connections.json, then
run this. Never type the field by hand; this script would overwrite it.
To disconnect one: take its title out of the file and run this again.

Run from the repo root:

    python3 sad2021tw/scripts/case-study-links.py            # make the changes
    python3 sad2021tw/scripts/case-study-links.py --dry-run  # only report

How it writes depends on whether the dev server is running, because the
server does not notice files changed underneath it (see
TIDDLYWIKI_CUSTOMIZATIONS.md):
  - server running -> ask the server to save the tiddler (its HTTP API)
  - server stopped -> edit the .tid file's header directly
"""
import html
import json
import os
import re
import sys

from tidfields import read_tid, server_running, server_titles_with_field, set_in_file, set_via_server, tiddler_files

WJERK = os.path.expanduser("~/Code/a.wjerk.shop")
SITE = "https://a.wjerk.shop"
FIELD = "casestudy"
DRY = "--dry-run" in sys.argv


def case_study_title(slug):
    """The case study's own name, read from the <h1> of its page."""
    path = os.path.join(WJERK, f"case-study-{slug}.html")
    if not os.path.exists(path):
        return None
    m = re.search(r"<h1>(.*?)</h1>", open(path, encoding="utf-8").read(), re.S)
    # the <h1> is HTML, so "&amp;" has to become "&" before it goes in the wiki
    return html.unescape(re.sub(r"<[^>]+>", "", m.group(1)).strip()) if m else slug


def wanted_links():
    """{tiddler title: field value} for every pairing in connections.json."""
    connections = json.load(open(os.path.join(WJERK, "connections.json"), encoding="utf-8"))
    out = {}
    for slug, entry in connections.items():
        if not isinstance(entry, dict):
            continue  # the _comment line
        titles = []
        for key in ("tiddler", "related"):
            value = entry.get(key, [])
            titles += value if isinstance(value, list) else [value]
        if not titles:
            continue  # a case study with no wiki pages yet
        name = case_study_title(slug)
        if name is None:
            print(f"  ! connections.json has '{slug}' but there is no case-study-{slug}.html")
            continue
        # Cloudflare serves the page without ".html" (the .html address redirects).
        link = f"[[{name} at a.wjerk.shop|{SITE}/case-study-{slug}]]"
        for title in titles:
            links = out.setdefault(title, [])
            if link not in links:
                links.append(link)
    # one field value per tiddler; several case studies are separated by commas
    return {title: ", ".join(links) for title, links in out.items()}


if __name__ == "__main__":
    links = wanted_links()
    live = server_running()
    print(f"{len(links)} tiddlers named in connections.json; writing via the {'running server' if live else 'tiddler files'}"
          + (" (dry run)" if DRY else ""))
    if live:
        write = lambda title, value: set_via_server(title, value, FIELD, DRY)
        linked_now = server_titles_with_field(FIELD)
    else:
        files = tiddler_files()
        write = lambda title, value: set_in_file(files.get(title), value, FIELD, DRY)
        linked_now = [t for t, path in files.items() if any(l.startswith(FIELD + ": ") for l in read_tid(path)[0])]
    notes = {"set": "linked", "missing": "NO SUCH TIDDLER - fix the title in connections.json"}
    for title, value in sorted(links.items()):
        result = write(title, value)
        if result != "same":
            print(f"  {notes[result]:16} {title}")
    stale = [t for t in linked_now if t not in links]
    for title in stale:
        write(title, None)
        print(f"  {'unlinked':16} {title}  (no longer in connections.json)")
    print(f"done: {len(links)} linked, {len(stale)} unlinked")

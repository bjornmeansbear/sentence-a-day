#!/usr/bin/env python3
"""Link each `Project: ...` tiddler to its project on the teaching site.

Notion's Course Projects database is the list. The teaching site syncs it into
~/Code/teaching-site/src/lib/data/projects.json, and this script reads that file.

A tiddler says which project it is about with one field, the project's slug:

    teaching-slug: reverse-storyboard

From that, this script writes the `teaching` field, which prints as a
"Teaching" row in the top matter:

    teaching: [[Reverse Storyboard at teaching.kristianbjornard.com|https://...]]

A project whose brief is on the site (src/projects/<slug>.md) links to its own
page. The rest link to their place in the A to Z list. So when a brief gets
added there, run this again and the link moves to it.

It also reports projects with no tiddler yet, and slugs that are no longer on
the site. Run from the repo root:

    python3 sad2021tw/scripts/teaching-links.py            # make the changes
    python3 sad2021tw/scripts/teaching-links.py --dry-run  # only report
"""
import json
import os
import sys

from tidfields import (read_tid, server_request, server_running, server_titles_with_field,
                       set_in_file, set_via_server, tiddler_files)

SITE = "https://teaching.kristianbjornard.com"
REPO = os.path.expanduser("~/Code/teaching-site")
DRY = "--dry-run" in sys.argv


def link(project):
    slug = project["slug"]
    has_page = os.path.exists(os.path.join(REPO, "src", "projects", slug + ".md"))
    url = f"{SITE}/projects/{slug}/" if has_page else f"{SITE}/projects/#{slug}"
    return f"[[{project['title']} at teaching.kristianbjornard.com|{url}]]"


if __name__ == "__main__":
    with open(os.path.join(REPO, "src", "lib", "data", "projects.json"), encoding="utf-8") as fh:
        projects = {p["slug"]: p for p in json.load(fh)}

    # {tiddler title: slug}, from whichever copy of the wiki is in charge
    slugs = {}
    if server_running():
        write = lambda title, value: set_via_server(title, value, "teaching", DRY)
        for title in server_titles_with_field("teaching-slug"):
            slugs[title] = server_request(title)["fields"]["teaching-slug"]
    else:
        files = tiddler_files()
        write = lambda title, value: set_in_file(files.get(title), value, "teaching", DRY)
        for title, path in files.items():
            for line in read_tid(path)[0]:
                if line.startswith("teaching-slug: "):
                    slugs[title] = line[len("teaching-slug: "):].strip()

    changed = 0
    for title, slug in sorted(slugs.items()):
        if slug not in projects:
            print(f"  NOT ON THE SITE  {title}  ({slug})")
            write(title, None)
        elif write(title, link(projects[slug])) == "set":
            changed += 1
    for slug in sorted(set(projects) - set(slugs.values())):
        print(f"  no tiddler yet   {projects[slug]['title']}  ({slug})")
    print(f"done: {len(slugs)} project tiddlers, {changed} links {'to change' if DRY else 'changed'}")

#!/usr/bin/env python3
"""Rebuild the "All Are.na Channels" tiddler and say what is new in it.

Run from the repo root (dev server stopped):

    python3 sad2021tw/scripts/channel-index.py --dry-run   # only report
    python3 sad2021tw/scripts/channel-index.py             # rewrite the tiddler

"New" means: linked now, but not in the tiddler as it was last committed.
That way you can run it several times before committing and get the same
answer each time. New channels are listed at the top and marked in the list.

Private channels never go in: both this repo and the site are public.
It also warns about any other tiddler that links to a private channel.

After " ::: " each line lists the wiki pages that go with that channel: pages
that link to it, and a page with the same name. A [[link]] you add there by
hand is kept.
"""
import importlib.util
import os
import re
import subprocess
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))

# mm-harvest.py already knows how to talk to Are.na (token, retries, rate
# limits). A file name with a "-" in it cannot be a plain `import`, so load it
# by path instead.
spec = importlib.util.spec_from_file_location("mm", os.path.join(HERE, "mm-harvest.py"))
mm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mm)

PATH = os.path.join(mm.TIDDLERS, "All Are.na Channels.tid")
# one channel line: * [[Title|https://www.are.na/owner/slug]] (12 blocks) ...
LINE = re.compile(r"^\* \[\[.*?\|https://www\.are\.na/[^/]+/([^\]]+)\]\] \(\d+ blocks\)(.*)$", re.M)


def all_channels():
    """Every channel you made, private ones included (we need them to check links)."""
    found, page = [], 1
    while True:
        data = mm.api(f"/v3/users/{mm.USER}/contents", type="Channel", per=100, page=page)
        found += data["data"]
        if not data["meta"]["has_more_pages"]:
            return found
        page += 1


def last_committed():
    """The tiddler as of the last commit: the thing "new" is measured against."""
    rel = os.path.relpath(PATH, mm.ROOT)
    return subprocess.run(["git", "-C", mm.ROOT, "show", f"HEAD:{rel}"],
                          capture_output=True, text=True, check=True).stdout


def private_links(private):
    """(tiddler, slug) for each link to one of your private channels."""
    bad = []
    for name in sorted(os.listdir(mm.TIDDLERS)):
        if not name.endswith(".tid"):
            continue
        text = open(os.path.join(mm.TIDDLERS, name), encoding="utf-8", errors="replace").read()
        for slug in re.findall(r"are\.na/[\w-]+/([\w-]+)", text):
            if slug in private:
                bad.append((name, slug))
    return bad


def plain_name(title):
    """"Circular Economy" and "circular-economy" both become "circulareconomy"."""
    return re.sub(r"[^a-z0-9]", "", title.lower())


def wiki_pages():
    """What the site publishes: (titles, channel slug -> titles linking to it)."""
    titles, links = set(), {}
    for name in os.listdir(mm.TIDDLERS):
        if not name.endswith(".tid") or name.startswith("$__"):
            continue
        text = open(os.path.join(mm.TIDDLERS, name), encoding="utf-8", errors="replace").read()
        head = text.replace("\r\n", "\n").split("\n\n", 1)[0]
        fields = dict(l.split(": ", 1) for l in head.splitlines() if ": " in l)
        title, tags = fields.get("title", ""), fields.get("tags", "")
        if not title or title.startswith(".") or re.search(r"\b(hide|private)\b", tags):
            continue
        titles.add(title)
        # the index and the monthly issues link to hundreds of channels: not useful here
        if title != "All Are.na Channels" and not title.startswith("MM:"):
            for slug in re.findall(r"are\.na/[\w-]+/([\w-]+)", text):
                links.setdefault(slug, set()).add(title)
    return titles, links


def main():
    mm.TOKEN = mm.token()
    channels = all_channels()
    private = {c["slug"] for c in channels if c["visibility"] == "private"}
    shown = sorted((c for c in channels if c["slug"] not in private), key=lambda c: c["title"].casefold())

    old_text = last_committed()
    old = dict(LINE.findall(old_text))  # slug -> whatever followed "(n blocks)"
    # the header says "(As of 0YYYYMMDDHHMM)": pick out the date
    as_of = datetime.strptime(re.search(r"As of 0(\d{8})", old_text).group(1), "%Y%m%d")
    since, since_iso = as_of.strftime("%B %-d, %Y"), as_of.strftime("%Y-%m-%d")

    titles, links = wiki_pages()
    by_name = {plain_name(t): t for t in sorted(titles) if plain_name(t)}

    def line(c, flag=""):
        before = old.get(c["slug"], "")
        by_hand = re.findall(r"\[\[([^\]|]+)\]\]", before.partition(" ::: ")[2])
        pages = set(links.get(c["slug"], ())) | {t for t in by_hand if t in titles}
        same = by_name.get(plain_name(c["title"]))
        if same:
            pages.add(same)
        note = " ::: " + ", ".join(f"[[{t}]]" for t in sorted(pages, key=str.casefold)) if pages else ""
        closed = " [closed]" if c["visibility"] == "closed" else ""
        url = f"https://www.are.na/{c['owner']['slug']}/{c['slug']}"
        return f"* [[{mm.safe(c['title'], 200)}|{url}]] ({c['counts']['blocks']} blocks){closed}{flag}{note}"

    new = [c for c in shown if c["slug"] not in old]
    made = [c for c in new if c["created_at"][:10] > since_iso]
    opened = [c for c in new if c not in made]
    gone = sorted(set(old) - {c["slug"] for c in shown})

    print(f"{len(shown)} channels listed, {len(private)} private left out")
    for label, group in (("made since " + since, made), ("older, newly listed", opened)):
        print(f"\n{label} ({len(group)}):")
        for c in group:
            print(f"  {c['title']}  [{c['visibility']}, {c['counts']['blocks']}]")
    print(f"\ndropped, now private / renamed / deleted ({len(gone)}): {', '.join(gone)}")
    bad = private_links(private)
    print(f"\nlinks to private channels in tiddlers: {bad or 'none'}")
    if "--dry-run" in sys.argv:
        return

    if subprocess.run(["pgrep", "-f", "tiddlywiki sad2021tw"], capture_output=True).returncode == 0:
        sys.exit("The dev server is running and would not see this file. Stop it, then run this again.")
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S")
    head = open(PATH, encoding="utf-8").read().split("\n\n", 1)[0]
    head = re.sub(r"^modified: \d+", f"modified: {stamp}000", head, flags=re.M)
    out = [f"A generated index of {len(shown)} Are.na channels, sorted alphabetically (private ones left out). "
           f"Fetched via the Are.na v3 API. (As of 0{stamp[:12]})", ""]
    if new:
        out += [f"! New since {since} ({len(new)})", ""]
        for label, group in (("Started since then", made), ("Older, newly listed here", opened)):
            if group:
                out += [f"!! {label} ({len(group)})", ""] + [line(c) for c in group] + [""]
    out += ["! All channels", ""] + [line(c, " ''new''" if c in new else "") for c in shown]
    open(PATH, "w", encoding="utf-8").write(head + "\n\n" + "\n".join(out) + "\n")
    print("\nwrote", os.path.relpath(PATH, mm.ROOT))


if __name__ == "__main__":
    main()

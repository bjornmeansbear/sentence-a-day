#!/usr/bin/env python3
"""Link the wiki and the library (library.wjerk.shop) both ways.

The library's catalog, ~/Code/library/src/lib/data/library.json, is matched
against the wiki once, here, and the matches go two places:

  - the wiki: a `library` field on each matched tiddler, which prints as a
    "Library" row in its top matter (MetaInfoFields lists it).
      a book or album   [[On my shelf at library.wjerk.shop|https://library.wjerk.shop/book/how-buildings-learn-...]]
                        (two editions: [[2008 edition at library.wjerk.shop|…]], [[2015 edition …|…]])
      a person          [[3 books at library.wjerk.shop|https://library.wjerk.shop/?author=Stewart%20Brand]]
  - the library: ~/Code/library/data/bjornpaedia.json, {book id: address of
    the published page}, which the library's sync reads to put a bjornpaedia link
    on each book. Only pages that are live in ~/Code/bjornpaedia/static/ go in,
    so a tiddler tagged private or hide is never linked to.

How a book finds its tiddler: a tiddler tagged Source, Book or Album whose
isbn, isbn-13 or isbn-10 matches the book's; failing that, the same title
(ignoring "The"/"A"/"An", case and punctuation; one side may drop its
subtitle, not both) and, when both name authors, an author surname in common. A person is a tiddler tagged
Author or People Doing People Things whose title is the author's name.

A tiddler matched by title alone gets the library's ISBN in its `isbn`
field, when it has none, so the match is certain from then on (with two
editions on the shelf, the newer one's).

Never type the `library` field by hand; this script would overwrite it. A tiddler that
no longer matches has its field removed.

Run from the repo root, after the library's sync or a new tiddler:

    python3 sad2021tw/scripts/library-links.py            # make the changes
    python3 sad2021tw/scripts/library-links.py --dry-run  # only report

The library picks up a changed bjornpaedia.json at its next sync: commit and
push it there (the nightly sync runs on GitHub), or run `npm run sync`.
Publish the wiki first if the pages are new, so they're live to link to.
"""
import json
import os
import re
import sys
import unicodedata
import urllib.parse
import urllib.request
from collections import defaultdict

from tidfields import read_tid, server_running, server_titles_with_field, set_in_file, set_via_server, tiddler_files, API

LIBRARY = os.path.expanduser(os.environ.get("LIBRARY_DIR", "~/Code/library"))
BJORNPAEDIA = os.path.expanduser(os.environ.get("BJORNPAEDIA_DIR", "~/Code/bjornpaedia"))
SITE = "https://library.wjerk.shop"
WIKI = "https://bjornpaedia.wjerk.shop"
FIELD = "library"
DRY = "--dry-run" in sys.argv
WORKS = {"Source", "Book", "Album"}
PEOPLE = {"Author", "People Doing People Things"}


# --- reading both sides ------------------------------------------------------

def tags_of(value):
    """TiddlyWiki's tag list: words, with [[two words]] kept together."""
    return {a or b for a, b in re.findall(r"\[\[(.*?)\]\]|(\S+)", value or "")}


def wiki_tiddlers(live):
    """Every tiddler's header fields, from the server or the .tid files."""
    if live:
        return json.load(urllib.request.urlopen(API.rstrip("/") + ".json", timeout=20))
    out = []
    for title, path in tiddler_files().items():
        fields = {}
        for line in read_tid(path)[0]:
            key, sep, value = line.partition(": ")
            if sep:
                fields[key] = value
        out.append(fields)
    return out


def published():
    """{title: address} for every page live on bjornpaedia. The files in
    static/ carry percent-encoded names, so the address encodes them again
    (the same as the site's own homepage links)."""
    folder = os.path.join(BJORNPAEDIA, "static")
    return {urllib.parse.unquote(name[:-5]): f"{WIKI}/static/{urllib.parse.quote(name, safe='')}"
            for name in os.listdir(folder) if name.endswith(".html")}


# --- matching ------------------------------------------------------------------

def plain(text):
    text = unicodedata.normalize("NFKD", text or "")
    return "".join(c for c in text if not unicodedata.combining(c)).lower()


def title_key(title, short=False):
    """A title for matching: no leading article, case or punctuation; with
    short=True, also cut at the subtitle."""
    t = plain(title)
    if short:
        t = t.split(":")[0]
    t = re.sub(r"^(the|a|an)\s+", "", t.strip())
    return re.sub(r"[^a-z0-9]+", "", t)


def title_keys(title):
    """The keys a title is filed under: whole, and without its subtitle."""
    return {title_key(title), title_key(title, short=True)}


def name_key(name):
    """A name for matching, without initials: "Donald A. Norman" and
    "Donald Norman" are one person."""
    return " ".join(w for w in re.sub(r"[^a-z]+", " ", plain(name)).split() if len(w) > 1)


def surnames(names):
    return {name_key(n).split()[-1] for n in names if name_key(n)}


def isbn13(value):
    d = re.sub(r"[^0-9Xx]", "", value or "").upper()
    if len(d) == 13:
        return d
    if len(d) == 10:
        core = "978" + d[:9]
        check = (10 - sum(int(c) * (1 if i % 2 == 0 else 3) for i, c in enumerate(core)) % 10) % 10
        return core + str(check)
    return None


def match_books(books, tiddlers):
    """{tiddler title: [books]}, and a list of books matched on title alone."""
    works = [t for t in tiddlers if tags_of(t.get("tags")) & WORKS]
    by_isbn, by_title = defaultdict(list), defaultdict(list)
    for t in works:
        for f in ("isbn", "isbn-13", "isbn-10"):
            if isbn13(t.get(f)):
                by_isbn[isbn13(t.get(f))].append(t)
        by_title[title_key(t["title"])].append(t)       # filed whole; matched whole or short
    out, title_only = defaultdict(list), []
    for b in books:
        found = {t["title"] for i in (b.get("isbn13"), b.get("isbn10")) for t in by_isbn.get(isbn13(i), [])}
        if not found:
            # One side's whole title against the other's, with or without its
            # subtitle: "Cradle to Cradle" finds "Cradle to Cradle: Remaking…",
            # but two short titles never meet ("The Debate: …" ≠ "Debate: …").
            candidates = {id(t): t for k in title_keys(b["title"]) for t in by_title.get(k, [])}
            candidates.update({id(t): t for t in works
                               if title_key(t["title"], short=True) == title_key(b["title"])})
            for t in candidates.values():
                theirs = re.findall(r"\[\[(.*?)\]\]", t.get("author", "")) or [t.get("author", "")]
                if not (surnames(b["authors"]) and surnames(theirs)) or surnames(b["authors"]) & surnames(theirs):
                    found.add(t["title"])
            if found:
                title_only.append((b, sorted(found)))
        for title in found:
            out[title].append(b)
    return out, title_only


def match_people(books, tiddlers):
    """{tiddler title: (author name as the library spells it, number of books)}."""
    people = {name_key(t["title"]): t["title"] for t in tiddlers if tags_of(t.get("tags")) & PEOPLE}
    count, spelled = defaultdict(int), {}
    for b in books:
        for a in b["authors"]:
            if name_key(a) in people:
                count[name_key(a)] += 1
                spelled.setdefault(name_key(a), a)
    return {people[k]: (spelled[k], n) for k, n in count.items()}


# --- writing ---------------------------------------------------------------------

def isbn_fills(title_only, book_matches, tiddlers):
    """{tiddler title: ISBN} for each tiddler matched to a library book by
    title alone that has no ISBN of its own: the library's ISBN goes in, so
    the match is certain from then on. When the shelf has two editions, the
    newer one's: it's the one a reader can more easily find."""
    fields = {t["title"]: t for t in tiddlers}
    fills = {}
    for _, titles in title_only:
        for title in titles:
            t = fields[title]
            if any(isbn13(t.get(f)) for f in ("isbn", "isbn-13", "isbn-10")):
                continue
            editions = [b for b in book_matches[title] if b.get("isbn13") or b.get("isbn10")]
            if editions:
                newest = max(editions, key=lambda b: b.get("year") or "")
                fills[title] = newest.get("isbn13") or newest.get("isbn10")
    return fills


def field_values(book_matches, people_matches):
    values = {}
    for title, books in book_matches.items():
        # the row sits on the book's own page, so it needn't name the book;
        # two editions are told apart by year
        if len(books) == 1:
            labels = ["On my shelf at library.wjerk.shop"]
        else:
            books = sorted(books, key=lambda b: b.get("year") or "")
            labels = [f"{b.get('year') or f'Copy {i + 1}'} edition at library.wjerk.shop" for i, b in enumerate(books)]
        values[title] = ", ".join(f"[[{label}|{SITE}/book/{b['slug']}]]" for label, b in zip(labels, books))
    for title, (name, n) in people_matches.items():
        if title not in values:     # a tiddler that's both: the book wins
            what = "1 book" if n == 1 else f"{n} books"
            values[title] = f"[[{what} at library.wjerk.shop|{SITE}/?author={urllib.parse.quote(name)}]]"
    return values


def library_file(book_matches, live_pages):
    links = {}
    for title, books in sorted(book_matches.items()):
        if title in live_pages:
            for b in books:
                links[b["id"]] = live_pages[title]     # the Notion id: a slug can change, the id can't
    return {"_comment": "Written by sentence-a-day/sad2021tw/scripts/library-links.py: each book's page on "
                        "bjornpaedia.wjerk.shop, by the book's Notion id. Don't edit by hand; run that script again.",
            "books": dict(sorted(links.items()))}


if __name__ == "__main__":
    catalog = json.load(open(os.path.join(LIBRARY, "src/lib/data/library.json"), encoding="utf-8"))
    books = catalog["books"]
    live = server_running()
    tiddlers = wiki_tiddlers(live)
    book_matches, title_only = match_books(books, tiddlers)
    people_matches = match_people(books, tiddlers)
    values = field_values(book_matches, people_matches)
    live_pages = published()

    print(f"{len(books)} library books, {len(tiddlers)} tiddlers; writing via the "
          f"{'running server' if live else 'tiddler files'}" + (" (dry run)" if DRY else ""))
    if live:
        write = lambda title, value: set_via_server(title, value, FIELD, DRY)
        linked_now = server_titles_with_field(FIELD)
    else:
        files = tiddler_files()
        write = lambda title, value: set_in_file(files.get(title), value, FIELD, DRY)
        linked_now = [t for t, path in files.items() if any(l.startswith(FIELD + ": ") for l in read_tid(path)[0])]
    for title, value in sorted(values.items()):
        if write(title, value) != "same":
            print(f"  {'linked':10} {title}")
    stale = [t for t in linked_now if t not in values]
    for title in stale:
        write(title, None)
        print(f"  {'unlinked':10} {title}  (no longer matches a library book)")
    fills = isbn_fills(title_only, book_matches, tiddlers)
    for title, isbn in sorted(fills.items()):
        if (set_via_server(title, isbn, "isbn", DRY) if live else set_in_file(files.get(title), isbn, "isbn", DRY)) != "same":
            print(f"  {'isbn':10} {title}  <-  {isbn}  (matched by title; from the library)")
    no_isbn = [(b, found) for b, found in title_only if not any(t in fills for t in found)]
    for b, found in no_isbn:
        print(f"  {'by title':10} {b['title']}  ->  {', '.join(found)}  (no ISBN on either side; check it)")

    out = library_file(book_matches, live_pages)
    unpublished = sorted(t for t in book_matches if t not in live_pages)
    path = os.path.join(LIBRARY, "data", "bjornpaedia.json")
    if not DRY:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(json.dumps(out, indent="\t", ensure_ascii=False) + "\n")
    print(f"done: {len(book_matches)} book tiddlers and {len(people_matches)} people linked, "
          f"{len(stale)} unlinked; {len(out['books'])} library books get a bjornpaedia link"
          + (f" ({len(unpublished)} matched tiddlers aren't published: {', '.join(unpublished)})" if unpublished else "")
          + ("" if DRY else f"\n-> {path}"))

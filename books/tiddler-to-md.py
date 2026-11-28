#!/usr/bin/env python3
"""Copy tiddlers out of the wiki as Markdown, for a Bjook paper to pull in.

A Bjook newspaper reads running text from Markdown files
(<article data-md="text/essay.md">). The wiki keeps its writing in
TiddlyWiki's own markup (WikiText). This script reads each named tiddler's
.tid file and writes a .md copy, translating the handful of WikiText marks
that show up in essays:

    [[Title]] / [[text|Title]]   -> just the text (a printed page can't link)
    //italic//                   -> *italic*
    ''bold''                     -> **bold**
    !! Heading                   -> ## Heading
    * bullet / # numbered        -> - bullet / 1. numbered
    <<macros>> and {{transclusions}} are dropped, with a note left in an
    HTML comment so you can see what was there.

The wiki stays the source. Re-run this after editing a tiddler; it overwrites
the .md copy every time, so edit in the wiki, not here.

    python3 books/tiddler-to-md.py books/the-libre-designer/text "How Bazaar" "Free Means Freedom"
"""
import re
import sys
from pathlib import Path

TIDDLERS = Path(__file__).resolve().parent.parent / "sad2021tw" / "tiddlers"


_index = None


def find(title):
    """The .tid file whose title: line matches. File names mangle / ? : etc.,
    so the title has to be read from inside each file. That happens once, on
    the first call, and the answer is kept in _index."""
    global _index
    if _index is None:
        _index = {}
        for path in TIDDLERS.glob("*.tid"):
            with path.open(encoding="utf-8", errors="replace") as fh:
                for line in fh:
                    if line.strip() == "":
                        break          # end of the header
                    if line.startswith("title: "):
                        _index[line[7:].strip()] = path
    return _index.get(title)


def body_of(title):
    path = find(title)
    if not path:
        return None
    _, _, body = path.read_text(encoding="utf-8").replace("\r\n", "\n").partition("\n\n")
    # a wiki page's "See also" list is navigation, not text to print
    return re.split(r"^!+\s*See also", body, flags=re.M | re.I)[0].strip()


def to_markdown(text):
    # {{Title}} shows another tiddler's text in place. Paste that text in
    # (one level deep), so the printed page has it too.
    text = re.sub(r"\{\{([^}|]+)\}\}",
                  lambda m: body_of(m.group(1).strip()) or m.group(0), text)
    # <<< ... <<< is a WikiText quote block; Markdown marks each line with >.
    # A line after the closing <<< is the citation, so it stays in the quote.
    def quote(m):
        lines = m.group(1).strip("\n").split("\n")
        cite = m.group(2).strip()
        if cite:
            lines += ["", "— " + cite]
        return "\n".join("> " + l if l else ">" for l in lines) + "\n"
    text = re.sub(r"^<<<\s*\n(.*?)\n<<<([^\n]*)$", quote, text, flags=re.M | re.S)
    text = re.sub(r"\[\[([^\]|]+)\|[^\]]+\]\]", r"\1", text)      # [[text|Title]]
    text = re.sub(r"\[\[([^\]]+)\]\]", r"\1", text)                # [[Title]]
    # //italic//, but not the // in https://, which follows a colon
    text = re.sub(r"(?<!:)//(.+?)(?<!:)//", r"*\1*", text)
    text = re.sub(r"''(.+?)''", r"**\1**", text)                   # ''bold''
    # Lists before headings: "! Heading" becomes "# Heading", which the
    # numbered-list rule would otherwise turn into "1. Heading".
    text = re.sub(r"^\*\s+", "- ", text, flags=re.M)
    text = re.sub(r"^#\s+", "1. ", text, flags=re.M)                # numbered list
    text = re.sub(r"^(!+)\s*", lambda m: "#" * len(m.group(1)) + " ", text, flags=re.M)
    text = re.sub(r"<<[^>]*>>", lambda m: f"<!-- dropped: {m.group(0)} -->", text)
    text = re.sub(r"\{\{[^}]*\}\}", lambda m: f"<!-- dropped: {m.group(0)} -->", text)
    return text.strip() + "\n"


if len(sys.argv) < 3:
    sys.exit(__doc__)

out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
for title in sys.argv[2:]:
    body = body_of(title)
    if body is None:
        print(f"not found  {title}")
        continue
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    (out / f"{slug}.md").write_text(to_markdown(body), encoding="utf-8")
    print(f"wrote      {slug}.md  ({len(body.split())} words)  from {find(title).name}")

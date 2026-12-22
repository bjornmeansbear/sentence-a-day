#!/usr/bin/env python3
"""Make the built site readable to search engines and link previews.

build.sh runs this on sad2021tw/output/ after TiddlyWiki has written it:

  1. Titles. TiddlyWiki titles every page "Name: Bjornpaedia — <the whole site
     subtitle>". That becomes "Name · Bjørnpaedia".
  2. Summaries. Adds the short description shown under a search result or a
     shared link: the page's Summary field, or else its first sentences.
  3. sitemap.xml and robots.txt, so search engines can find every page that
     has something on it.

It only edits the built files, never a tiddler.
"""
import html
import os
import re
import urllib.parse

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "output")
SITE = "https://bjornpaedia.wjerk.shop"
# The homepage's own title and summary. Edit these two to change them.
HOME_TITLE = "Bjørnpaedia: Kristian Bjørnard on design and sustainability"
HOME_SUMMARY = ("Kristian Bjørnard's notes, essays and research on sustainability, "
                "circular design, open-source practice and design education.")
LENGTH = 155  # about as much as a search result shows


def text_of(fragment):
    """HTML to plain text on one line."""
    fragment = re.sub(r"<(script|style)\b.*?</\1>", " ", fragment, flags=re.S)
    # a space where one block ends and the next begins, nothing for inline tags
    fragment = re.sub(r"</(p|li|h\d|div|tr|blockquote)>|<br\s*/?>", " ", fragment)
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", fragment)).split())


def summary_of(page):
    field = re.search(r'<div class="key">Summary</div>\s*<div class="value">(.*?)</div>', page, re.S)
    if field:
        return text_of(field.group(1))
    start = page.find('class="tc-tiddler-body')
    if start < 0:
        return ""
    body = page[page.index(">", start) + 1:]
    # stop where the tiddler ends: the link lists and sidebar come after it
    body = re.split(r'<div class="(?:linkExplorer|tagExplorer)|</section>|<!-- KB Additions', body)[0]
    # tag pages list their notes in the body; the list makes a poor summary
    return text_of(body).split("Tagged with")[0].strip()


def shorten(text):
    if len(text) <= LENGTH:
        return text
    return text[:LENGTH].rsplit(" ", 1)[0].rstrip(",;:") + "…"


def main():
    listed, described = [], 0
    for folder, _, files in os.walk(OUT):
        for name in sorted(files):
            if not name.endswith(".html"):
                continue
            path = os.path.join(folder, name)
            rel = os.path.relpath(path, OUT).replace(os.sep, "/")
            page = open(path, encoding="utf-8").read()
            found = re.search(r"<title>(.*?)</title>", page, re.S)
            if not found:
                continue
            title = html.unescape(found.group(1)).split(": Bjornpaedia — ")[0].strip()
            if rel == "index.html":
                title, summary = HOME_TITLE, HOME_SUMMARY
            else:
                summary = shorten(summary_of(page)) if rel.startswith("static/") else ""
                if "Bjørnpaedia" not in title:
                    title = f"{title} · Bjørnpaedia"
            head = f"<title>{html.escape(title)}</title>\n<meta property=\"og:title\" content=\"{html.escape(title)}\">"
            if summary:
                described += 1
                head += (f"\n<meta name=\"description\" content=\"{html.escape(summary)}\">"
                         f"\n<meta property=\"og:description\" content=\"{html.escape(summary)}\">")
            page = page[:found.start()] + head + page[found.end():]
            open(path, "w", encoding="utf-8").write(page)
            # empty pages, search and "not found" are no use in search results
            if summary:
                address = "" if rel == "index.html" else "static/" + urllib.parse.quote(name, safe="")
                listed.append(f"{SITE}/{address}")

    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                 '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                 + "".join(f"<url><loc>{html.escape(u)}</loc></url>\n" for u in sorted(listed))
                 + "</urlset>\n")
    with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as fh:
        fh.write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    print(f"Search engines: {described} pages given a summary, {len(listed)} in sitemap.xml")


if __name__ == "__main__":
    main()

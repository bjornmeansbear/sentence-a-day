#!/usr/bin/env python3
"""After the sheets render: mark links by kind, draw each page's neighbor
graph, strip template whitespace. Reads tags straight from the .tid files.

Usage: python3 sheets-post.py <tiddlers dir> <output/sheets dir>
"""
import glob, html, math, os, re, sys
from urllib.parse import unquote

TIDDLERS, OUT = sys.argv[1], sys.argv[2]

# Which tag makes a link a mark, and which color: edit $:/wjerk/sheets/marks
# in the wiki ("Tag: mark", first match wins, top to bottom). Marks:
# quote yellow-2, term gray-2, person orange-2, object cornflower-2,
# principle green-3, question purple-3, album red-3 (ruled 2026-12-07).
MARKS_TID = os.path.join(TIDDLERS, '$__wjerk_sheets_marks.tid')
ORDER, MARK = [], {}
for line in open(MARKS_TID, encoding='utf-8').read().split('\n\n', 1)[1].splitlines():
    if ':' in line:
        tag, mark = (x.strip() for x in line.split(':', 1))
        ORDER.append(tag); MARK[tag] = mark

def tags_of(field):
    return [a or b for a, b in re.findall(r'\[\[(.*?)\]\]|(\S+)', field)]

kind = {}
for f in glob.glob(os.path.join(TIDDLERS, '*.tid')):
    head = open(f, encoding='utf-8', errors='ignore').read().split('\n\n', 1)[0]
    t = re.search(r'^title: (.*)$', head, re.M)
    g = re.search(r'^tags: (.*)$', head, re.M)
    if not t or not g:
        continue
    tags = tags_of(g.group(1))
    for k in ORDER:
        if k in tags:
            kind[t.group(1).strip()] = MARK[k]
            break

def title_of(href):
    return unquote(unquote(href[:-5])) if href.endswith('.html') else None

A = re.compile(r'<a class="tc-tiddlylink tc-tiddlylink-resolves" href="([^"]+)">(.*?)</a>', re.S)

def mark_links(body):
    def sub(m):
        k = kind.get(title_of(m.group(1)) or '')
        if not k:
            return m.group(0)
        return (f'<a class="tc-tiddlylink tc-tiddlylink-resolves mark m-{k}" href="{m.group(1)}">'
                f'{m.group(2)}<span class="vh"> ({k})</span></a>')
    return A.sub(sub, body)

def graph(page):
    m = re.search(r'<div class="graph" data-title="([^"]*)"></div>\s*<ul[^>]*graph-source[^>]*>(.*?)</ul>', page, re.S)
    if not m:
        return page
    me = html.unescape(m.group(1))
    items = re.findall(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>\s*<small>(.*?)</small>', m.group(2), re.S)
    items = [(h, l, r) for h, l, r in items]
    total = len(items)
    dated = re.compile(r'^0\d{14}')
    named = [i for i in items if not dated.match(html.unescape(re.sub('<[^>]+>', '', i[1])))]
    items = sorted(named, key=lambda i: i[2] != 'both ways')[:10]
    if not items:
        return page.replace(m.group(0), '', 1)
    W, H, cx, cy, r = 360, 220, 180, 110, 72
    parts = []
    for n, (href, label, rel) in enumerate(items):
        a = -math.pi / 2 + 2 * math.pi * n / max(len(items), 1)
        x, y = cx + r * math.cos(a), cy + r * 0.85 * math.sin(a)
        text = html.unescape(re.sub('<[^>]+>', '', re.sub(r'<span class="vh">.*?</span>', '', label)))
        short = text if len(text) <= 14 else text[:13].rstrip() + '…'
        ty = y - 10 if y < cy else y + 18
        anchor = 'middle' if abs(x - cx) < 20 else ('end' if x < cx else 'start')
        tx = x if anchor == 'middle' else (x - 9 if x < cx else x + 9)
        if anchor != 'middle':
            ty = y + 4
        parts.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.0f}" y2="{y:.0f}"/>')
        k = kind.get(title_of(href) or '')
        cls = f' class="n-{k}"' if k else ''
        parts.append(f'<a href="{href}"><circle{cls} cx="{x:.0f}" cy="{y:.0f}" r="6"/>'
                     f'<text x="{tx:.0f}" y="{ty:.0f}" text-anchor="{anchor}">{html.escape(short)}</text></a>')
    lines = [p for p in parts if p.startswith('<line')]
    nodes = [p for p in parts if p.startswith('<a')]
    note = f'{html.escape(me)} and {len(items)} of its {total} neighbors (dated journal entries left out). All are listed below.'
    svg = (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{note}">'
           + ''.join(lines) + f'<circle class="me" cx="{cx}" cy="{cy}" r="9"/>' + ''.join(nodes) + '</svg>')
    return page.replace(m.group(0), f'<div class="graph">{svg}</div>', 1)

DATED_LI = re.compile(r'<li[^>]*>\s*<a [^>]*>\s*0\d{14}', re.S)

def dated_last(page):
    # Journal entries titled by date crowd the Inbound and Outbound runs: put them last.
    def fix(m):
        items = re.findall(r'<li.*?</li>', m.group(2), re.S)
        items = [i for i in items if not DATED_LI.match(i)] + [i for i in items if DATED_LI.match(i)]
        return m.group(1) + ''.join(items) + m.group(3)
    return re.sub(r'(<ul class="links">)(.*?)(</ul>)', fix, page, flags=re.S)

def squeeze(page):
    out, keep = [], False
    for part in re.split(r'(<pre[\s>].*?</pre>)', page, flags=re.S):
        out.append(part if part.startswith('<pre') else re.sub(r'\n\s+', '\n', part))
    return ''.join(out)

for f in glob.glob(os.path.join(OUT, '*.html')):
    p = open(f, encoding='utf-8').read()
    # Colors are flags wherever a page appears (ruled 2026-12-07): body, Tagged,
    # Inbound, Outbound. Not the edges or tags, which carry their own color.
    p = re.sub(r'(<div class="card-cols">)(.*?)(</article>)',
               lambda m: m.group(1) + mark_links(m.group(2)) + m.group(3), p, count=1, flags=re.S)
    p = graph(p)
    p = dated_last(p)
    p = re.sub(r'(<span>|<small>|class="date">)(\d{4,}) pages', lambda m: f'{m.group(1)}{int(m.group(2)):,} pages', p)
    p = squeeze(p)
    open(f, 'w', encoding='utf-8').write(p)
print(f'sheets-post: {len(glob.glob(os.path.join(OUT, "*.html")))} pages, {len(kind)} titles with a kind')

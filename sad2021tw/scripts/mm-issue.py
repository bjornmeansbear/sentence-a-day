#!/usr/bin/env python3
"""Make a Miscellaneous Materials issue from the Are.na channel "MM: Next".

All month: connect good things to "MM: Next" and, in the block's description,
add a line that starts with "Why:" and says why you saved it.

    Why: The best explanation of entropy I've seen, and it's about a kitchen.

Are.na often fills a link's description with the website's own blurb. The
"Why:" is how this script tells your words from theirs, so only your words go
in the issue. A plain text block in the channel goes in as a paragraph, and
one that starts with "#" becomes a heading for whatever comes after it:

    # The web is enough

Everything goes in the issue in the order it has in the channel.

Then, from the repo root:

  1. python3 sad2021tw/scripts/mm-issue.py check
         Shows what is waiting and which items have no "Why:" yet.
         Changes nothing.

  2. python3 sad2021tw/scripts/mm-issue.py make
         Makes a public Are.na channel for the issue, moves the items there
         from "MM: Next", and writes the wiki page "MM: MM053 (0YYYYMMDD)".
         Open that page and replace the line in (( )) with your opening.

  3. python3 sad2021tw/scripts/mm-issue.py email
         Turns that page into a DRAFT in Buttondown. Run it again after an
         edit and it updates the same draft. It never sends anything:
         you read it in Buttondown and press send there.

Needs two keys in .env at the repo root (git ignores that file):
ARENA_ACCESS_TOKEN and, for step 3, BUTTONDOWN_TOKEN.
"""
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime

from tidfields import (now, read_tid, server_request, server_running, set_in_file,
                       set_via_server, tiddler_files, TIDDLERS)

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
USER = "bjornmeansbear"
NEXT = "MM: Next"
OPENING = "((Write two or three sentences here. What were you thinking about this month?))"
CO2 = "https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_daily_mlo.csv"
CO2_PAGE = "https://gml.noaa.gov/ccgg/trends/monthly.html"


# --- talking to the two services --------------------------------------------

def key(name):
    with open(os.path.join(ROOT, ".env"), encoding="utf-8") as fh:
        for line in fh:
            if line.strip().startswith(name + "="):
                value = line.split("=", 1)[1].strip().strip("'\"")
                if value:
                    return value
    sys.exit(f"No {name} in .env (is the file saved?)")


def request(url, auth, method="GET", data=None):
    """One request. Waits and tries again when the service says "slow down"."""
    for attempt in range(6):
        req = urllib.request.Request(
            url, method=method, data=json.dumps(data).encode() if data is not None else None,
            headers={"Authorization": auth, "Content-Type": "application/json",
                     "Accept": "application/json", "User-Agent": "mm-issue/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                body = resp.read()
                return json.loads(body) if body else {}
        except urllib.error.HTTPError as err:
            if err.code != 429 or attempt == 5:
                raise
            time.sleep(int(err.headers.get("Retry-After") or 0) or 10 * (attempt + 1))


def arena(path, method="GET", data=None):
    return request("https://api.are.na/v3" + path, "Bearer " + key("ARENA_ACCESS_TOKEN"), method, data)


def buttondown(path, method="GET", data=None):
    return request("https://api.buttondown.com/v1" + path, "Token " + key("BUTTONDOWN_TOKEN"), method, data)


# --- reading "MM: Next" ------------------------------------------------------

def slug(title):
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def channel(title):
    """The channel with this title, or None."""
    try:
        return arena("/channels/" + slug(title))
    except urllib.error.HTTPError as err:
        if err.code == 404:
            return None
        raise


def contents(chan):
    found, page = [], 1
    while True:
        data = arena(f"/channels/{chan['id']}/contents?per=100&page={page}&sort=position_asc").get("data", [])
        found += data
        if len(data) < 100:
            return found
        page += 1


def text_of(field):
    return ((field or {}).get("plain") or (field or {}).get("markdown") or "").strip()


def why(block):
    """Your words: whatever follows "Why:" in the block's description."""
    m = re.search(r"(?:^|\n)\s*why\s*:\s*(.+)", text_of(block.get("description")), re.I | re.S)
    return re.sub(r"\s+", " ", m[1]).strip() if m else ""


def link(block):
    return (block.get("source") or {}).get("url") or f"https://www.are.na/block/{block['id']}"


def name(block):
    title = re.sub(r"\s+", " ", block.get("title") or "").strip() or f"Untitled {block.get('type', 'block').lower()}"
    return title.replace("[", "(").replace("]", ")").replace("|", "/")


def is_note(block):
    """Your own text block. (Are.na also calls some saved articles Text, but those have a source.)"""
    return block.get("type") == "Text" and not (block.get("source") or {}).get("url")


def heading(block):
    """The heading a text block holds ("# Like this"), or an empty string."""
    m = re.match(r"#+\s*(.+)", (block.get("content") or {}).get("markdown") or text_of(block.get("content")))
    return m[1].strip() if m and is_note(block) else ""


def only_private(block):
    """True if this was filed in other channels and every one of them is private.

    Being in "MM: Next" doesn't count: it is private itself, so Are.na marks
    anything saved only there as private too.
    """
    if is_note(block) or block.get("visibility") != "private":
        return False
    others = [c for c in arena(f"/blocks/{block['id']}/connections?per=50").get("data", []) if c["slug"] != slug(NEXT)]
    return bool(others)


# --- the wiki ----------------------------------------------------------------

def next_number():
    seen = [int(n) for t in tiddler_files() if t.startswith("MM: ") for n in re.findall(r"MM(\d{3})\b", t)]
    return max(seen) + 1


def latest_issue():
    """(title, path) of the newest page this script made that is not sent yet."""
    mine = [(t, p) for t, p in tiddler_files().items()
            if t.startswith("MM: MM") and any(l.startswith("mm-channel: ") for l in read_tid(p)[0])]
    if not mine:
        sys.exit("No issue yet. Run `make` first.")
    return max(mine)


def co2():
    """The latest daily reading from Mauna Loa, or None if NOAA is unreachable."""
    try:
        with urllib.request.urlopen(CO2, timeout=20) as resp:
            row = resp.read().decode().strip().splitlines()[-1].split(",")
        return datetime(int(row[0]), int(row[1]), int(row[2])).strftime("%B %-d"), float(row[4])
    except (OSError, ValueError, IndexError):
        return None


def address(url):
    """Square brackets or bars in an address would end a wiki link early."""
    return re.sub(r"[\[\]|]", lambda m: urllib.parse.quote(m[0]), url)


def page_text(number, items, chan_url):
    out = [f"Welcome to the Miscellaneous Materials Reading Club, MM{number:03}."]
    reading = co2()
    if reading:
        out.append(f"CO₂ on {reading[0]}: [[{reading[1]} ppm|{CO2_PAGE}]]. We need to get back to 350.")
    out.append(OPENING)
    bullets = []
    for b in items:  # in channel order, so links stay under their heading
        if is_note(b):
            if bullets:
                out.append("\n".join(bullets))
                bullets = []
            words = text_of(b.get("content"))
            out.append("!! " + heading(b) if heading(b) else words)
        else:
            bullets.append(f"* ''[[{name(b)}|{address(link(b))}]]''" + (f": {why(b)}" if why(b) else ""))
    if bullets:
        out.append("\n".join(bullets))
    out.append(f"Browse it all, open the files, or connect things to your own channels: [[MM{number:03} on Are.na|{chan_url}]].")
    out.append("Tell me what you found interesting. Just reply.")
    out.append("Kristian")
    return "\\rules except wikilink\n\n" + "\n\n".join(out) + "\n"


# --- the three steps ---------------------------------------------------------

def check():
    chan = channel(NEXT)
    if not chan:
        sys.exit(f'There is no "{NEXT}" channel on Are.na yet.')
    items = contents(chan)
    links = [b for b in items if not is_note(b)]
    print(f"MM{next_number():03} would have {len(links)} links.")
    for b in items:
        if heading(b):
            print(f"\n  {heading(b)}")
        elif is_note(b):
            print(f"      note: {text_of(b.get('content'))[:80]}")
        else:
            print(f"  {'ok ' if why(b) else '-- '} {name(b)[:60]}: {why(b)[:70] or 'no Why: yet'}")
            if only_private(b):
                print("      careful: everywhere else you filed this is private. `make` puts it in public.")
    if len(links) < 5:
        print(f"\n{5 - len(links)} more and it's an issue.")
    elif not all(why(b) for b in links):
        print("\nEnough to send. The ones marked -- will go in as bare links.")
    else:
        print("\nReady. Next: make")


def make():
    chan = channel(NEXT)
    items = contents(chan) if chan else []
    links = [b for b in items if not is_note(b)]
    if not links:
        sys.exit(f'Nothing in "{NEXT}" to send.')
    number = next_number()
    title = f"MM: MM{number:03} (0{datetime.now():%Y%m%d})"
    issue = channel(title) or arena("/channels", "POST", {"title": title, "visibility": "closed"})
    url = f"https://www.are.na/{USER}/{issue['slug']}"

    # The page is written before anything leaves "MM: Next", so a failure
    # partway through can't lose the list.
    body = page_text(number, items, url)
    fields = {"are.na": url, "mm-channel": issue["slug"]}
    stamp = now()
    if server_running():
        server_request(title, {"title": title, "tags": "[[MM email]]", "text": body, "type": "text/vnd.tiddlywiki",
                               "created": stamp, "modified": stamp, "fields": fields})
    else:
        head = {"created": stamp, "modified": stamp, "tags": "[[MM email]]", "title": title,
                "type": "text/vnd.tiddlywiki", **fields}
        path = os.path.join(TIDDLERS, re.sub(r'[/\\:*?"<>|]', "_", title) + ".tid")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write("\n".join(f"{k}: {v}" for k, v in sorted(head.items())) + "\n\n" + body)

    have = {b["id"] for b in contents(issue)}
    for place, b in enumerate(items, 1):
        if b["id"] not in have:
            arena("/connections", "POST",
                  {"connectable_id": b["id"], "connectable_type": "Block",
                   "channel_ids": [issue["id"]], "position": place})
        # Only the connection to "MM: Next" goes. The block stays on Are.na.
        arena(f"/connections/{b['connection']['id']}", "DELETE")
        time.sleep(0.4)
    print(f"Page:    {title}\nChannel: {url}\n{len(links)} links moved out of {NEXT}.")
    print("\nNow open the page and write your opening. Then: email")


def markdown(text):
    """The page's wiki markup as Markdown, for the kinds of markup `make` writes."""
    text = re.sub(r"^\\rules.*\n+", "", text)
    text = re.sub(r"\[\[([^\]|]+)\|(https?://[^\]]+)\]\]", r"[\1](<\2>)", text)
    wiki = lambda t: "https://bjornpaedia.wjerk.shop/static/" + urllib.parse.quote(urllib.parse.quote(t, safe=""), safe="") + ".html"
    text = re.sub(r"\[\[([^\]|]+)\|([^\]]+)\]\]", lambda m: f"[{m[1]}](<{wiki(m[2])}>)", text)
    text = re.sub(r"\[\[([^\]|]+)\]\]", lambda m: f"[{m[1]}](<{wiki(m[1])}>)", text)
    text = re.sub(r"''(.+?)''", r"**\1**", text)
    # Web addresses have // in them too, so set them aside while italics convert.
    kept = []
    text = re.sub(r"https?://[^\s>]+", lambda m: kept.append(m[0]) or f"\0{len(kept) - 1}\0", text)
    text = re.sub(r"//(.+?)//", r"*\1*", text)
    text = re.sub(r"\0(\d+)\0", lambda m: kept[int(m[1])], text)
    text = re.sub(r"^(!+) ?", lambda m: "#" * (len(m[1]) + 1) + " ", text, flags=re.M)
    return text.strip() + "\n"


def email():
    title, path = latest_issue()
    if server_running():
        tid = server_request(title)
        fields, text = tid.get("fields", {}), tid["text"]
        save = lambda f, v: set_via_server(title, v, f)
    else:
        head, rest, _ = read_tid(path)
        fields, text = dict(l.split(": ", 1) for l in head if ": " in l), rest.strip()
        save = lambda f, v: set_in_file(path, v, f)
    if "((" in text:
        sys.exit(f"Write your opening first: {title} still has the (( )) line.")
    number = re.search(r"MM\d{3}", title)[0]
    draft = {"body": "<!-- buttondown-editor-mode: plaintext -->\n" + markdown(text)}
    ident = fields.get("buttondown-id")
    if ident:
        if buttondown("/emails/" + ident)["status"] != "draft":
            sys.exit(f"{number} is not a draft any more, so I left it alone.")
        buttondown("/emails/" + ident, "PATCH", draft)
        print(f"Updated the {number} draft.")
    else:
        # "draft" is always set: without it Buttondown would send the email.
        made = buttondown("/emails", "POST", {**draft, "subject": f"[MM] {number}", "status": "draft"})
        save("buttondown-id", made["id"])
        print(f"Made a {number} draft.")
    print("Give it a subject, read it, and press send: https://buttondown.com/emails")


if __name__ == "__main__":
    steps = {"check": check, "make": make, "email": email}
    if len(sys.argv) != 2 or sys.argv[1] not in steps:
        sys.exit(__doc__)
    steps[sys.argv[1]]()

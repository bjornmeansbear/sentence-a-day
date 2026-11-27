"""Setting one header field on tiddlers, for the scripts here that link
tiddlers to other sites (case-study-links.py, library-links.py).

It writes through the dev server when that's running, because the server
doesn't notice files changed underneath it (see TIDDLYWIKI_CUSTOMIZATIONS.md),
and edits the .tid files directly when it isn't. Each setter takes the field
and a value, or None to remove the field, and returns "set", "same" or
"missing"; with dry=True it reports without writing.
"""
import json
import os
import subprocess
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

TIDDLERS = os.path.join(os.path.dirname(__file__), "..", "tiddlers")
API = "http://127.0.0.1:8080/recipes/default/tiddlers/"


def server_running():
    return subprocess.run(["pgrep", "-f", "tiddlywiki sad2021tw"], capture_output=True).returncode == 0


def now():
    return datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S") + "000"


# --- writing through the running server ------------------------------------

def server_request(title, tiddler=None):
    """GET a tiddler from the server, or PUT one back when `tiddler` is given."""
    req = urllib.request.Request(
        API + urllib.parse.quote(title, safe=""),
        data=json.dumps(tiddler).encode() if tiddler else None,
        method="PUT" if tiddler else "GET",
        headers={"Content-Type": "application/json", "X-Requested-With": "TiddlyWiki"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        return json.load(resp) if not tiddler else None


def server_titles_with_field(field):
    # the "skinny" list is every tiddler's fields without its text
    every = json.load(urllib.request.urlopen(API.rstrip("/") + ".json", timeout=20))
    return [t["title"] for t in every if t.get(field)]


def set_via_server(title, value, field, dry=False):
    """Set the field to `value`, or remove it when `value` is None."""
    try:
        tid = server_request(title)
    except urllib.error.HTTPError as err:
        if err.code == 404:
            return "missing"
        raise  # anything else is a real problem, not a wrong title
    fields = tid.setdefault("fields", {})
    if fields.get(field) == value:
        return "same"
    if not dry:
        if value is None:
            del fields[field]
        else:
            fields[field] = value
        tid["modified"] = now()
        tid.pop("revision", None)
        tid.pop("bag", None)
        server_request(title, tid)
    return "set"


# --- writing the .tid files directly ---------------------------------------

def read_tid(path):
    """A .tid file as (header lines, everything after them, its line ending).

    newline="" stops Python translating line endings, and surrogateescape
    carries any odd bytes through untouched, so writing the file back changes
    only the header lines we meant to change. (Many of the imported tiddlers
    have Windows line endings; see TIDDLYWIKI_CUSTOMIZATIONS.md.)
    """
    raw = open(path, encoding="utf-8", errors="surrogateescape", newline="").read()
    eol = "\r\n" if "\r\n" in raw else "\n"
    head, sep, body = raw.partition(eol + eol)
    return head.split(eol), sep + body, eol


def tiddler_files():
    """{title: path} for every .tid file, read once."""
    found = {}
    for name in os.listdir(TIDDLERS):
        if name.endswith(".tid"):
            path = os.path.join(TIDDLERS, name)
            for line in read_tid(path)[0]:
                if line.startswith("title: "):
                    found[line[len("title: "):]] = path
    return found


def set_in_file(path, value, field, dry=False):
    """Set the field to `value`, or remove it when `value` is None."""
    if path is None:
        return "missing"
    lines, rest, eol = read_tid(path)
    wanted = None if value is None else f"{field}: {value}"
    current = next((l for l in lines if l.startswith(field + ": ")), None)
    if current == wanted:
        return "same"
    lines = [l for l in lines if not l.startswith((field + ": ", "modified: "))]
    lines += [f"modified: {now()}"] + ([wanted] if wanted else [])
    if not dry:
        # TiddlyWiki writes header fields in alphabetical order; keep to that
        # so its next save of this tiddler does not reshuffle the file.
        with open(path, "w", encoding="utf-8", errors="surrogateescape", newline="") as fh:
            fh.write(eol.join(sorted(lines)) + rest)
    return "set"

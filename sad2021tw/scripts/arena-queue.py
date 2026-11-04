#!/usr/bin/env python3
"""Make the Are.na changes listed in arena-queue.json.

The queue has two lists:

  connect  blocks you already have, to connect to more channels
           (Are.na blocks can sit in many channels at once)
  add      new links, to save as blocks in one or more channels

Run from the repo root:

    python3 sad2021tw/scripts/arena-queue.py           # dry run: only report
    python3 sad2021tw/scripts/arena-queue.py --apply   # make the changes

A dry run reads from Are.na but changes nothing. With --apply, each item that
goes through gets a "done" date written back into the queue file, so running
it again skips it. To queue more later, add items to the JSON by hand.

Before changing anything it checks Are.na, so nothing is doubled up: a block
already in the target channel, or a link already saved there, is skipped.

The Are.na token is read from .env at the repo root (ARENA_ACCESS_TOKEN),
the same as mm-harvest.py. Writing needs a token with the "write" scope.
"""
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
QUEUE = os.path.join(os.path.dirname(__file__), "arena-queue.json")
API = "https://api.are.na"


def token():
    for line in open(os.path.join(ROOT, ".env"), encoding="utf-8"):
        line = line.strip()
        if line.startswith("ARENA_ACCESS_TOKEN="):
            return line.split("=", 1)[1].strip().strip("'\"")
    sys.exit("No ARENA_ACCESS_TOKEN in .env")


def api(path, method="GET", data=None, **params):
    """One Are.na request. Waits and retries when Are.na says "slow down"."""
    url = API + path + ("?" + urllib.parse.urlencode(params) if params else "")
    for attempt in range(8):
        req = urllib.request.Request(
            url, method=method,
            data=json.dumps(data).encode() if data is not None else None,
            headers={"Authorization": "Bearer " + TOKEN,
                     "Accept": "application/json",
                     "Content-Type": "application/json",
                     # Are.na's Cloudflare rejects Python's default User-Agent
                     "User-Agent": "sentence-a-day-arena-queue/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                body = resp.read()
                return json.loads(body) if body else {}
        except urllib.error.HTTPError as err:
            if err.code not in (429, 500, 502, 503) or attempt == 7:
                raise
            # 429 means "too many requests". Are.na says how long to wait in
            # the Retry-After header; without one, wait longer each try.
            time.sleep(int(err.headers.get("Retry-After") or 0) or 15 * (attempt + 1))


def channel_info(slug, cache={}):
    """A channel's id, plus the block ids and source URLs already in it.

    `cache={}` is a Python trick: the same dict is reused on every call, so
    each channel is only fetched once per run."""
    if slug not in cache:
        channel = api(f"/v3/channels/{slug}")
        ids, urls, page = set(), set(), 1
        while True:
            data = api(f"/v3/channels/{channel['id']}/contents", per=100, page=page).get("data", [])
            if not data:
                break
            for b in data:
                ids.add(b["id"])
                src = (b.get("source") or {}).get("url")
                if src:
                    urls.add(src.rstrip("/"))
            page += 1
        cache[slug] = {"id": channel["id"], "ids": ids, "urls": urls}
    return cache[slug]


def main():
    global TOKEN
    apply = "--apply" in sys.argv
    TOKEN = token()
    queue = json.load(open(QUEUE, encoding="utf-8"))
    today = date.today().isoformat()
    print("Making changes." if apply else "Dry run: nothing will change. Add --apply to make the changes.")

    for item in queue["connect"]:
        if item.get("done"):
            continue
        todo = []
        for slug in item["to"]:
            ch = channel_info(slug)
            if item["block"] in ch["ids"]:
                print(f"  skip     {item['title']}: already in {slug}")
            else:
                todo.append(ch["id"])
                print(f"  connect  {item['title']} -> {slug}")
        if apply and todo:
            api("/v3/connections", "POST",
                {"connectable_id": item["block"], "connectable_type": "Block", "channel_ids": todo})
            time.sleep(2)  # free accounts get 30 writes a minute
        if apply:
            item["done"] = today

    for item in queue["add"]:
        if item.get("done"):
            continue
        todo = []
        for slug in item["to"]:
            ch = channel_info(slug)
            if item["url"].rstrip("/") in ch["urls"]:
                print(f"  skip     {item['title']}: already in {slug}")
            else:
                todo.append(ch["id"])
                print(f"  add      {item['title']} -> {slug}")
        if apply and todo:
            # One new block, connected to every target channel at once.
            api("/v3/blocks", "POST",
                {"value": item["url"], "title": item["title"],
                 "description": item.get("description", ""), "channel_ids": todo})
            time.sleep(2)
        if apply:
            item["done"] = today

    if apply:
        with open(QUEUE, "w", encoding="utf-8") as f:
            json.dump(queue, f, indent=2, ensure_ascii=False)
            f.write("\n")
        print("Queue updated: finished items are marked done.")


if __name__ == "__main__":
    main()

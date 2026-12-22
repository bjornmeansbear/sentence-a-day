#!/usr/bin/env python3
"""Turn one year of A Sentence A Day into a Bjook "poems" book.

The year files in archive/ (SAD2019.md, SAD2021.txt, ...) are one long
list: a "## Month" heading, then one line per day, each starting with the
date as eight digits (20190101 ...). Bjook wants one file per poem in a
poems/ folder, plus an order.txt that lists them top to bottom.

So this script makes each MONTH one poem, and each DAY one stanza (a blank
line between days, which Bjook sets as a stanza break). The day of the month
goes in front of each sentence in bold, so a reader can still tell days apart.

It never touches the year file itself, and it never overwrites a poem file
you've already edited unless you pass --force.

Run from the repo root:

    python3 books/sad-to-poems.py archive/SAD2019.md books/sentence-a-day-2019
    python3 books/sad-to-poems.py archive/SAD2019.md books/sentence-a-day-2019 --force
"""
import re
import sys
from pathlib import Path

if len(sys.argv) < 3:
    sys.exit(__doc__)

source = Path(sys.argv[1])
book = Path(sys.argv[2])
force = "--force" in sys.argv

# A day line: eight digits (yyyymmdd), a space, then the sentence. From 2021 on
# the dates carry a leading 0 for the Long Now's five-digit years (020210101),
# so one optional 0 is allowed in front.
DAY = re.compile(r"^0?(\d{4})(\d{2})(\d{2})\s+(.*)$")
# A month heading: "## January" and so on.
MONTH = re.compile(r"^##\s+(\w+)\W*$")      # "## June!" counts too

months = []            # [(month name, [(day, sentence), ...]), ...]
for line in source.read_text(encoding="utf-8").splitlines():
    if m := MONTH.match(line):
        months.append((m.group(1), []))
    elif (m := DAY.match(line)) and months:
        year, month, day, text = m.groups()
        months[-1][1].append((int(day), text.strip()))

# Headings with no dated lines under them ("## What is this?") drop out here.
months = [(name, days) for name, days in months if days]

poems = book / "poems"
poems.mkdir(parents=True, exist_ok=True)
order = []
for number, (name, days) in enumerate(months, start=1):
    filename = f"{number:02d}-{name.lower()}.md"
    order.append(filename)
    path = poems / filename
    if path.exists() and not force:
        print(f"kept      {filename} (already there; --force to replace)")
        continue
    stanzas = [f"**{day}** {text}" for day, text in days]
    path.write_text(f"---\ntitle: {name}\n---\n\n" + "\n\n".join(stanzas) + "\n",
                    encoding="utf-8")
    print(f"wrote     {filename}  ({len(days)} days)")

# order.txt is the sequence Bjook follows. Rewritten every run, in calendar order.
(book / "order.txt").write_text(
    "# One poem file per line, top to bottom. # in front leaves one out.\n\n"
    + "\n".join(order) + "\n", encoding="utf-8")
print(f"order.txt lists {len(order)} months")

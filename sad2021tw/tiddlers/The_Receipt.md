Part of [Design Rules](#Design%20Rules). Color and type rules are on [Wjavelength](https://wjavelength.wjerk.shop/rules). The fonts are in [libreFontLibrary](https://github.com/bjornmeansbear/libreFontLibrary).

Moved from [The Receipt](#The%20Receipt) in Wjavelength on 2026-12-22. The text is unchanged.

Started 2026-11-30, after reading Set Margins' Engage page. A working file,
like [Type Questions for Prose Books](#Type%20Questions%20for%20Prose%20Books): ideas, sources, the spec line, the method, and
the first one filled in. RULES.md "Transparency" has the short rules.

## The idea

A transparency page shows the receipt, not just the result. What it cost.
What it's made of. Who got paid. What it put into the air. Set Margins
publishes the money. Almost nobody in design publishes the materials and
the carbon. That half is ours.

## Two receipts

- **Made: a production receipt.** Anything I make: books, papers,
  shirts, signs, sites, case studies. Trim, paper, process, run, cost,
  who got paid, kg CO₂e. Home: bjornmeansbook.com, and each case study.
- **Collected: a provenance receipt.** Anything I gather and show:
  library.wjerk.shop, the are.na channels, salvaged chair parts. Where it
  came from, how, at what cost, and what the collection earns.

Same habits for both: the same columns every time, the method linked from
every line, every count dated.

It belongs to the ethos. Do more with less only means something if the less
is counted.

## Where it's been done (2026-11-30)

**Money**
- Set Margins, setmargins.press/engage (Transparency tab). Day rates (€40
  and €65 ex VAT), authors keep rights, site content CC 4.0, the legal
  form and the business plan in public. Written as a manifesto; long. The
  idea is better than the layout.
- Buffer, buffer.com/transparency and buffer.com/salaries. Finances and
  every salary public since 2013. A plain dashboard. They publish the
  formula, not only the numbers.
- David Revoy, davidrevoy.com/article802/where-money-goes. One drawing of
  where the $16.50 for his self-published comic goes. CC BY 4.0. The
  closest model for a book.
- Orange Hat Publishing, orangehatpublishing.com/?p=11327. A small press
  that published its royalty split: 78.8% to authors, 21.2% to the press.

**Materials and supply chain**
- Patagonia, The Footprint Chronicles. Started as its own section, later
  moved onto every product page. That move is the lesson: a transparency
  page in a corner gets ignored; a spec line on the object gets read.

**Carbon per object**
- Allbirds, a kg CO₂e number on every product, with a published method
  that says what is left out (head office emissions sit at company level,
  not in the product). The warning: they were open about carbon and closed
  about turnover and ownership. One honest number can cover for hiding the
  rest.

**The medium's own energy**
- Low-tech Magazine, solar.lowtechmagazine.com/power. A solar server in
  Barcelona with live power data. The page's background shows the battery,
  and the site goes offline in long bad weather. The transparency is the
  design, not a page about it. Closest to what we're after.

## The spec line

Same columns every time, in the order a printer would ask:

| Field | What goes in it |
|---|---|
| No. | The catalog number (RULES.md "Book documentation") |
| Trim | Width × height |
| Pages | Including blanks |
| Sheets | Physical sheets per copy, and their size |
| Paper | Stock, weight, new or reused, where from |
| Process | Riso, laser, offset, newsprint; inks or drums |
| Binding | Staple, stab, perfect, loose |
| Run | Copies printed, and copies left |
| Cost / copy | Materials + printing, then labor separately |
| Paid to | Who got money, and who worked for free |
| kg CO₂e / copy | A range, with the method linked |
| Page weight | The web page's size and requests |
| License | Text, images, data, fonts |

## The method (draft)

Publish this once. Link it from every spec line.

- **Boundary.** Materials, printing, and getting a copy to a reader.
  Not the design hours, the laptop, or the commute. Say so on the page.
- **Reused paper counts as zero fiber.** Its making was charged to its
  first life. Count only new stock. This is the rule that rewards
  printing on paper that's already waiting.
- **New paper, ink, masters, toner:** mass × a published emission factor.
  Name the source of each factor next to it.
- **Machine energy:** kWh for the run × the local grid's factor (Baltimore,
  2026: TK, with source).
- **The web page:** bytes transferred × one published model's kWh per GB ×
  grid factor. Pick one model, name it, keep it, so books compare.
- **Per copy:** divide setup (masters, proofs, waste sheets) by the run.
  Small runs carry big setup. Show that, don't hide it.
- **Ranges, not decimals.** "≈ 0.1–0.3 kg" is honest; "0.21 kg" claims a
  precision we don't have.
- **Publish the bad numbers too.** A spec line that only shows wins is a
  brochure.
- **Draw at least one.** Revoy's drawing beats a table.

## First draft: *A Library*

Facts from `bjornmeansbear/library` (`book/book.toml`, the 2026-11-27
final-draft snapshot) and the live site. TK means a number only Kristian
has.

| Field | *A Library* |
|---|---|
| No. | BMB 009 (after *Nothing Is Happening*, BMB 008). Edition: the date of the data sync it was built from |
| Trim | 5.5 × 8.5 in (half letter) |
| Pages | 46 |
| Sheets | 23 leaves, French fold, one leaf per 11 × 17 sheet, printed one side; plus a cover sheet |
| Paper | Interior: reused one-sided 11 × 17 office paper, old printing folded inside. Cover: found construction paper. New paper: none |
| Process | Risograph, MICA Printmaking. Black and green on nearly every leaf; cover gold on black |
| Binding | Coil |
| Run | 50 printed / TK left |
| Masters | 23 black + about 20–23 green + 1 gold = about 44–47 per run |
| Cost, printing | About $205–217 for the run, about $4.10–4.35 a copy (MICA rates below) |
| Cost, binding | TK (coil and the punching) |
| Hours | 20+, design through printing. Unpaid |
| Paid to | MICA Printmaking (the riso). Nobody else; Kristian worked for free |
| Reaches readers | By hand, and by mail from the online store |
| kg CO₂e / copy | First pass, factors not yet sourced: well under 0.1 kg by hand; mail and packaging likely the largest share, about 0.1–0.5 kg more. Not for publishing until each factor has a source |
| Page weight | bjornmeansbook.com/a-library: about 344 KB uncompressed, 9 requests, images 233 KB (measured 2026-11-30, warm cache) |
| License | New text CC BY-SA 4.0; catalog data open at library.wjerk.shop/library.json; 13 faces mostly SIL OFL; book titles and covers belong to their owners |

**The printing cost, worked.** MICA Printmaking's riso rates (2026-11-30,
mica.edu printmaking pricing page): $5 minimum a job; $4 a color master
plus $0.01 per color per page; $6 a gold master plus $0.06 per gold page.

| | Count | Rate | Cost |
|---|---|---|---|
| Black masters | 23 | $4 | $92 |
| Green masters | 20–23 | $4 | $80–92 |
| Gold master (cover) | 1 | $6 | $6 |
| Black pages | 23 × 50 = 1,150 | $0.01 | $11.50 |
| Green pages | 20–23 × 50 = 1,000–1,150 | $0.01 | $10–11.50 |
| Gold pages | 50 | $0.06 | $3 |
| **Run** | | | **$202.50–216.00** |
| **Per copy** | | | **$4.05–4.32** |

Masters are 90% of it. Ten copies would cost about $19 each; a hundred,
about $2.30. That's the setup-versus-run tension, in money.

**Hours.** Count them, list them as hours, and say they were unpaid. Don't
turn them into money unless a rate is chosen and published (Set Margins
uses €40–65). At $40 an hour, 20 hours is $800, $16 a copy: the real price
of the book, and the gap a cover price would have to close.

**Carbon, first pass.** Interior and cover paper count as zero (reused and
found). What's left: about 45 masters, the riso's ink and power, the coil,
and the trip to the reader. All small per copy except shipping. A book
handed over is close to nothing; a book mailed carries most of its
footprint in the envelope and the truck. Each factor needs a named
source before this goes on the page.

**Things this draft shows already:**
- The catalog moves. The book drew 439 books on 2026-11-26. The repo's
  synced data held 538 on 2026-11-30, and the live site said 571 the same
  night. The edition is the date of the sync. Say which.
- The French fold costs twice the paper of a duplex book. Reused paper
  makes that a fair trade. Without the method, the spec line would make it
  look worse than it is. That's the argument for publishing the method.
- Coil binding is the one new material in the book. Metal or plastic,
  and can it come off for recycling? Say so in the spec line.
- Most of the carbon is setup, not paper. A bigger run gets cheaper per
  copy. That is a real tension with making only what's needed. Show it.

## The provenance receipt: library.wjerk.shop

What the site already shows (2026-11-30):
- The whole catalog as open data (library.wjerk.shop/library.json).
- Where each spine's size came from (**Size from**: a catalog, calipers,
  an estimate from pages, or a guess).
- A one-line disclosure on the Bookshop.org affiliate links.

That's a good start. What's missing is where each book came from.

**Fields to add in Notion:**

| Field | Values |
|---|---|
| Acquired | new, used, gift, review copy, free table, library sale, found |
| From | the shop, person or place, in words ("Normals, Baltimore") |
| Paid | what it cost, or blank. Optional: publish it or not, decide once |
| When | year acquired, roughly |

**On the site:**
- **One summary line on the shelf label.** "571 books: X used, Y new,
  Z gifts, as of [date]." A used book is the lowest-carbon book to own;
  the line says it without saying it.
- **The count is always dated.** Never a bare "571 books."
- **The affiliate links' earnings, published.** A number per year, the
  way Buffer publishes revenue. A disclosure says a link pays; the number
  says how much.
- **The card shows Acquired and From**, small, under the spec, like
  **Size from**. A book with a story ("found on the free table at MICA")
  is the best kind of note.
- **Filter by Acquired.** "Show me everything I bought used" is a shelf
  worth browsing.

**Kept off the site:** nothing about who gave a gift beyond a first name
or "a friend", unless they'd want it.

## Open questions

- Where does the spec line live: the book's page on bjornmeansbook.com,
  the colophon, or both? (Patagonia says: on the object.)
- One method for books, newspapers, shirts, signs and sites, or one per
  medium? One is better if it holds.
- Which emission-factor sources? Pick once, name them, keep them.
- Money: publish rates the way Set Margins does, or only per-project
  costs?
- A drawn version: which book first?
- Library: publish the price paid per book, or only the totals?
- Library: does a collected thing ever get a carbon number (shipping a
  new book vs walking to a used shop), or is the Acquired field enough?
- Other collections: the are.na channels and the chair-ness salvage get
  the same provenance receipt?

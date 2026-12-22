Part of [Design Rules](#Design%20Rules). Color and type rules are on [Wjavelength](https://wjavelength.wjerk.shop/rules). The fonts are in [libreFontLibrary](https://github.com/bjornmeansbear/libreFontLibrary).

How books, newspapers, risograph prints and PDFs are made.

Moved from `RULES.md` in Wjavelength (color-system-and-guidelines) on 2026-12-22. The text is unchanged. A section name in quotes points to a section in this folder, or, for color and type, to `RULES.md` in Wjavelength.

## PDF generation: Markdown → pandoc → WeasyPrint

Print output (syllabi first, in `syllabiBuilder`) is built from
Markdown, not authored in a page-layout tool or exported from a live web
page. Source: `.md` → `pandoc` (to styled HTML5) → `weasyprint` (to PDF).
Reach for this pipeline before a puppeteer/wkhtmltopdf-style browser-print
or a GUI layout tool — it's plain text in git, diffable, and rebuilds
without a browser.

`print/` in this repo is the generalized, drop-in version of that
toolchain — `print/md2pdf.sh`, `print/pandoc-template.html`,
`print/print.css` — start a new print job by copying that folder rather
than starting from `syllabiBuilder`'s syllabus-specific one.

The print stylesheet is not `kit.css` linked as-is — print has its own
`@page` rules (margins, running headers/footers, page-break control) that
don't belong in a screen stylesheet, so `print/print.css` is a **separate
file that restates the subset of kit tokens it needs** (`--color-text`,
`--color-accent`, `--color-border`, the baseline-grid `--text-*`/
`--leading-*` rungs) rather than importing the whole kit. Same warm-
ground/brown-line-work/pink-accent/OFL-fonts-only rules apply.

Fonts default to `--font-sans`/kit.css's own system-stack fallback, so
`print/print.css` works with zero setup. A project earns its own display
font the same way the kit does — self-host an OFL `@font-face` (a local
file path or a sibling repo's `fonts/`) and override the variable; see the
commented-out example at the top of `print/print.css`. WeasyPrint has no
access to a browser's installed-font fallback or a CDN at build time, so
the font has to be a real file on disk either way.

Two structural conventions worth keeping on the next print job, both
already wired into `print/md2pdf.sh`:

- **Shared boilerplate via include directives** (`<!-- include:
  path/to/file.md -->`, resolved relative to the including file, nesting
  allowed, a missing include aborts the build) — keeps repeated legal/
  policy text in one place instead of pasted into every document.
- **Drop a section by heading** (`-x "Section Heading"` removes an `##`
  section and everything under it before rendering) — lets one source
  document produce both an internal draft and a clean external copy,
  rather than maintaining two files.

On macOS, WeasyPrint's pango dependency needs
`DYLD_FALLBACK_LIBRARY_PATH` pointed at the Homebrew lib dir — `print/
md2pdf.sh` sets this itself rather than assuming it's already in the
shell environment.

## Bjook: books → HTML → WeasyPrint

Books are built by Bjook, which is meant to grow to make any kind of book or
publication: look there first, and add a kind rather than writing a one-off
script (2026-12-10). It lives in its own repo, `bjook`
(moved out of `tools/bjook/` here on 2026-11-17, with its history). It is a
sibling of the `print/` pipeline with the same engine (WeasyPrint) and the
same reasons: plain text in git, a design that is a CSS file, a rebuild in
seconds. `kind` in `book.toml` picks the kind of book: `poems` (the
default), `paper`, a newspaper, `shelf`, a catalog drawn as spines, and
`essays`, chapters whose typesetting is computed from their own prose
(all three below), `photos`, a photo book with bleed, and `variable`, text
pages in a variable font (below). Like every other project it
copies `kit.css` rather than linking here. The rules for books stay in this
file.

Poems skip pandoc. A poem is lines and stanzas, and Markdown's paragraph
model fights that, so the tool writes one `<div class="line">` per line
itself.

A book is a folder outside this repo (this repo is public; a manuscript
isn't the kit's to publish): `book.toml` for the page and type, `poems/`
with one file per poem, `order.txt` for the sequence, `style.css` for that
book's overrides. The tool holds everything shared.

Conventions, borrowed from Crown and OSP's html2print and kept on the next
book:

- **The page count is a multiple of four.** A folded sheet is four pages.
  The build pads with blanks before the colophon and says how many, so the
  colophon lands on the back and the padding is a visible decision.
- **Snapshot a proof worth keeping** (`build --snap "note"`): a timestamped
  copy of the PDF and the booklet in `snapshots/`. `build/` is disposable
  and gitignored.
- **Judge it as spreads.** `bjook watch` serves a preview of the built
  PDF as facing pages and reloads on save. It shows WeasyPrint's actual
  pages, not a browser's guess at them. Its Guides button draws the text
  block and baselines.
- **Start from the template** (`bjook new`), not from the last book.
- **Sequence in `order.txt`.** Reordering is moving a line; cutting a poem
  is commenting it out. The poem file is never deleted to drop it.

Typesetting defaults, each one a line in `book.toml` or `book.css`:

- **A gesture can cross the fold; reading text can't.** Something there as
  a gesture (a shelf of spines, a line of display type, an image) can run
  through the gutter and lose a little to the binding. Small text meant to
  be read, a paragraph, stays out of it. (*A Library*, 2026-11-26.)

- **Everything vertical is a multiple of the leading**, the print form of
  the baseline grid above. Lines on facing pages, and on the two sides of a
  leaf, share baselines, which matters on thin paper where the back shows
  through. Keep the text block (page height minus top and bottom margins) a
  whole number of lines: half letter at 15pt leading is 33 lines.
- **Poems are flush left, never centered**, one to a page, each starting at
  the same height. An untitled poem keeps the title's lines empty.
- **A poem breaks between stanzas**, not inside one, when it runs over. The
  build lists every poem that runs past a page; that list is the first thing
  to read after changing a margin or a size.
- **A poem that runs on says so.** `[continues]` prints a small mark at the
  foot of the page it leaves unfinished, at the inside corner, toward the
  page it continues on. Without it the foot of a page can't tell the reader
  whether the poem ended. Because the break always falls between stanzas, the
  mark never has to say whether the gap is a stanza break.
- **A poem can end with a sign** (`[book] end_mark`, e.g. ‡): one empty
  line, then the mark, flush left. With the continues mark it makes the foot
  of every page unambiguous. It takes two lines, so check the build's list of
  poems that run over after turning it on.
- **A long line turns over with a hanging indent** (2em), so a turnover
  can't be mistaken for a new line.
- **No hyphenation, no justification.** The poet broke the lines.
- **Text prints solid black**, not `--wjerk-black`. A brown mix on an office
  laser is a halftone, and 10pt serifs go soft. The warm ground is the paper
  stock's job in print.
- **Typographer's marks are set at build**; the poem files stay as typed.
  Straight quotes become curly, `'` becomes a real apostrophe (including the
  leading ones: ’90s, ’em), and three dots become one ellipsis. This covers
  the title, contents, running heads and colophon too.
  It covers data too: catalog titles and names arrive with straight marks
  and get the same treatment, on the page and on the site (*A Library*,
  2026-11-27). Search folds the marks back, so a typed `'` still finds `’`.
- **Vertical type on screen: `text-orientation: sideways`.** With
  `writing-mode: vertical-rl` the default (`mixed`) stands curly quotes and
  apostrophes upright, full width, in a fallback face ("The ABC ’ s"), in
  every face on the roster. `sideways` turns each character with the line,
  like type set on its side. (The library's spines, 2026-11-27. Bjook's
  printed spines rotate the label instead, so they never had it.)
- **Em dashes are spaced.** A dash stands clear of its neighbors: `word —
  word`, never `word—word`. At build, `--`, a spaced hyphen and a spaced en
  dash all become a spaced em dash, and an unspaced one gets its spaces. The
  space before is a no-break one, so a turned-over line never starts with the
  dash; a dash that ends a line keeps the space before it. An unspaced en
  dash in a range (1990–1995) and a hyphen inside a word are left alone.
- **A book is also a website** (`bjook site`). Same text, same typefaces,
  same typographer's marks; only the stylesheet changes. One poem to a page
  as in print, with the running head as the link back up and the poem's
  number, set like the folio, between previous and next. Colors, dark mode
  and the focus ring come from `kit.css` unchanged, so the ink on screen is
  the kit's brown, not print's solid black. Sizes are rem on the kit's 6px
  rhythm (poems 18/30). The print-only signs stay in print: no continues
  mark, since a web page doesn't run out. Fonts ship as `.woff2` cut down to
  the characters the book uses. A book's print overrides live in its
  `style.css`, its web overrides in `site.css`.
- **The site's front page is a bookshelf**, after the Sustainabilitist
  library, in the Wjerk palette. Each book is a cover standing on a shelf
  board: the cover is the book's own page drawn to scale (a 4.25in book is
  smaller than an 8.5in one), in dark brown line work on a pale kit tint
  (steps 0–2, the icon family's rule), with the title and author in the
  book's own typefaces. The boards are dark brown planks (`--wjerk-brown`), thick, with a
  thin lighter strip on top (`brown-5`) as the surface the books stand on;
  pink was tried first and read as a rule, not a shelf. In dark mode the
  plank is `brown-5` under `brown-3`, since no dark brown shows on
  `brown-9` (`wjerk-brown` is 1.71:1 there, `brown-5` 4.36:1). The page
  spends no pink outside the focus ring and link hover. A cover keeps its paper and ink in dark mode, as an object
  would, and inverts on hover and press. `[site] cover` names the tint.
- **The site has no breakpoints.** The shelf is one wrapping flex row: each
  book carries its piece of board as a bottom border and the pieces join, so
  a shelf forms under every row at any width. The contents list is CSS
  columns, and display type and spacing are `clamp()` (rem at both ends).
  The reading sizes stay fixed on the grid.
- **Fonts come from `libreFontLibrary/Families` by family name**, read
  from the font's own name table, embedded from the file. `bjook specimen`
  sets one poem in several faces at the book's size before choosing.
- **The page number is placed from the paper's edge** (`[folio] from_edge`),
  at the outside corner. Measuring from the trim is how a folio gets
  specified and checked with a ruler; it also stays put when the bottom
  margin changes.
- **A running head is off by default.** With one poem to a page, each page
  already opens with its own title, and a head above it is a second title.
  It earns its place in a prose book, where pages have no other label.
  `[head]` turns it on: author on the left page, title on the right.

### Photo books (`kind = "photos"`)

- **The book is one list.** `order.txt` holds photos, text and made pages in
  reading order, so moving a line moves a page, as with poems.
- **One line, one page.** Page numbers are known before layout, so a contents
  or a map can carry them.
- **Photos have no border**, and hang from one top margin with the caption as
  wide as the photo.
- **The cover is its own file**, since printers take it apart from the inside.
- **Plain pages are bare paper.** An edge tab marks each part of the book.

### Newspapers (`kind = "paper"`)

First built for the Chair-ness paper (`chair-ness/paper`), for the
tabloid at printnewspaper.com: 260 × 370 mm on 60 gsm newsprint, digital
inkjet at 600 dpi, CMYK, a multiple of four pages from 4 to 48, any quantity
from one copy.

- **Pages are composed, not flowed.** Each page (or spread) is a small HTML
  file in `pages/`, listed in `order.txt`, laid out on a column grid
  (`[paper] columns`, default 4, with `.span-N` and `.cols-N`). Running text
  comes from Markdown with `<article data-md="../text/essay.md">`, through
  pandoc, with the same typographer's marks as the poems. `data-until`
  stops a draft at the line where its notes start.
- **Stories don't jump.** A piece fits its page or spread, and anything long
  runs on to the next page the way a poem does. No "continued on p. 6":
  WeasyPrint has no box-to-box flow (CSS Regions).
- **Long running text stays out of a grid.** WeasyPrint can't break a grid
  item across pages (it crashes), so text that might run over goes in
  `.cols-N` after the grid, not inside it.
- **Single pages, in reading order, no bleed.** The printer imposes. Every
  edge keeps 10 mm of white, the press's technical margin, except across
  the fold of a spread; the build warns about any margin under that.
- **A spread is one wide box on two pages** (`spread` in `order.txt`). Only
  the middle sheet is one piece of paper, so the build warns when a spread
  is anywhere else: something across that fold would print on two sheets.
  It also says how far a spread runs past its foot, since the rest is cut.
- **The paper is the ground.** Newsprint replaces the kit's warm ground; no
  tint is printed over it.
- **Text and rules are black ink only** (`device-cmyk(0 0 0 1)`), the
  sharpest a press prints. No gray text: newsprint is darker than the kit's
  ground and softens type, so a muted gray that passes on screen can fail on
  paper.
- **Large dark areas are four-color black** (30/30/30/100), and there are
  no flat gray or black-ink tint fills. An inkjet press bands on flat areas
  of one ink. Structure comes from rules, as everywhere else in the kit.
- **Black and white is a look, set at build.** Photos stay in color at the
  source; the build makes the press copy: black and white, then CMYK
  through the CMYK profile (four inks hide a clogged nozzle, which shows as
  a streak in a black-only image), capped at about 300 ppi across the page.
  `[color] mode = "color"` keeps the color instead. Color is four tokens
  (`--ink`, `--black`, `--accent`, `--paper`), with the accent equal to the
  ink in gray mode, so going to color after a proof changes `book.toml`
  and no layout.
- **Photos under 200 ppi at their printed size** are listed by the build.
- **Captions and labels are 0.8 of the text size**, 8pt at 10pt text. The
  printer's floor is 7–8pt.
- **Contents puts the page number first**, then the title: no leaders, no
  eye-travel across the measure. An untitled poem is listed by its first
  line in italic.

The booklet PDF is imposed two-up for saddle stitch: print double-sided,
flip on the short edge, fold, staple. It does not correct for creep.

### Shelves (`kind = "shelf"`)

First built for *A Library* (`library/book`, 2026-11-26): the 439
books in library.wjerk.shop's catalog, drawn as spines on one shelf, A to
Z, half letter, published at bjornmeansbook.com/a-library.

- **Planned by spread.** A shelf runs the width of a spread, straight
  through the fold, at the same height on every page, so it reads as one
  shelf from the first spread to the last (`mode = "endless"`), or as one
  bookcase two shelves high per spread (`"wall"`). The spines can cross
  the gutter because they're a gesture, not text to read (Bjook: "A
  gesture can cross the fold").
- **Drawn to scale from the data.** Heights and thicknesses come from the
  catalog; a title that won't fit drops its subtitle, then cuts back to
  its last whole word with an ellipsis.
- **Every word is a text file.** The essay, colophon and back cover are
  Markdown beside `book.toml`; counts and dates fill in from the data
  (`{books}`, `{date}`, `{sizes}`). Check every claim against the data: the
  first draft said "I measured some with a ruler" when the data had no
  measured books.
- **The running line** (`[shelf] running`): one line of type across the top
  of every shelf spread, sized by measuring the type so it starts on the
  first spread and ends on the last. It breaks at spaces wherever the paper
  is cut and runs on wherever it isn't. After Jerome Agel's paperbacks with
  Quentin Fiore (*I Seem to Be a Verb*, 1970), an inspiration more than a
  rule.
- **The cover shows the whole collection at once**, every book packed into
  one bookcase at the largest scale that fits, with the title and back text
  on label cards (the website's shelf label, in print). Inside, the book
  walks the shelf.
- **No page is only padding.** The page count is padded to even so the
  colophon lands last; the padding page became a picture page instead of
  a blank.
- **Outputs:** pages in reading order (to look at and share), the same as
  spreads, and the cover; with `[riso]`, a master per drum and the French
  fold (below). `bjook site` gives the book a page: the cover, every spread
  in one row that scrolls sideways, and every file to download, riso
  masters included.

## Book documentation: a finished book on the web

How a made book is shown once it exists: a catalog card, a book page, a
case study. Bjook's `site` is the book read on screen; this is the book shown
as an object. Taken from Set Margins' catalog (setmargins.press/books,
2026-11-30), translated into the kit's tokens.

- **Every book gets a number.** Assigned in order, never reused, never
  renumbered. It sits top left on the card and hangs in the margin on the
  book's page, set like a folio. It is the book's ID in URLs and file names
  too (`/books/007/`, `007-cover.jpg`).
- **One cover shot: flat, front-on, centered, true proportion.** Every cover
  sits on the same ground at the same height cap, so a 4.25in book is
  visibly smaller than an 8.5in one, and a strip stays a strip. The empty
  space around it absorbs the difference. Not a lifestyle shot, not a hand
  holding it, not a 3D render.
- **Depth lives in the photograph, not the page.** If a cover needs to read
  as an object, the shadow is shot or baked into the image file. The page
  stays flat: no `box-shadow`, no radius, rules and space as everywhere
  else (Set Margins' covers carry a soft shadow; their CSS has none).
- **Then the spreads.** The book page runs cover, then interior spreads at
  the same angle and ground, in reading order. The spreads are the argument
  that it is a book and not a poster.
- **A fixed two-line caption.** Title over author on the left, the fact
  that changes (price, status, year) over the action on the right. Every
  card, no exceptions. A title cut with an ellipsis keeps its full text in
  the markup (`title` attribute is not enough; put it in the link's
  accessible name).
- **Status is one word, top right.** *Forthcoming*, *New*, *Out of print*.
  It is the only color the catalog itself spends, and it uses the accent or
  a named status token, never a fresh hue. Check it: Set Margins' purple
  *Forthcoming* (#C241FF on white) is 3.82:1 and fails AA at 16px. Their blue
  *New!* is 7.61:1. Color is never the only signal; the word carries it.
- **A spec line, always.** Trim size, pages, binding, paper, printing
  method, edition and run, year, ISBN when there is one. It reads as a spec
  sheet, not sales copy, in the order a printer would ask for it.
- **Keep the original script.** A bilingual or non-Latin title is shown
  whole, at full weight, not romanized and not demoted to a subtitle.
- **Alt text describes the cover**, not "book cover": the type, the image,
  the color, what a sighted reader gets at a glance.
- **The interface steps back.** The covers carry the color; the chrome is
  the kit's ground, ink and rules. A catalog page should look calm with the
  images turned off and loud with them on.
- **Mobile first, as always.** The card grid is one column at base and
  wraps by width; the book page stacks image over text. Set Margins'
  desktop split (images left, text right) is a `55rem` layer, not the
  starting point.
- **Lists are type, not thumbnails.** An index of people or titles is large
  set names between full-width rules, with an A–Z jump bar above
  (setmargins.press/people). It loads nothing and scans fast.

## Risograph

A starting ideology for riso printing, from *A Library* (2026-11-26), on
the MICA riso.

- **Give the second ink a reason.** In *A Library*, black is the record
  (the data, the structure, the text) and green is the voice (the quote,
  the mark, the picture, and the spines of the books the essay names). That's this book's logic, not a rule: each piece
  finds its own. The green is a callback to *I Seem to Be a Verb*, whose
  giant sentence through the spreads the running line references; it isn't
  a house second color.
- **Accent comes from better material, not a highlight.** Visual interest
  from a better quote or a better image beats coloring part of the record
  to have something colored (see the tell "A highlight with no reason").
- **Keep the second ink away from the black**, so registration doesn't
  matter: its own band, its own page. When the two have to meet,
  **overprint** instead: the second ink as a plain block under the black,
  which prints its line work and type over it as usual. Each drum is whole
  on its own, so a slip only moves the block under lines already there.
  *A Library*'s green spines (2026-11-27).
- **French fold for one-sided printing.** Each leaf is two facing pages
  side by side, printed on one side and folded at the outer edge. Nothing
  has to back up, and wet ink never touches the back of the next sheet.
- **Print on paper that's already waiting** (Ethos: reuse collected
  materials first). Old one-sided sheets go blank side out; the old
  printing folds inside the leaf. One 11 × 8.5 leaf
  centered on old 11 × 17 leaves room for the riso's unprinted edge (about
  ⅕in) and the cuts.
- **Masters are always black**, one per drum, from the same layout so they
  register, with a preview in the real ink colors. Screen colors for riso
  inks are stand-ins (green `#00A95C`, gold `#C2A14D`), kept in each book's
  `book.toml`, not the kit: riso is one output method among several.
- **Colored paper is a master like any other.** *A Library*'s cover is
  gold ink on black paper, mastered black on white; what's white on the
  master is the paper showing. Thin rules go a little heavier (0.6pt)
  for a pale ink on a dark paper.

### Essays (`kind = "essays"`): content picks the typesetting, not a person

Chapters whose typesetting is computed from each chapter's own prose, not
chosen per chapter by hand. First built as its own standalone pipeline
against `lectureScripts/booklet-new-design-commons` (nine essays on
tools, culture and ecology as commons) before the shared bjook machinery
(fonts, `@page`/margin boxes, the preview, snapshots) made it worth
folding in as a fourth kind. Unlike poems, essays lean on pandoc for real
prose — footnotes, blockquotes, tables.

The brief this answers: *typeface and page template should shift chapter
to chapter, driven by the content itself.* First attempt made every
numeric property continuous — leading, margin, indent, all lerped between
two invented endpoints per chapter. Wrong in a specific way: a continuous
dial only ever produces dial-sized differences. Turning a knob doesn't
make a different machine. What reads as *meaningfully* different is a
different **system** — different grid logic, different alignment,
different relationship between type and page — so the top-level choice
has to be discrete, and it isn't invented:

- **Manutius** (the Aldine press, Venice, ~1495-1515): justified,
  hyphenated, tight, serif, single narrow column, a rubricated accent
  standing in for the hand-colored capitals Aldus's printers left space
  for. The default — most essay writing is discursive, citation-or-
  quotation-leaning prose.
- **Brockmann** (Swiss International Typographic Style — Emil Ruder,
  Josef Müller-Brockmann, ~1950s-60s): strict grid, flush-left
  ragged-right — Ruder and Müller-Brockmann both argued justification
  distorts natural word rhythm, not a fallback choice — sans-serif only,
  hierarchy from weight alone, a large grid-module numeral as the one
  structural flourish. Picked when a chapter's instructional-label
  density outscores its apparatus (footnote + quotation) density.

Five metrics, computed from each chapter's text and normalized against
the book's own range (not fixed thresholds — the same essay reads
differently depending what else is in the book with it), decide the
template and then modulate *within* it:

- **Direct address** (second-person pronoun + question density) → the
  Manutius h1 rule weight, within-template only.
- **Sentence rhythm** (average sentence length) → leading; in Brockmann,
  also the exact paragraph gap (one full line-height, so a paragraph
  break reads as a real line-return, never a sliver of space — indent
  and inter-paragraph margin are two different, mutually exclusive ways
  of marking a new paragraph, not two ends of a dial, and blending them
  continuously leaves *both* a partial indent and a partial gap at any
  point between the extremes, which is neither convention).
- **Chapter length** (word count) → title size.
- **Instructional density** (`**Bold-lead**` paragraphs per 1000 words)
  → half the template decision, and within Manutius, the accent color on
  that leading bold phrase.
- **Apparatus density** (footnotes + blockquote share) → the other half
  of the template decision, and within Manutius, outer margin width —
  Tufte-style space reserved for citation/marginalia, not filled in yet,
  on the chapters that lean on outside material. The widening is added
  to the book's own `[page] outside` margin (0 to 0.6in), never an
  absolute width, so the same rule holds on a 6×9 booklet and an
  8.5×11 collected volume. On a letter page the base margin itself has
  to be wide (1.75in in `lectureScripts/books/encyclopedia`) or a single
  Manutius column runs to ~100 characters.

Recurring ideas across chapters (`themes.txt`) get linked back to the
chapter they started in, once per later chapter — not every repeat, one
nod per chapter is a signal, ten is noise — with the actual printed page
number computed at render time via WeasyPrint's `target-counter()`, same
mechanism as the table of contents.

What this deliberately doesn't do: invent a typeface pairing (the kit's
OFL-only, self-hosted rule applies here too — Manutius/Brockmann
differentiate through weight, spacing, margin and column, not by
swapping in unlicensed display faces); auto-resolve a chapter whose
`status: canonical-elsewhere` flags an unresolved editorial decision
about which draft wins (render a placeholder naming where the real text
lives instead); or hand-pick a chapter's numbers when they look wrong
(fix why the text scores that way, or move the lerp bounds — don't
special-case one file).

**A book drawn from a source that keeps changing is dated by its
source.** `[essays] source` names the git repo the book is drawn from;
the edition's date is that repo's last commit (or `[essays] date` by
hand). The date sits under the author on the title page, `{date}` and
`{commit}` fill in anywhere in a chapter, and the PDF is named
`<slug>-<date>.pdf`, so editions sit side by side instead of overwriting
each other. Same idea as *A Library* carrying the date of its catalog.
First used for *Wjerk Design Systems* (`wjerk-design-systems`),
the field guide to this file, drawn from this repo (2026-12-03).

**Examples in a chapter don't count as its prose.** The five metrics
read the chapter with fenced code, HTML tags and inline code taken out;
an example's visible text stays in. Before this, a chapter of drawn
swatches and specimens scored as 38-word sentences of markup
(2026-12-03).

### Variable books (`kind = "variable"`)

Plain text pages in a variable font, a different instance on every page
(first try 2026-12-11, not yet seen on paper). Half letter, Amstelvar at
10/14pt, ragged right, no pictures, the axis values printed at the foot.

- **Each axis cycles on its own**, `[low, page one, high, pages per cycle]`,
  with unequal cycle lengths, so neighboring pages are close and the book
  drifts rather than jumps.
- **Size, leading and margins hold still.** Only the font moves, so line
  length and the words on a page change because of it.
- **Chrome sets this kind, not WeasyPrint.** A page's axes have to be known
  before its lines break. It prints a static cut of the font per page:
  Chrome writes a variable font into a PDF as Type 3, which printers refuse.

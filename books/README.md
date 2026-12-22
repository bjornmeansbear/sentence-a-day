# books/

Sources for books made from this repo's writing with [Bjook](https://github.com/bjornmeansbear/bjook), shelved at [bjornmeansbook.com](https://www.bjornmeansbook.com/).

## Where things live

- **The writing stays here.** The tiddlers and the year files (`archive/SAD2019.md` …) are the source. A book folder holds only what makes it a book: `book.toml` (page, type, colophon), `order.txt` (the sequence), and either `poems/` or `pages/` + `text/`.
- **`build/` is disposable** and gitignored. `bjook build` remakes it.
- **`~/Code/bjornmeansbook` is output only.** Never edit it. Publishing writes into it.
- **When a book gets its own repo:** only when it's a project of its own with its own source, like `~/Code/a-poem-a-day`, which pulls from an Are.na channel. Books made from this repo's writing stay here.

## The books so far

| Folder | Kind | Source | Status |
|---|---|---|---|
| `sentence-a-day-2019/` | poems, half-letter booklet | `archive/SAD2019.md`: each month is a poem, each day a stanza | First proof, 92 pages |
| `sentence-a-day-2021/` | poems, half-letter booklet | `archive/SAD2021.txt`, January–March (45 days), opening with the one 2020 sentence | First proof, 24 pages. The June 2021 journal isn't in it: those are long dated entries, not sentences. |
| `the-libre-designer/` | paper, tabloid | Ten TLDZine tiddlers, copied to `text/`: Why Libre Design? on the front, then the talk, Where Did I Start, F/LOS Regularly, the F/LOS Daily pieces, and References on the back | Second proof, 12 pages (2 blank) |
| `sustainabilitist-manifesto/` | poems, half-letter booklet | The manifesto's intro, its principle tiddlers in its order, and "Flux" | First proof. Thrift is new (2026), written for the booklet; its 2009 vernacular definition is in the Thrift tiddler. `style.css` turns off the poem hanging indent for prose. |

## Commands

From the repo root:

```sh
alias bjook=~/Code/bjook/bjook

# A Sentence A Day: year file -> one poem per month (keeps poems you've edited)
python3 books/sad-to-poems.py archive/SAD2019.md books/sentence-a-day-2019

# The Libre Designer: tiddlers -> Markdown the paper pulls in (overwrites)
python3 books/tiddler-to-md.py books/the-libre-designer/text "Free Means Freedom" "How Bazaar"

# Build, or watch with a live preview at http://127.0.0.1:8642/preview.html
cd books/sentence-a-day-2019 && bjook build
cd books/sentence-a-day-2019 && bjook watch

# Publish: write the book into the shelf site, then commit and push THAT repo
bjook site --out ~/Code/bjornmeansbook
```

## About 2020

There is no 2020 year. The `2020` branch and the README hold one sentence (Jan 13, 2020: "Off to a slow start…"), then "Back at this after a break for 2020." It could open a 2021 book as a one-page interlude.

**2021 is two formats in one file.** January–March are dated sentences (45 of them, like 2019). From June 1 on, each day is a longer journal entry with a place heading ("Baltimore MD, Dining Table"), sub-headings, and CO₂ readings. That second half reads better as prose than as poems. Options: a poems book of the sentences plus a paper of the June journal, or one book with a prose layout (below).

## Tiddler collections that could be booklets

By tag, public tiddlers only, ranked by how finished the writing is:

| Collection | Size | Fits | Why |
|---|---|---|---|
| **Principle** (the manifesto) | 21 principles | poems | Done: `sustainabilitist-manifesto/`. Finished, short, already ordered. |
| **Teaching Philosophy** | 13 tiddlers, 2.9k words | poems or prose | One paragraph-tiddler per page (A Good Teacher, On Practicing, Complexity…). Good for students and job files. |
| **Questions** | 62 tiddlers, 5.8k words | poems | "I only ever have more questions." A book of questions, one per page. |
| **Quote** | 235 tiddlers, 7.6k words | poems | A commonplace book. Each needs its attribution line, and they're other people's words: fine to collect with credit, check before selling. |
| **From Ideology to Ecology** | 25 tiddlers, ordered, 9.4k words | paper | Already a booklet before it was cut up; its tag tiddler has the order. |
| **Packaging** | 17 tiddlers, 3.1k words | paper or poems | The 2019 talk, cut into tiddlers on Nov 4. |
| **Form, Content, Context** | 36 tiddlers, 13k words | paper | Ties to the Telesis essay; could be its companion. |
| **Chair-ness + SDCSC** | 44 + 26 (ordered), ~14k words | paper or image catalogue | The chair case-study chapter, with the Are.na archive for pictures. |
| **New Design Commons** (NDC00) | 24 ordered, ~18k words | paper | A long talk/essay, already sequenced. |
| **Definition** | 165 tiddlers, 11.7k words; an ordered list of 51 | glossary | Includes the electrification terms. |
| **EssayADay** | 138 tiddlers, 38k words | prose book, or a series of papers | The largest body of prose. Needs choosing. |
| **Sound Machine Dream / Review** | 58 album reviews, 15k words | paper | A music zine. Album art needs permission to print. |

## Layouts Bjook doesn't have yet

Bjook makes **poems**, **paper** and **shelf**. These collections ask for more:

1. **Prose** (essays, journal entries, Teaching Philosophy): body paragraphs with a first-line indent or a space between them, headings inside a piece, footnotes, and a sources list at the end. The manifesto works around it with one CSS rule. A real prose kind would also handle the 2021 journal and EssayADay.
2. **Glossary** (Definition, electrification terms): term and definition, alphabetical, two columns, with running heads that show the first and last term on the page.
3. **Cards** (Principles, Questions, Prompt (25), Oblique-style decks): one item per card, imposed several to a sheet, cut apart. A printed partner to the Oblique tool.
4. **Quote book**: the quote set large, attribution and source small underneath. Close to poems, with an attribution field.
5. **Catalogue with pictures** (Chair-ness, Object, Album): image, name, caption, in a grid. The **shelf** kind does this for book spines only.
6. **Three speeds** (the Telesis essay): pattern names, bold ledes, and full text set at three type levels, so the page can be skimmed or read in full.
7. **Links as page numbers**: in a book made from the wiki, a `[[link]]` to another tiddler in the same book could print as "(see p. 12)". That keeps the wiki's connections on paper.

Numbers 1 and 2 would unlock the most of the collections above. Number 7 is the most Bjørnpaedia of them.

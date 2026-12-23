# TiddlyWiki Customizations

Notes on what's been customized in `sad2021tw/` beyond a stock TiddlyWiki install, and how the templating system works, so future tweaks are easier to reason about.

First written 2026-07-01. The view-template, palette and CSS sections were brought up to date on 2026-10-08. For the design reasoning behind the static site's look (palette mapping, link colours, the nav pattern), see "Using the kit in a TiddlyWiki static site" in `~/Code/color-system-and-guidelines/RULES.md`.

## Editing while the dev server is running

`tiddlywiki sad2021tw --listen` reads the `.tid` files once, at startup. It does not watch them.

- **A file edited on disk while the server runs is invisible to the wiki**, and the server will overwrite it the next time that tiddler is saved from the browser.
- So with the server running, change tiddlers through the browser or through its HTTP API (`PUT /recipes/default/tiddlers/<title>` with the header `X-Requested-With: TiddlyWiki`). The server then writes the file itself.
- With the server stopped, edit the files directly. Changes load on the next start.
- Check which case you are in first: `pgrep -f "tiddlywiki sad2021tw"`.

To try a template change without touching the live wiki, copy `tiddlywiki.info`, `tiddlers/` and `plugins/` to a scratch folder and render there with `tiddlywiki <copy> --render`. Templates that call global macros such as `<<list-links>>` need them imported in the test (`\import [all[shadows+tiddlers]tag[$:/tags/Macro]!has[draft.of]]`), or the lists come out empty.

## Bug fixed: double theme causing "bold/ghosted" sidebar text

`sad2021tw/tiddlywiki.info` used to list two themes:

```json
"themes": [
    "tiddlywiki/vanilla",
    "tiddlywiki/snowwhite"
]
```

TiddlyWiki doesn't gate theme CSS behind "which theme is selected" — `$:/core/ui/PageStylesheet` concatenates *every* tiddler tagged `$:/tags/Stylesheet`, and both themes' base stylesheets carry that tag. So Snow White's CSS was stacking on top of Vanilla's, unconditionally, all the time.

Snow White's stylesheet (`node_modules/tiddlywiki/themes/tiddlywiki/snowwhite/base.tid`) adds:

```css
.tc-sidebar-header {
    text-shadow: 0 1px 0 <<colour sidebar-foreground-shadow>>;
}
```

plus assorted box-shadows/gradients on buttons, tabs, and controls. That produced the "letters duplicated on top of themselves" look in the sidebar — a real `text-shadow` ghost offset, compounded by extra shadows on the icon row and tabs.

**Fix:** removed `"tiddlywiki/snowwhite"` from the `themes` array — only Vanilla is loaded now. All the custom `$:/themes/tiddlywiki/vanilla/metrics/*` tiddlers confirm Vanilla was always the intended theme.

## Inventory of customizations

### Static-build templates (used by `build.sh`)

Re-checked against the files on 2026-10-08.

- **`$:/core/templates/static.tiddler.html`** (`$__core_templates_static.tiddler.html.tid`) — full override of the core shadow tiddler; the page shell for every individual tiddler page. In order it outputs: the `<head>` (viewport, favicon links, `static.css`), the **`WjerkNav`** header and nav, then a **`.wjerk-tiddler-columns`** wrapper holding two things side by side: the tiddler itself (rendered through `$:/core/ui/ViewTemplate`, so every ViewTemplate fragment below appears on the published page) and a sidebar containing **`SiteIntro`**. The pre-edit version is kept as `$:/core/templates/static.tiddler.html ~ orig` for diffing.
- **`$:/core/templates/static.template.css`** (`$__core_templates_static.template.css.tid`) — builds `static.css` from the boot CSS plus everything tagged `$:/tags/Stylesheet`, then adds static-only rules:
  - **Missing links** get pink text, a dotted underline and a "(TBA)" suffix, because on the static site a missing link has nothing behind it but the 404 page.
  - **Two columns from 960px up:** `.wjerk-tiddler-columns` is a flex row, tiddler 60% and sidebar 40%. The wrapper exists so these rules out-rank the vanilla theme's fixed-position sidebar. Below 960px the two stack, with gutters set in `OOKB Styles.css`.
  - It starts with `\rules except dash` so `var(--color-*)` survives.
- **`$:/core/templates/static.template.html`** (`$__core_templates_static.template.html` + `.meta`) — the homepage shell. It was stock in July; it is now customized: favicon links, `static/static.css`, the body from **`IndexPageBody`**, and a `vendor/list.min.js` script that filters the entry list as you type. A short inline script after it announces the number of matches.

`build.sh` finishes by stamping every page's stylesheet link with a version (`static.css?v=` plus the first 8 characters of the file's checksum). Cloudflare caches the stylesheet for four hours, and without the stamp a publish could pair new pages with an old stylesheet. The templates themselves still say plain `static.css`; the stamp is added to the built files.

Supporting tiddlers, all tagged `hide`:

- **`WjerkNav`** — the header (logo as an inline image, blurb) and the nav list. Used by both static shells only. Until 2026-10-23 it was also shown at the top of the local wiki through `WjerkNavPageSegment` (tagged `$:/tags/PageTemplate`); that tiddler was deleted so the header appears only on the published site. Restore it from git to bring the header back locally.
- **`SiteIntro`** — the site title and description paragraph. Sidebar on tiddler pages, intro on the homepage.
- **`IndexPageBody`** — the homepage body: `WjerkNav`, `SiteIntro`, the **doors**, a search box, and the list of every published tiddler. Since 2026-10-26 the full list is always on show again, as touching edge-to-edge blocks like the doors (two, three or four across), right under a full-width search field; typing filters it in place. The 2026-10-08 fold and its "Show the full list" button are gone. The search field's active state turns its ground pale pink and the "Search all … pages" band above it pink. Each tile carries the same kind classes as the river cards (the `$:/tags/ClassFilters/TiddlerTemplate` filters, run per item with `storyTiddler` set), so the list is tinted by kind: your writing on cream, the collection colored, with the Collected doors as the key. The homepage ends with **`WjerkFooter`** (tagged `hide`): four lists modeled on a.wjerk.shop's footer (about, how it's made and its source, links, credits). Put `{{WjerkFooter}}` in another template to add it elsewhere. Since 2026-10-26 the search box and list live in **`EntryList`** (tagged `hide`), shared by the homepage and **`search.html`**. search.html is rendered from `$:/wjerk/templates/static.search.html` (a copy of the homepage shell with **`SearchPageBody`** as its body; keep the two in step) and is where the sidebar search on every page lands (`?q=word`). `tiddlywiki.info` renders it and `publish.sh` copies it. The sidebar title "Bjørnpaedia" links to the site root.
- **`HomeDoors`** (dictionary tiddler, tagged `hide`) — the homepage's table of contents. Its `list` field names the tags that get a door, in order; its text gives each a label (`Principle: Principles`). Each door links to that tag's own page and shows how many published pages carry the tag. To add, remove or reorder doors, edit the `list` field. Since 2026-10-23 the doors are two lists. The `list` field holds your writing (Big Ideas, Principles, Essays, Lectures, Projects, Assignments, Questions, Essay a Day, Journal: three per row from 40rem, a 3×3). A second field, **`collection`**, holds the collected kinds (Definitions, Quotes, Sources, Objects, People), shown under a "Collected" band, five in a row from 55rem. Each door's `<li>` carries `data-door`, and `OOKB Styles` tints the collection doors with the river's kind colors. Kind tags: **`Object`** is a specific made thing (chairs, Tetra Pak); **`Assignment`** is a class project brief (the "Project: …" tiddlers), while `Project` stays for your own projects. Pages that carry none of the door tags are reached by search, links, or the full list.
  - Its **`start` field** lists the "Start here" pages shown above the doors: a handful to hand a stranger first.
  - Since 2026-10-26 the homepage section labels ("Start here", "Browse by kind", "Collected") are dark bands, and each Start here card's "More on …" footer is a thin rule on the card's cream. From 40rem the Start here list is a 12-column grid with each card a two-row subgrid, so the footer rules in a row line up whatever their line count; a short last row still stretches to fill.
  - The sentence under each door and each start page is that tiddler's own **`description` field**. The same sentence prints as "Summary" in the top matter of the page itself, so it is written once and shown in two places. No `description`, no sentence.

`tiddlywiki.info` uses that same filter (`[!is[system]] +[!tag[private]] +[!tag[hide]] +[!prefix[.]]`) to choose which tiddlers get a page. Tagging a tiddler `hide` or `private` keeps it off the published site.

### Per-tiddler view additions (`$:/tags/ViewTemplate`)
The `list:` field on `$:/tags/ViewTemplate` controls which fragments render for every tiddler, in order: title → unfold → subtitle → WordCount editor hook → tags → WordCount display → classic body → **MetaInfoTemplate** → body → import → plugin → **TagExplorer** → **DateExplorer** → **LinkExplorer**.

Custom fragments (all tagged `$:/tags/ViewTemplate hide`):
- `MetaInfoTemplate.tid` — the field table at the top of a tiddler (author, ISBN, publisher, year, URL and so on). Since 2026-10-08 it has no block per field; it loops over the list in `MetaInfoFields` (below) and prints a row for each listed field the tiddler has a value for.
- `TagExplorer.tid` — "Tagged with X" list of sibling tiddlers.
- `DateExplorer.tid` — "Also Created This Day" / "Modified This Day" (for tiddlers tagged `EssayADay`). Leaves out tiddlers tagged `private` or `hide`, like the other explorers, so the site does not name or link pages it does not publish.
- `LinkExplorer.tid` — Inbound/Outbound link tables. Since 2026-10-08 it also counts links stored in fields (below).

These fragments run on the published static pages too: the static tiddler template renders `$:/core/ui/ViewTemplate`.

### The field table: `MetaInfoFields` and `Field Audit`

- **`MetaInfoFields`** (a dictionary tiddler, saved as `MetaInfoFields` + `MetaInfoFields.meta`, tagged `hide`) is the one place that decides what the top matter prints.
  - Its **`list` field** names the fields to print, in display order.
  - Its **text** gives each a label, one per line: `monoskop: Monoskop`. A field with no label line prints under its own name.
  - Its **`ignore` field** names fields that should never be offered (internal ones like `tmap.id`, `caption`, `subtitle`).
- **To print a new field:** add its name to the `list` field, or open `Field Audit` and click **show**. No template editing.
- **`Field Audit`** (tagged `hide`) lists every field in use on non-system tiddlers that is neither printed nor ignored, with a count and an example, and a **show** / **ignore** button per row.
- Two list entries are special-cased inside the template: `city` prints the combined "Written from" row (`city`, `state`, `location`), and `coverurl` prints the cover image.
- Field names: lowercase letters, digits, hyphens, underscores. Dots work (`are.na`).
- Empty fields never print. The "New Source" button creates a dozen empty ones on purpose.

### Links in fields

TiddlyWiki's `links[]` and `backlinks[]` only read a tiddler's body text. A tag is tracked separately (`tagging[]`), and `[[Name]]` in a field is not a link to it at all. Moving an author from the body into the `author` field therefore removes the link.

`LinkExplorer` compensates:

- **Inbound** = `backlinks[]` plus every tiddler that has `[[This Title]]` in any field listed in `MetaInfoFields`.
- **Outbound** = `links[]` plus every `[[Title]]` in this tiddler's listed fields.
- Only double-bracketed names count, so `[[Ellen Lupton]] and Jennifer Cole Phillips` links to Ellen Lupton only.
- A field only takes part once it is on the `MetaInfoFields` list. `source` holds bracketed links in several tiddlers and is not on the list yet.
- Inbound leaves out tiddlers tagged `private` or `hide`. Outbound is not filtered.
- Tags are deliberately not folded in; the pills and `TagExplorer` already cover them.

Core features that depend on real links (the info panel's References tab, relink, the missing-tiddlers list) still do not see field links.

### Links to Wjerk case studies: the `casestudy` field

A tiddler that has a case study on a.wjerk.shop carries a `casestudy` field, which prints as a "Case study" row in the top matter:

```
casestudy: [[Chair-ness at a.wjerk.shop|https://a.wjerk.shop/case-study-chairness]]
```

The field is never typed by hand. The pairing is recorded once, in `~/Code/a.wjerk.shop/connections.json` (each case study names its write-ups under `"tiddler"`, linked both ways, and pages that only touch on it under `"related"`, linked from the tiddler only), and two things read it:

- the a.wjerk.shop build, which prints "Essay: the full write-up on …" on the case study page;
- `sad2021tw/scripts/case-study-links.py`, which sets the `casestudy` field on each named tiddler.

To connect a new pair, add the tiddler's title to `connections.json` and run `python3 sad2021tw/scripts/case-study-links.py` (add `--dry-run` to preview). It works whether or not the dev server is running, and reports any title in the file that matches no tiddler.

`LinkExplorer` ignores a field value of the form `[[label|address]]`, so the case study does not show up as a missing page under Outbound.

### Links to the library: the `library` field

A book, album or person that's also in the library (library.wjerk.shop) carries a `library` field, which prints as a "Library" row in the top matter, right after "Case study":

```
library: [[On my shelf at library.wjerk.shop|https://library.wjerk.shop/book/how-buildings-learn-what-happens-after-they-re-built]]
library: [[2 books at library.wjerk.shop|https://library.wjerk.shop/?author=Stewart%20Brand]]
```

Two editions on the shelf get one link each, labeled by year. Like `casestudy`, the field is never typed by hand: `sad2021tw/scripts/library-links.py` matches the library's catalog (`~/Code/library/src/lib/data/library.json`) against the wiki and sets it. A book matches a tiddler tagged Source, Book or Album by ISBN (`isbn`, `isbn-13` or `isbn-10`), or failing that by title, with an author surname in common when both name one. A tiddler matched by title alone that has no ISBN gets the library's in its `isbn` field, so the match is certain from then on; with two editions on the shelf, the newer one's. The script lists the rest, books with no ISBN on either side, for checking. A person matches a tiddler tagged Author or People Doing People Things by name.

The same run writes `~/Code/library/data/bjornpaedia.json`, each library book's published page here, which the library's sync turns into a "My notes on bjornpaedia" link on the book. Only pages live in `~/Code/bjornpaedia/static/` go in, so a `private` or `hide` tiddler is never linked to from the library.

Run it after a new source tiddler or a library sync: `python3 sad2021tw/scripts/library-links.py` (add `--dry-run` to preview), then publish the wiki and commit `data/bjornpaedia.json` in the library repo. Both this script and `case-study-links.py` write through `sad2021tw/scripts/tidfields.py`, which uses the dev server when it's running and the .tid files when it isn't.

### Links to the teaching site: the `teaching` field

Each class project has a short tiddler here, `Project: …`, tagged `Assignment`: the idea in a sentence or two, and a link. Notion's Course Projects database is the list and teaching.kristianbjornard.com is where the brief lives. The tiddler names its project once, in a `teaching-slug` field, and `sad2021tw/scripts/teaching-links.py` turns that into the `teaching` field, which prints as a "Teaching" row.

Run it after a teaching-site sync: `python3 sad2021tw/scripts/teaching-links.py` (add `--dry-run` to preview). It reports projects that have no tiddler yet, and moves a link to the project's own page once its brief is on the site.

### Conventions for quote and source tiddlers

- A quote tiddler is titled with the quote (or a short form of it), tagged `Quote`, with the author in the `author` field as `[[Name]]`, any link in `url`, and a `year` when known. The body is the quote in a `<<<` block, with the source work after the closing `<<<`.
- A quote pulled out of an essay or note keeps its place there too. The quote tiddler ends with a line naming where it is used and what it sits near: `Quoted in [[Essay]]. See also [[Related page]].` That line is what gives the quote its Outbound links and puts it under Inbound on those pages.
- Notes pasted from old text files are full of CamelCase names (SubRosa, YouTube) that TiddlyWiki turns into links. Start such a tiddler's text with `\rules except wikilink`. Explicit `[[links]]` still work.

### Toolbar/button customization
- `$:/tags/PageControls` — reordered stock buttons, inserted two custom quick-create shortcuts: "New 02021 EAD" and "New Source".
- `$:/tags/EditorToolbar` — includes overridden `linkify`/`transcludify` buttons.

### Palette
- The active palette is **`$:/palettes/Wjerk`** (`sad2021tw/tiddlers/$__palettes_Wjerk`): the kit colors, with warm White ground, brown-black ink, cornflower links and a pink accent. `$:/palette` points to it. This closes the July open question about the stock ContrastLight palette being active.
- The older `$:/palettes/ContrastLight-BjornMeansTweaks` is still in the repo, unused.
- The palette holds literal hex values because TiddlyWiki does colour math on them. `Wjerk Tokens` (below) re-exposes them as CSS variables.
- **A palette entry can land on more than one background.** `tiddler-controls-foreground-selected` colours the selected toolbar icon on the page ground *and* the editor-toolbar icons on dark buttons. Check every place an entry is used before changing it; changing this one to suit the light ground made the editor toolbar unreadable (2026-10-06). The pairings that fail on one ground are corrected in `OOKB Styles.css`, not in the palette.
- 2026-10-06/08: `sidebar-controls-foreground-hover` had been set to the background colour, so page-control icons vanished on hover. It and `tiddler-controls-foreground-hover` are now `wjerk-accent`. The selected green was snapped to the kit's `green-4` (`#89A271`).

### Custom CSS
- `OOKB Styles.css` (`sad2021tw/tiddlers/OOKB Styles.css`, meta at `OOKB Styles.css.meta`) — stylesheet tiddler of about 380 lines, tagged `$:/tags/Stylesheet hide`. This is the right home for future pure-CSS tweaks. It ends with a commented "Toolbar icon states" block that records each icon/background pairing and its contrast ratio.
- `Wjerk Tokens.tid` — tagged `$:/tags/Stylesheet hide`. Reads the active palette and writes the kit's semantic tokens (`--color-bg`, `--color-text`, `--color-accent`…) so `OOKB Styles.css` can use `var(--color-*)`. It starts with `\rules except dash`, because wikitext otherwise turns `--` into an en dash and breaks every custom-property name.
- Stylesheet tiddlers load in title order, and `$:/…` sorts before `OOKB Styles`, so this file's rules come after the theme's and win at equal specificity. Its overrides rely on that.

### Kind colors in the story river (local wiki only)

Since 2026-10-23, cards in the local river are tinted by what kind of thing they are. Your own writing stays on the plain ground; a tint marks something brought in:

| Tint | Kinds (tags) | Label |
|---|---|---|
| gray | Definition | DEFINITION |
| yellow | Quote | QUOTE |
| cornflower | Object | OBJECT |
| cornflower | Source, Book, Album, Web | SOURCE |
| orange | People Doing People Things | PERSON |

- **`$:/wjerk/KindClasses`** (tagged `$:/tags/ClassFilters/TiddlerTemplate`) adds the classes to each card. One `:else` line per kind; the first match wins, so the order is the precedence. `Review` comes first and maps to `kind-own` (no tint), because a review is your writing even when it is about an album. To add a kind or change the order, edit this tiddler.
- **`$:/wjerk/KindColors.css`** (tagged `$:/tags/Stylesheet`) sets the tints and the small uppercase label above the title. It also redefines `--color-surface-muted` on each kind of card as that hue's step 3, so the header bands inside it (Tagged with, Inbound/Outbound, the field-table keys) take a darker shade of the card color instead of the cream. Every rule is scoped to `.tc-story-river:not(.tc-static-story-river)`, so the rules land in `static.css` but match nothing on the published site.
- **`$:/wjerk/RawClasses`** (also a class filter) marks raw material: tagged note, Paper Scraps or Journal, unless also tagged Essays, Principle or Big Ideas. Those cards get a dashed edge instead of a solid one. It is a separate idea from the kind, so it goes on the line, not the color: a raw quote is yellow and dashed. (`roam-import` used to count too; it was removed 2026-12-23.) `note` is the tag that keeps something marked rough.
- The tints, the contrast figures and why pink is left out are in the design repo, `RULES.md` "Color: tints behind text" → "Kind tints for cards".

### Plugins (extend the system, not templates per se)
- `OokTech/WordCount` — word count display + editor hook, wired into `$:/tags/ViewTemplate`.
- `flibbles/relink` and `flibbles/relink-titles` — keep links updated when tiddler titles change.
- `snowgoon88/edit-comptext` — custom plugin, source in `sad2021tw/plugins/edit-comptext`.

**Removed:** `danielo515/ContextPlugin` (search-result context highlighting) was removed on 2026-07-01 — its `<$context>` widget calls `dots.cloneNode()`, which TiddlyWiki's server-side/Node rendering environment doesn't implement. This crashed every static build after ~69 of ~1516 tiddlers and prevented `static/static.css` from ever being generated. See the Publishing section in `CLAUDE.md`.

## How TiddlyWiki templating works (for future tweaks)

1. **Full override** — give a tiddler the exact same title as a core/theme shadow tiddler (e.g. `$:/core/templates/static.tiddler.html`). Completely replaces the shadow. Powerful, but you own all future drift from upstream. Good practice: keep a backup copy of the original (as done with the `~ orig` tiddler) so you can diff against it later.
2. **List-injection (preferred for additions)** — most page regions are built from a *list* of component tiddlers tagged to a marker tiddler (`$:/tags/ViewTemplate`, `$:/tags/PageTemplate`, `$:/tags/PageControls`, `$:/tags/EditorToolbar`, `$:/tags/SideBarSegment`, etc.). Create a new tiddler, tag it appropriately, then edit the tag tiddler's `list:` field to position it. This is how MetaInfoTemplate/LinkExplorer/etc. were added — non-destructive and composable.
3. **Palette/theme swap** — `$:/palette` and `$:/theme` are pointer tiddlers referencing a `$:/palettes/<name>` or `$:/themes/<name>` tiddler. Create your own palette tiddler, then repoint `$:/palette` to it.
4. **CSS-only** — for pure visual tweaks, prefer adding to `OOKB Styles.css` (tagged `$:/tags/Stylesheet`) over touching template markup — smaller blast radius, easier to revert.
5. **One list, one loop** — when a template would repeat the same block for each of several fields or items, keep the items in a data tiddler's `list` field and loop over it (`<$list filter="[list[MetaInfoFields]]" variable="field">`). Adding an item becomes a one-word edit, and other templates can read the same list. `MetaInfoTemplate`, `LinkExplorer` and `Field Audit` all read `MetaInfoFields`.
6. **Finding the stock version to diff against** — the installed core/theme source lives in `node_modules/tiddlywiki/core/` and `node_modules/tiddlywiki/themes/` (wherever the `tiddlywiki` package is installed, e.g. via `npm ls -g tiddlywiki` or checking `which tiddlywiki`). Useful for confirming whether a shadow tiddler override actually diverges from default, and for seeing what a theme's stylesheet applies before deciding to disable or override it.

## Images

The rule: small images when they should be small. The repo stores none.

- **Kristian's own work** lives at `images.wjerk.shop`, a Cloudflare R2 bucket named `images` (set up 2026-12-22). `bash sad2021tw/scripts/add-image.sh "path/to/picture.jpg" 2009-motofone` makes a small and a large copy, uploads both and prints the line to paste. Uploading is publishing: anything there is public at once.
- **Originals stay where they are in Dropbox.** The script notes where each came from in `1 Work/images-wjerk-shop.txt` (Dropbox, not this repo).
- **Collected things** stay on Are.na. **What's on Flickr** stays there; use its small versions (`_n.jpg`) in galleries.
- Every picture gets alt text. Never reuse a name for a different picture, because browsers keep copies for a year.

## Miscellaneous Materials drafts from Are.na

`python3 sad2021tw/scripts/mm-harvest.py 2026-09 051` writes the tiddler `MM: MM051 (020260900)`: every public block added to Are.na that month, grouped into themes by the channels it was filed in, plus a list of the wiki pages created that month. The themes are the `THEMES` table at the top of the script; a channel not listed there lands under "Everything else". Add `--channel` to also make the public Are.na channel of the same name and connect the blocks to it (safe to run twice; it only adds what is missing). Private blocks and private channels are left out of both. The token comes from `.env` (`ARENA_ACCESS_TOKEN`).

## Tools outside this repo that read the tiddlers

- `~/Code/lectureScripts/scripts/tiddlers-to-md.py` renders chosen tiddlers into one Markdown file for a lecture folder (`compiled-from-tiddlers.md`). The tiddlers stay canonical; the Markdown is regenerated, never edited. Used by `lecture-pure-content/`, `lecture-everything-is-a-motion-graphic/` and `lecture-time-speed-motion/`.
- `~/Code/lectureScripts/scripts/md-to-tiddlers.py` goes the other way.

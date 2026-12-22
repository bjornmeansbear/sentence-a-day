Part of [Design Rules](#Design%20Rules). Color and type rules are on [Wjavelength](https://wjavelength.wjerk.shop/rules). The fonts are in [libreFontLibrary](https://github.com/bjornmeansbear/libreFontLibrary).

How slides, decks and unattended slideshows are made.

Moved from `RULES.md` in Wjavelength (color-system-and-guidelines) on 2026-12-22. The text is unchanged. A section name in quotes points to a section in this folder, or, for color and type, to `RULES.md` in Wjavelength.

## Presentations: the slide is not the script

Written from a measurement pass on `lectureScripts/
lecture-design-thinking/di200-wk1-deck.html` (67 slides) — every number
below comes from that deck. Expect this section to get revised against a
wider sample; see NOTES.md.

A lecture is two documents. The script carries the argument; the deck does
not. That lecture's script already exists as
`di200-wk1-reading-script.md` (45KB), which means every explanatory
paragraph on a slide is duplicated prose — the deck holding the speaker's
job and competing with the speaker to do it.

**A slide holds what speech cannot.** Four things read better in the eye
than in the ear, and a slide gets one of them:

- a name — `Emic` / `Etic`, `Research`, `Extraction`
- a list, parallel and scannable, no item longer than a line
- a comparison, because contrast is spatial and speech is linear
- a line worth quoting, sized to be read from the back of the room

**A slide never explains itself.** If a line only makes sense with the
sentence beneath it, that is a paragraph with a headline. Cut to the line
that stands alone, or drop it and say it out loud instead.

## Presentations: plain, aphoristic, unexplaining

The register is the same instinct as the `bjorn-voice` skill, one notch
harsher — the medium removes the need to argue at all. Name things, list
them, set them against each other. Nothing superfluous, no explanation,
no qualification.

This is a rule about protecting something already present, not installing
something new. Across that deck's 29 `.lead` lines and 31 headings, 72%
already run 13 words or under, and those are uniformly the strong ones:
"Consent is not transitive." "You cannot code a vibe." "Photograph both.
The photographs are identical." The break in the data is clean — under
~13 words the lines land, over it they turn into argument. The five
weakest leads are all 23–27 words.

So the failure mode is dilution, not absence. **The aphorism should be
the whole slide, not the headline on top of a paragraph.** The worst
slide in that deck (111 words, two `.rows` entries on Leonardo and the
Bauhaus) contains the line that should have been the entire slide —
"That is prototyping as a curriculum" — demoted to an inline `.accent`
span inside the explanation.

## Presentations: density, and the shrink tell

Big type, little on it. Keywords, aphorisms, comparisons; bulleted lists are
good. Not tons of explanatory text.

**Short remarks: under ten words a slide.** Measured across three decks he
built and stands behind — "On Mending," "On Making Stuff," and "Loose Threads,"
all 2026 — the content slides run **two to eight words**, median about five.
"A person can mend alone …" "Twenty questions." "Everything is material."
"You need practice." Nothing in these decks argues; every slide names.

These are **five-to-ten-minute ceremonial talks**: convocation, a faculty
assembly opening. Five to seven slides, one aphorism each, one image each.
That is a form, and its density rule is not transferable by itself.

**A long lecture is a different form and its number is not yet known.**
`di200-wk1-deck.html` is 67 slides for a full class session, at a median of ~58
words with 13 slides over 75. It is too dense — the 10 inline font-size
overrides prove that independently, and the explanatory prose is duplicated in
its own script file — but "too dense" is not the same as "should be five
words." A lecture has to carry definitions, comparisons, citations, and a
timeline, and it earns more per slide than a seven-slide address does. The
right ceiling for it will come from lecture decks he stands behind, which do
not exist in this sample yet. See NOTES.md.

The count is a symptom rather than the rule. Past roughly that length what is
on screen is *structurally* the wrong thing — explanation, which belongs to the
mouth.

**Never shrink type to fit.** `di200-wk1` carries 10 inline
`style="font-size:1.9cqw"` / `2.1cqw` overrides, each one a slide whose text
did not fit at the sheet's own scale. Every one marks a slide that should have
been split. The type scale is the instrument that tells you a slide is
over-full — spending it to hide the overflow destroys the only warning the
system gives.

## Presentations: the deck is the essay's pull-quotes

Both 2026 decks have the same architecture, and it is the practical form of
"the slide is not the script."

Write the prose first. Then pull its aphorisms — the lines that already stand
alone — and give each one a slide and an image. "On Mending" is six fragments
lifted almost verbatim from the FEC remarks: *Making gets excitement;
Maintenance gets nothing … · A person can mend alone … · Returning to the same
knots … · Where to help with the mending … · A big net takes many hands …*

Two consequences worth stating. The deck cannot hold explanation because the
explanation is still in the essay, where it belongs. And the aphorisms get
written under prose conditions — with an argument around them to earn them —
rather than being invented to fill a slide.

One dense slide per deck is fine when it is genuinely informational (the
Faculty Assembly dates), and it should look like the exception it is.

**The title is a formula.** A short abstract noun phrase, then a parenthetical
gloss in plain speech, usually opening "or,". All three 2026 decks:

- **On Mending** *(What's left to fix so we get back to what matters)*
- **On Making Stuff** *(or, why nobody will just tell you if something's good)*
- **Loose Threads** *(or, Make Hay While Society Crumbles Around Us)*

The noun phrase carries the metaphor; the parenthetical says the thing
straight, and is where the humour goes. Neither half works alone — the abstract
title without the gloss is a mood, the gloss without the title is a memo.

Punctuation carries register. "On Mending" trails five of six fragments on an
ellipsis — the work is ongoing, nothing is closed. "On Making Stuff" ends every
line on a full stop — these are claims made to new students. Same author, same
year, opposite mark, deliberate.

## Presentations: one axis of visual coherence, not two

**Start by looking for a metaphor that can carry the whole arc.** That is the
preferred shape, not one option among several: a single figure, declared up
front, running from the title through every slide to the landing. "On Mending"
and "Loose Threads" both work this way and both are stronger for it. Reach for
the per-slide mode below only when no such figure presents itself — it is the
fallback, not the alternative.

A deck needs its images to read as a family. There are three ways to get one,
and you pick **one**:

- **Subject.** "On Mending" is seven paintings of people mending nets, spanning
  Avercamp (1634), Homer (1882), Mønsted (1891), Sorolla (1902), Myrer (1954)
  and Collins. Wildly different centuries, palettes and styles; one object.
  `chair-ness` is the same move at archive scale — all chairs, any era, any
  photographic style.
  "Loose Threads" is the same move on a different object: five paintings of
  harvest and haymaking — Stubbs (1785), Homer (1865), Ancher (1905), Hodler
  (1910), Munch (1917) — and the slide text takes its vocabulary straight from
  them: *soil, field, tending, cultivating*. As in "Mending," the pictures
  supply the words.
- **Period.** Everything inside one era. Note that this axis has not actually
  been used deliberately yet — see the "or don't declare one" note below.
- **Kind.** All paintings, all prints, all etchings. Coarser, and it does
  double duty: it is also a noise filter, because keyword searches otherwise
  return vessels, daggers and reliquaries whose catalog text merely mentions
  the word.

**The fallback: declare no axis at all.** "On Making Stuff" was built with one
rule —
everything public domain — and then image chosen per slide for what looked
right against that slide's aphorism. Its images do land inside a roughly
1864–1915 band (the Louvre copyists, a raft, a tiger engraving, a blackboard, a
Munch), but that band was **emergent, not chosen**: the product of taste
converging, not a constraint applied. Worth knowing so the coherence is not
mistaken for a rule that was followed.

This is a legitimate mode when no arc-spanning metaphor is available. Declaring
an axis buys guaranteed coherence and costs you the best per-slide match;
choosing per slide buys the match and leaves coherence to your eye. Prefer the
declared axis. What is *not* available either way is declaring two axes — that
returns nothing (below).

**When the prose braids two metaphors, the deck commits the images to one.**
The Spring 2026 remarks run threads and agriculture together — threads staged
as a failure in the opening, agriculture saturating everything after. The deck
keeps both in its title (*Loose Threads (or, Make Hay While Society Crumbles
Around Us)*) and gives every one of its five images to harvest alone. The title
can hold the ambiguity; the pictures cannot, because a set of images is read
all at once and two figures in it reads as indecision.

**Combining axes over-constrains to nothing.** Measured: "chair" filtered to
Victorian etchings returns zero usable results, where either constraint alone
returns plenty. Pick the axis, then let everything else vary.

## Presentations: a closed set of layouts

One deck should not read as five decks interleaved. That deck runs five
unrelated layout modes with no stated rule for which a given slide takes:
`.rows` (year/description table, 11 uses), `.cols`/`.col.ruled` (6),
`ul`/`ul.tight` (16), `.lead` statement slides (16), and
`blockquote.big`.

The rule is a small closed set of named archetypes, each with a stated
trigger — this kind of content takes this layout. **Which archetypes
belong in the set is not decided yet**; it needs a wider sample than one
deck. See NOTES.md.

## Presentations: imagery

Public-domain painting and artwork as full-bleed slide backgrounds,
chosen for a metaphorical relationship to the content, is a deliberate
personal move — treat it as the default ambition for opener/beat slides,
not a decoration to add if there is time. Extends the Images section
above; the sourcing, treatment, and sizing rules there all apply.

**Find the imagery while drafting, not after.** The metaphor runs both ways —
a found image feeds the writing as often as the writing selects the image. The
2026 FEC fall kickoff remarks ("Mending") were illustrated with paintings of
fishermen and women mending nets, and the nets then supplied the prose its
vocabulary: repair, collective, patient, something torn that people take back
out tomorrow. Treated as a final illustration pass, that exchange cannot
happen.

The exchange is not one-directional, and not one-pass. In that piece the
figure is *named* ten paragraphs in but *seeded* six paragraphs before that
("An empty room mends nothing") — a phrase planted on a later revision, working
backwards, so the image would read as recognition rather than introduction.
Choosing artwork early is what makes that third pass possible. The prose-side
rules for carrying a metaphor live in the `bjorn-voice` skill, "Sustaining a
metaphor across a whole piece."

**The brief is yours; the search terms are not.** A slot carries the metaphor
in the writer's own words. Translating it into the concrete nouns a keyword
API can match is the machine's job — a metaphorical brief searched verbatim
returns nothing useful ("ordinary labor in a working interior" returns *The
Death of Socrates*). Keep the two in separate fields so the original is never
flattened into keywords.

**Slots carry intent, not filenames.** A hardcoded
`style="--img:url('images/beat-history.jpg')"` cannot say what the image
is *for*, so it can neither be searched against nor prompt you. Slides
declare a slot and a brief instead:

```html
data-img="beat-history"
data-img-brief="an older lineage — surveying, notebooks, workshop labor"
```

**The working build is loud; the presentation build is silent.** An
unfilled slot must be conspicuous on the desk — slot name and brief,
rendered in accent — and must fall back silently to the flat ground when
projected. Never show a TODO to a room. That deck's `images/README.md`
gets the second half right and the first half backwards: missing files
fall back quietly and the credit line sits commented out, so the system
is silent about its own gaps. All five of its beat images are still
missing, which is what that silence buys.

**Every background image carries a credit line** — source, collection,
year, license — written at pick time, not deferred.

**Scrim and verify against the worst case.** Contrast over an image
cannot be eyeballed, because the image is not knowable in advance.
`di200-wk1`'s beat slides are the model: a `brown-8` scrim at
`--scrim: 0.80`, computed against a hypothetical pure-white photograph —
`gray-0` text at 9.03:1, `gray-1` at 7.98:1, `pink-2` at 5.20:1. Real
photographs run darker, so actual contrast only improves. Dial the scrim
per-slide for an already-dark image, and recompute: 0.70 drops to
6.29/3.62, AA but not AAA.

## Presentations: featuring images in HTML decks

Worked out on `lectureScripts/lecture-chair-ness/chairness-deck.html`
(2026-11-17), the first HTML talk deck built around pictures instead of text.
The di200 decks put every image under a 0.80 brown scrim. That keeps the type
legible, but the photo is mostly gone, so the image is decoration, not content.
When the pictures are the argument (a talk about chairs is pictures of chairs),
use these instead:

- **Never dim the image.** Text does not sit on a photo. It sits on an opaque
  paper card with an ink border (tilted a couple of degrees for a beat slide), or
  beside the photo in a split. Contrast is then just ink on paper, 13.73:1, and
  no worst-case scrim math is needed.
- **The exception: a painting as a section's ground.** When the picture is
  the mood of a section rather than its evidence, it can hold the whole
  slide, under a veil of the slide's own ground color, with type set
  straight on top. This is the move the Figma lecture decks make most
  (AY26–AY27): one public-domain painting per section, changing when the
  section does, and the credit always top right. Do the worst-case math
  instead of eyeballing the veil. Pick the lowest opacity at which the
  ground's ink still clears 4.5:1 over a pure-black pixel (dark ink) or a
  pure-white one (light ink), then add a couple of points. In
  `talk-deck/` that is `--veil` on each ground: paper 52%, mint 58%, sage
  65%, mauve 66%, clay and ink 68%, olive and wine 80%, plum 84%, slate and
  forest 90%. Light grounds let the painting show at about half strength;
  dark ones bury it, so a painted section takes a light ground.
  `.painted` reads `--img`, the slot `tools/commons` writes, so the credit
  comes from the source.
- **Multiply object photos into the ground.** A museum or product shot on white
  gets `mix-blend-mode: multiply` on the paper ground. The studio white turns
  into paper and the object stands on the page, not in a white box. Level the
  photo first so its background is true white (`magick in.jpg -level 0,90%`). A
  light-gray background leaves a visible box. A **white object** on white
  disappears entirely, so use a darker finish of the same object.
- **Objects share a floor.** Chairs (or any standing object) in a row sit on one
  ink rule, aligned bottom (`object-position: bottom`). Repetition gets one floor
  per row. The rule is the brown line work doing structural work.
- **Every image gets a museum label, in one format.** Three lines: the object's
  name in bold; maker, year; then the photo credit in gray-6 ("Photo:
  Daderot, CC0"). No description or argument in the label; that is spoken.
  Leave a credit line out rather than guess it, and list the unknowns.
  When every image on a slide shares one source, credit it once for the
  slide ("Photos: Vitra Design Museum") instead of under each object. On a full-bleed photo it sits in an opaque paper box in the bottom-left
  corner. In a lineup it sits under the floor.
- **Repetition is a layout.** The same image tiled (12 identical Chaise A chairs
  under a search box reading "restaurant chair") says "everywhere, the same"
  faster than a sentence can.
- **Page screenshots are not images.** are.na Link-block previews are often a
  screenshot of the page or a bot check. Crop the object out or skip it. Look at
  a contact sheet before any image reaches a slide.
- **Your own screenshots aren't either.** A slide showing Acrobat or Chrome
  with the menu bar, toolbar and window frame still on is laziness, not
  documentation. The 2021 sustainable graphic design deck has about 15 of
  them, and they're its weakest slides. Show the thing itself. For a book,
  export the spread from the PDF or photograph the printed copy. For a
  website, capture the viewport only, with no browser frame, or show a
  detail. If the slide's point is the URL, set the URL as type.

- **The slide fills the window. No letterboxing.** A fixed 16:9 stage leaves
  bars on any other screen shape. The stage is `100vw × 100vh`, and type is
  sized in `--u: min(1cqw, 1.7778cqh)`, so on a wide or tall window it scales
  to whichever side runs out first. Photos keep `object-fit: cover`, so they
  bleed to the window edge on any screen.

- **Hang the opening quotation mark.** `hanging-punctuation` only works in
  Safari, so wrap the opening “ in a span with `margin-left: -0.42em` (Work
  Sans; measure again for another face). The first letter lines up with the
  lines and the citation below it.

- **Knockout type is allowed when the photo has room for it, and you measure.**
  Big, bold, paper-colored type set straight on the photo, with no card and no
  scrim, works when the text can sit on a dark, even part of the picture. On
  the Chair-ness Ono slide the quote splits into two columns either side of
  the fire. The test is the brightest 2% of pixels under the text, not the
  average: there it was 3.16:1, which passes AA for large bold text (3:1).
  Bright areas (the flames) fail. When the type has to cross them, give it an
  ink outline (`-webkit-text-stroke: 0.14em` with `paint-order: stroke fill`,
  so the outline sits under the letters). Paper on ink is 13.73:1 whatever
  the photo does, and an offset outline comes before a shadow in the kit.

- **One giant word breaks the canvas edges.** A single word set bigger than
  the slide, so its letters run off the edges, reads as a full stop in the
  talk. From the systems-thinking deck: BREAK and LUNCH (slides 49 and 71) in
  Syne 800 at `font-size: 20cqw`, centered on brown-8. Size it in `cqw` so the
  crop is the same on any screen, and check that the word still reads with
  its first and last letters cut. Use it for one word that marks a change of
  pace (a break, a section, a turn in the argument), not for a sentence.
  Kristian picked these two slides out (2026-12-01) as the systems deck at
  its best.
- **A word cloud rotates faces, not colors.** On the Chair-ness deck, twelve
  words set in one face read as a sentence, and alternating bold or pink
  wasn't enough. Four libre faces in rotation (Basteleur Moonlight, Work Sans
  800, Le Murmure, Sligoil Micro Bold) make it read as a cloud. Size each face
  to a similar visual weight (Le Murmure about 1.15em, Sligoil about 0.8em),
  keep everything in ink, and self-host the fonts beside the deck.

Layout set for an image-led deck: `.title`, `.bleed`, `.split`, `.lineup`,
`.repeat`, `.say`, `.list`, `.numbers`. The deck also keeps the di200 slot
convention (missing images silent, D shows the slot and its brief) and adds A
for a 25-second auto-advance with a pink progress bar.

## Presentations: reuse before making

Reduce, reuse, recycle, applied to the deck itself. Before making a slide
or fetching an image, check what already exists: the slide library (the
HELLO opener with its live CO₂ reading, the "Who are you & why are you
here?" collage, People Processing Plastic, BauErden, the contact card,
"The End!?"), the bitmap engravings already turned into masks
(`scripts/bitmap.sh`), the Dropbox `visual-library`, the deck's are.na
channel. A slide that has worked in one talk is a module for the next,
and the personal talks are mostly built from them. New work goes into
what's missing. For HTML decks this means shared slides and shared image
caches, not copies (see NOTES.md, "slide sharing between decks").

## Presentations: sourcing, in this order

Machine narrows, you choose, machine writes the credit line. The metaphorical
judgement is the part that does not automate; reducing four million
public-domain objects to forty worth flipping through is the part that does.

**One are.na channel per deck.** The established practice, and it is the image
family made concrete: `are.na/kristian-bjornard/lecture-mending-nets` holds the
21 blocks behind "On Mending" — four Homers, Sorolla, Israëls, Avercamp,
Mønsted, Kuniyoshi, Utamaro, Myrer, Collins. Collect into the channel while
drafting; the deck names it and everything in it is a candidate. The cascade
below only tops that up.

1. **The deck's own channel**, if it has one. Everything in it, no filtering —
   channel membership *is* the curation.
2. **The rest of your are.na** — `GET /v3/search` with `user_id` searches
   everything you have ever saved in one request.
3. **Wikimedia Commons** — for a named artist or artwork, this is the one that
   works. See the routing rule below.
4. **Museum open-access APIs** — the Met (`collectionapi.metmuseum.org`), the
   Art Institute of Chicago (`api.artic.edu`), Cleveland
   (`openaccess-api.clevelandart.org`). No key needed. Best metadata, reliable
   high resolution, real subject indexing.

**Route by what you are searching for, not by source quality.** This is the
correction that matters, and it was measured:

- **A concept** ("ordinary labor in a working interior") goes to the museum
  APIs. They have curated subject metadata. Commons matches raw catalog
  keywords and returns a recording studio for *Aeron*.
- **A named artist or artwork** ("Sorolla mending nets") goes to Commons. The
  museum APIs can only return what they own, which is a severe bias:
  searching AIC for Sorolla, Mønsted, Israëls, Avercamp or Kuniyoshi returns
  its own Winslow Homers every single time. Commons aggregates across
  collections and holds all of them.

The practical consequence is that the American museum APIs are close to
useless for the European and Japanese painting this work actually reaches for.
They are a depth source, not a breadth source.

**An are.na hit that is too small to project is still the best row on the
sheet.** are.na saves whatever the source page served, so a 150px Flickr
thumbnail is common — searching "mending" returns Sorolla's *Mending the Nets*
at 150×150. Do not discard it. It names an artwork already chosen; the other
sources then find a printable copy. Keep it visible and mark it as a lead.

Filter candidates to public domain and ≥2000px before they reach your eye:
RULES.md caps upscale at 2.5x, and a projector eats resolution.

## Presentations: local files, never hotlinks

A projected deck references local image files. Network is not a runtime
dependency in a room you do not control. `chair-ness` already models the
split — one manifest, two builds: `slideshow.html` resolves 247 local
`images/` paths, `slideshow-web.html` hotlinks are.na's CDN and ships no
local files.

Image caches stay out of git. `chair-ness` gitignores `images/`,
`links/`, and `vitra/`, holding 423 images and 348MB on disk against a
5.5MB `.git`. The canonical record is the are.na channel plus a
`manifest.csv` — id, title, source URL, license, `image_url_large`,
`local_path`.

The cache is shared across projects and lives in Dropbox, so it syncs to
both computers and stays out of every repo:

- **One deck's images**: `~/Library/CloudStorage/Dropbox/2 Teaching/
  lectureScripts-files/<lecture-folder>/`. The folder name matches the deck's
  folder in `lectureScripts` (`lecture-systems-thinking/images/` and so
  on).
- **What gets reused across decks**: `~/Library/CloudStorage/Dropbox/
  visual-library/`. Most of all `etc.usf.edu/` (about 420 engravings from
  ClipArt ETC, as TIFFs): line-art books, plants, tools and figures, the
  white-ground spot illustrations in the 2021 sustainable graphic design deck.
  Most are 1-bit bitmaps (342 of them; 39 are 8-bit grayscale). In InDesign a
  bitmap's white drops out and its black takes any swatch, so one engraving
  serves any ground. The web equivalent is a **mask, not an image**:
  `scripts/bitmap.sh` writes a 2000px-tall PNG with the engraving in the
  alpha channel, and CSS supplies the ink:
  `background-color: var(--yellow-3); mask: var(--mask-oak) center /
  contain no-repeat`. Never a JPG (the white would come along), never the
  TIFF. **Never `mask: url(oak.png)` either.** Browsers fetch mask images
  under CORS, so a deck opened from disk shows nothing where the engraving
  should be. That's how a projected deck gets opened, so it fails in the
  room. `bitmap.sh` also writes `masks.css` with each PNG inlined as a data
  URL in a `--mask-<name>` property. Link that file and it works
  double-clicked. Found 2026-12-01: the prototype only rendered in a test
  browser with file access turned on.
  Grayscale sources mask the same way, with their mid-tones as partial
  transparency. Tested 2026-12-01 in brown-9 on white-1, yellow-3 on
  green-6, pink-3 on brown-9, and white-1 on gray-6.
  **`visual-library/BM patterns/`** holds the 1-bit grounds that get reused:
  `everything-is-connected.tif` (the warped triangle mesh behind the 2021
  deck's section breaks, 25000 × 37167; crop the full width from the top to
  16:9). The mesh is Kristian's own ink drawing, made for "Everything Is
  Connected" in his 2009 MFA thesis. The master files are in `Dropbox/2
  Teaching/z Misc/5 Spring 2009/1 GDMFA/1 Thesis Melange/10 Everything is
  connected/Triangles/`: the scan (`triangles_big_orig.tif`), the 1-bit
  crop (`triangles_big_crop_BM.tif`, 16063 × 23875) and the InDesign file.
  It's his, so no license limits and no credit line. Also in the folder: `woodgrain-drawn.tif`, `VoronoiGrid.tif` (too detailed at full
  size; a center crop at 50% reads), chickenwire, stripes and halftone
  vignettes. Same treatment as the engravings, with `mask-size: cover` so a
  pattern fills its frame instead of fitting inside it.
  **`visual-library/PPSigns-and-Symbols/`** holds 962 1-bit TIFFs, named by
  book page and quadrant (`SS014TL` = page 14, top left), almost certainly
  from The Pepin Press *Signs & Symbols* CD. It covers alchemical and
  planetary glyphs, runes, crosses, stars, arrows, technical symbols, Japanese
  *mon*, tomoe, zodiac engravings, month banners, trade emblems, heraldry,
  sports pictograms, road and hazard signs, and pointing hands. Masks like
  the rest. Confirm Pepin's terms before any commercial use. The frets and
  crests include hooked-cross forms, and the heraldry includes imperial
  eagles: choose those deliberately.
  ClipArt ETC's terms are not public domain: free for non-commercial
  educational use, up to 50 items per project, with credit. Teaching decks
  qualify. Anything sold or published commercially needs a different source.

## Slideshows / unattended players

Auto-advancing decks meant to run unattended for hours (a gallery
projection, an ambient background piece) carry obligations beyond a
normal web page, on top of the reduced-motion and dwell-time rules
already under "Motion" above. First built for `chair-ness`, the player
now lives in this repo at **`tools/slideshow/`** and is shared across
archives (see its README to run it); the
**ambient two-layer pattern is the default to reach for** — images hard-
cut on one layer, text surfaces over them on opaque, rotated panels — not
just one option among several. `slideshow-template.html` in this repo is
the generalized, drop-in version: no build step, edit the `CONFIG`,
`IMAGES`, and `TEXTS` values at the top of its `<script>` directly.

- **One generator, several outputs via composable flags**, not several
  near-duplicate scripts, if a project needs more than one build of the
  same deck (e.g. a local-asset build and a hotlinked/publishable one).
  `tools/slideshow/build_slideshow.py` produces four builds
  (local-image / hotlinked-image × single-slide / two-layer-ambient) from
  two independent flags (`--hotlink`, `--ambient`) that compose, so a
  content change (editing `quotes.txt`) has exactly one script to re-run
  correctly, not four. `slideshow-template.html` doesn't need this — it
  has no build step, so there's nothing to keep in sync across builds in
  the first place.
- **Sizing**: pin the box (`width/height: 100%`) and let `object-fit:
  contain` scale into it — see "Images: Sizing" above. Cap upscale of
  small source images (chair-ness caps at 2.5x) rather than blowing a
  150px thumbnail up to fill a projector.
- **Fonts stay linked (self-hosted `@font-face`, normal file on disk) by
  default** — same as everywhere else in the kit. Embedding a font as
  base64 is a narrow fix for a specific problem, not a slideshow default:
  reach for it only when the build must be one self-contained file with no
  guaranteed network (a projector with no venue wifi) or must travel as a
  single copy to somewhere that can't also hold a `fonts/` folder (chair-
  ness's build gets copied into `a.wjerk.shop` as one file). If neither
  applies, link the font file normally. When it does apply, budget the
  embed against total asset weight rather than treating it as free —
  chair-ness's 33 embedded OFL families cost ~1.6 MB against ~33 MB of
  images, under 5% — and ship a flag to fall back to the system font stack
  when it isn't worth it. Convert to woff2 without subsetting: under the
  OFL a subset is a modified font, which trips the Reserved Font Name
  clause most Velvetyne faces carry.
- **Loud faces take short quotes only.** When the type rotates quote to
  quote, mark each face text or display. Display faces (blackletter,
  script, hairline, very wide) only take quotes under a length threshold
  (80 characters in the shared player); a long quote passes over them to
  the next text face. Rotation still never repeats a face back to back.
  Without this, a display face eventually lands on the longest paragraph
  in the file and it becomes unreadable on the wall.
- **Credit the type, and point at where to get it.** Every quote carries a
  small "Type: Spectral 500, Production Type (SIL OFL)" line: face and the
  weight or axis value actually shown, designer or foundry, license. On the
  deck it takes the image caption's bottom-left corner and the name links to
  the download page; on the ambient card it's plain text at the foot of the
  panel (the card takes no clicks). Set in the base stack and the caption
  credit's dim brown-4 (7.06:1, AAA). It's the "TYPE:" credit convention
  from the decks, applied per slide, and it treats the rotation as a
  showcase of the libre commons: anyone who likes a face can go and get it.
  Designers come from each font's name table or google/fonts METADATA.pb.
- **One slot per family; the family steps through its weights.** A family
  with many weights gets one place in the rotation, and each time that
  slot comes round it takes the next weight (or width, or axis value).
  Nine Overpass weights as nine slots would make the deck read as
  Overpass. Prefer the **variable** file when a family has one: a single
  woff2 carries the whole axis, where statics cost one file per weight.
  Take Google's Latin subsets only for families without a Reserved Font
  Name; for an RFN family (Astloch) convert the full upstream file.
- **Bound memory for a long-running DOM.** Don't leave every slide ever
  shown sitting in the DOM — decoded bitmaps accumulate for as long as the
  tab stays open (chair-ness measured ~2.6 GB uncapped for its image set).
  Keep only slides within a small radius of the current one; tear the rest
  down and let their images release. Preload the next few images off-DOM
  (`new Image()`, cache-only) so a slide is decoded before it's shown, not
  while it's shown.
- **Degrade instead of stalling.** An image that fails to load gets marked
  broken and skipped, not left holding the slide for its full dwell time.
  A backgrounded tab pauses (`visibilitychange`) instead of racing ahead
  while nobody's watching, so it doesn't come back out of sync with the
  room.
- **Caption/metadata provenance**: derive captions from fields on the
  source item itself, in a fixed precedence order (chair-ness: an
  authoritative external source first, then the item's own title, then
  its description), never by pairing an item with whatever happens to sit
  next to it. Suppress machine-generated junk (filenames, CDN query
  strings, bare UUIDs, scraped page titles like "403 Forbidden") — no
  caption beats a wrong one.
- **Hotlinking third-party images carries real risk**: a source may 403
  any foreign `Referer` (chair-ness measured this against
  `collection.design-museum.de`, 6/6), so a "distributable, no local
  copies" build can silently lose exactly the images that matter most.
  Confirm cross-origin hotlinking actually works on that host before
  designing a build around it, and prefer sources whose own CDN is meant
  to be hotlinked (an image upload) over a link/screenshot capture of
  someone else's page.
- **A live are.na channel can be the deck.** The are.na v3 API answers
  browsers directly (`Access-Control-Allow-Origin: *`, guest limit 30
  requests a minute, 100 blocks a page), so a player can read a channel
  each time it opens instead of baking a snapshot: reorder blocks on are.na
  and the show reorders. `sort=position_desc` is the order the channel
  shows on are.na, top-left first. First built as `wjall`
  (2026-11-05). Its authoring rule: a text block sits over the image right
  after it, on an opaque tilted card; text followed by text plays as a full
  text slide; an image with no text before it plays alone. This is authored
  adjacency, chosen by whoever arranges the channel, so it doesn't conflict
  with the caption rule above: captions still come only from the block's
  own fields.
- **Space means different things by pacing, on purpose.** In a show you
  advance yourself, space moves forward (like the DI200 decks and every
  presentation app). On a timer, space pauses, so a press never pushes a
  wall piece forward. Arrows step in both, and pause the timer when they do.
  Page Up/Down step too, because that's what most clickers send.
- **A fetched archive is a cache, not a deliverable — ignore it before the
  first commit, not after.** These players are usually fed by a script that
  pulls someone else's channel down to disk (`chair-ness/scripts/
  fetch_arena.py`, re-runnable, skips what it already has). That image
  folder can be rebuilt from one command, so it never belongs in git.
  chair-ness ignores `images/`, `links/` and `vitra/` from the start. The
  second project built this way, `WritingPlanning/gd420/exhibiting-ness`,
  didn't — 638 images, 268 MB, committed and pushed before anyone noticed,
  taking `.git` from 4.8 MB to 263 MB. A `.gitignore` alone can't fix that
  after the fact: the blobs are already in history, and getting them out
  meant a reset, a re-commit and a force-push over a published branch.
  Write the ignore rule when the directory is created.
- **What does belong in git**: the fetch and merge scripts, the manifest
  CSVs (small, and they're the provenance record — block id, title,
  description, source URL, local path), the text file the panels are
  written in, the README, and the built self-contained HTML. For
  exhibiting-ness that's 22 files against 654, and the four built decks are
  1.6 MB of it — worth keeping precisely because they're self-contained and
  are what actually gets projected.
- **A second project reuses the generator; it doesn't fork it.** When
  exhibiting-ness needed the same four builds from a different archive, the
  fix was three backwards-compatible flags on chair-ness's existing script
  (`--root` for the archive directory, `--title`, `--channel-label`) plus
  making its project-specific metadata file optional — not a copy of 46 KB
  of player code to maintain in two places. Fonts keep resolving from the
  script's own repo while content comes from `--root`, so the tool travels
  and the data stays put. Rebuild the original and diff it after any such
  change: chair-ness's two builds came out byte-identical, which is what
  made the edit safe to keep.

## Slide decks: talks vs. teaching support

Two different genres of slide deck show up across `reference/` (25
lecture PDFs, 2010–2026), and treating them the same is a mistake — a
talk deck earns the whole "full-bleed everything" treatment below, but a
teaching-support deck (screenshots, side-by-side comparisons, reference
material meant to sit in front of students) stays plain and functional on
purpose. The split is by genre, not by date: `WorkingTeachingLecture`
(2023) is as plain/white/bordered as `Entropy` (2010, no images at all),
while `FreeOpenCulture` (2021) already has the full expressive talk-deck
look that `Copyright` / `NewDesignCommons` / `Semiotics` / `FutureCone`
(2026) intensify rather than invent. Check which genre a deck is before
reaching for the rules below.

**Canvas: 16:9 or 16:10, always** — maximizes full-screen view on
whatever the room's projector or a laptop lid actually is.

**Full-bleed is a hard rule for talk decks**: images bleed to all four
edges, tilted/cropped compositions rather than centered or letterboxed —
a deliberate departure from "pin the box, `object-fit: contain` scales
into it" elsewhere in this doc, which is for an image inside a page
layout, not a full-canvas slide. Title/section-break slides get the
busiest version: a full-bleed collage (photo, engraving, or shape
confetti) under a large headline, often tilted to follow the image's own
diagonal.

**Text: short and aphoristic, never a restated sentence.** Slide text
should not repeat what's being said out loud — it either cues the speaker
on where the talk goes next, or illustrates/metaphorizes the point being
made. A quote/aphorism slide pairs a full-bleed photo with an opaque card
(tilted a few degrees, per "Typography: rotation as an accent" above)
holding one or two short lines plus attribution — never a paragraph.

**Illustration over exposition — the working techniques, not just the
principle:**
- Literalize a pun or term visually, sometimes twice in a row for the
  joke to land ("cat burglar" over a cat silhouette, then over an actual
  roof-burglar photo).
- Diagram a concept as a photo-to-photo bridge rather than a caption (a
  1999 headshot → a widening cone → a product photo, one arrow, no
  exposition text — the "futures cone" idea, unstated).
- A mascot delivers a wayfinding instruction instead of plain UI text (a
  cartoon character "speaking" a QR code).
- A closing slide can be pure image, no text at all, when the visual
  carries the whole gesture (a line-art Earth on black, nothing else).

**Typography and color, in practice:**
- Typeface varies slide to slide, matched to the image's mood — the same
  "vary project to project, license is the constant" ethos as the kit's
  typography rules, applied within a single deck instead of across
  projects.
- **Not Belgika** (OSP, OFL). Kristian doesn't like it and sees no reason to
  use it in his decks (2026-12-01). It stays in the library in case a project
  has a conceptual reason for it someday.
- All-caps for short punchy labels; word-level color-highlighting for key
  terms within a longer line.
- Two color modes recur, not blended on one slide: full-color photo
  background with text set directly on top (no gradient scrim — legibility
  comes from an opaque card or tonal matching, same as "Type over images"
  above), or a black background with one or two saturated accent colors
  for data/closing slides. A cream/off-white "paper" ground is the
  recurring choice for text-forward slides, in both the oldest and newest
  decks sampled.
- A tiny credit line in a bottom corner of every image slide — "TYPE:
  [fonts used]" / "IMAGE: [source, license]" — is a real, portable
  convention worth keeping, not a one-off.
- The vintage-engraving/mascot-collage device (a Victorian etching or a
  cartoon character composited onto a real photo or screenshot) recurs
  from 2021 through 2026 — this is the "Images: Style" Victorian-etchings
  note above showing up as an active compositing technique, not just a
  sourcing preference.

**Pacing**: a talk deck changes visual mode (image/quote → image/title →
clean diagram) roughly every 1–3 slides rather than settling into one
mode for a run — a plain white-background diagram slide reads as a
deliberate reset, not a lapse.

This is about designing the slide canvases themselves (Keynote, Figma,
whatever produces the deck) — it doesn't change
`slideshow-template.html`, which is a different genre again (unattended/
ambient, no speaker in the room) and is already canvas-agnostic: images
`object-fit: contain` into whatever viewport they're given.

## Presentations: how the Figma file is built

Everything above describes what a finished slide looks like. This is about the
file. Working conventions across all 19 pages of `AY26 Lectures and
Presentations` — roughly 2,100 frames, dumped 2026-09-02 with
`lectureScripts/scripts/figma-slides.py`, which pulls a page to markdown so the
deck can be grepped and diffed without opening Figma.

**One flat canvas, sections as rows.** Not a linear stack of slides. Sections
are horizontal bands at a fixed `y`; slides step left to right in `x`, about
2000px apart for a 1920px frame. A talk deck runs 13–17 rows for 90–120 frames
— six to eight slides per section. Zoomed out, the canvas *is* the outline.

**The frame name carries section and position.** Two schemes in use, doing the
same job:

- `<n> <Section Name> <nn>` — `2 Future Cone 09`, `4.1 Quick Examples 13`.
  Dominant in *Design For the Future Today* (71 of 91 frames), the earlier
  *Semiotics* (106 of 121), *Designing Preferable Futures* (80 of 103).
- A bare number whose leading digits are the section — `000`–`006`, then
  `100`–`105`, then `2000`–`2009`. Dominant in *Semiotics Fall* (109 of 113)
  and *DI: What is DI* (50 of 50).

Either way the trailing digits are build order. Frames still called `Frame 4`
or `Group 12` are unfinished, and they cluster — `Chair-ness` carries 26.

**Slides build by duplication.** A run is one idea, and each frame is the
previous frame plus one added element: `2 Future Cone 01`→`15` draws the axis,
then now, then the past, then the cone, then each band label, one per frame.
Animation by copying slides rather than by transitions — which is why it
survives export to PDF and why it works on someone else's projector.

Present in 15 of the 19 pages, and absent in exactly the four short
administrative ones. That is a third genre beyond the talk / teaching-support
split above: a faculty-meeting deck neither bleeds nor builds.

**Consequence worth knowing when writing.** Because sections are rows and runs
build, the deck is a readable outline of the argument before any script exists
— `lecture-some-semiotics/` had a finished 113-frame deck and an empty script
file, and the deck was the only record of the talk. It also means a run's *last*
frame is the finished slide; the earlier ones are the reveal, so read a run
bottom-up when you want to know what a section actually says.

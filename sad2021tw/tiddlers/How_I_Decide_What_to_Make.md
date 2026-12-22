Part of [Design Rules](#Design%20Rules). Color and type rules are on [Wjavelength](https://wjavelength.wjerk.shop/rules). The fonts are in [libreFontLibrary](https://github.com/bjornmeansbear/libreFontLibrary).

The method behind every project: the ethos, how a decision gets made, the tells to avoid, what makes a project mine, and the receipt.

Moved from `RULES.md` in Wjavelength (color-system-and-guidelines) on 2026-12-22. The text is unchanged. A section name in quotes points to a section in this folder, or, for color and type, to `RULES.md` in Wjavelength.

## Ethos: do more with less

The governing instinct behind every rule below: solid rules instead of
shadows, kit tokens instead of made-up colors, and color that grows with
the project. Start with one accent (the home pink, or navy) carrying links
and focus; as a project gets more complex, lean into the whole Wjerk palette
for objects, labels, stamps and data, since the family of colors seen again
and again is part of the identity (see "Signatures"). Restraint is the
style: in the number of moves, not in ambition.

Same instinct as the `bjorn-voice` skill's writing rules — compress,
don't shrink; cut color that does no conceptual work. One ethos, two
mediums.

**Reuse collected materials first.** If I'm making something and can reuse
what's already collected (the stack of one-sided paper in the office, the
offcuts, the old stock), that comes before anything new. It's a win and a
climate design goal. (2026-11-26)

**Why this system exists.** To build a design intelligence: as much of my
starting-place taste built into the tools as possible, so the first draft
already starts where I would. It's also the conceptual-art idea that the
rules for the system can be the work, not only the outputs. *A Library*'s
essay: "I wrote the rules, and the rules made the pages." (2026-11-26)

## Decisions: measured, ruled, or asked

Every design decision an agent makes in this system is one of three kinds,
and it says which. **Measured**: a number from a script, quoted (a contrast
ratio from `scripts/contrast.py`). **Ruled**: a section of this file
settles it, and the section is named. **Judgement**: nothing measures or
rules it. Aesthetic judgements are not the agent's to make. They're marked
ASK ME, with two or three options inside the system, and the answer is
written back here so it becomes a rule.

Why: taste that isn't written down gets replaced by the model's defaults,
quietly, one reasonable-looking choice at a time. And a claim that isn't
measured gets eyeballed. The "muted" token that shipped at 4.35:1 (see
"Contrast") looked fine. The rule makes the gaps visible: each ASK ME marks
a place where this file doesn't yet say what he'd do. Pattern borrowed from
the brand-identity skill ("every claim is either measured by a script or
labelled as judgement") and motion-graphics' brand-intake ("write ASK ME
rather than guessing"), 2026-11-24.

Don't ask what a rule already settles. Too many questions is its own
failure.

## Tells: defaults nobody asked for

The worry behind every tell: a design the average decided.

A tell is a look the brief never asked for: the model's habit showing
through. Each one is a **question to ask**, not a ban. These are
guidelines, not immutable rules, and a tell with a real reason behind it
isn't a tell. (Glass and blur were left off for that reason: sometimes a
blur is right for a highlight.) The section each one points to says what
to do instead. Reviewed line by line 2026-11-24.

**From his own projects**

- **A whole UI theme dropped in** (Skeleton, Bootstrap, any component
  library's skin). *Why:* the fastest way to look finished. Never, apart
  from Tailwind mapped to kit tokens ("Using the kit with Tailwind (v4)").
- **Emoji and stock icon sets.** *Why:* free, instant meaning, and they
  bring colors no token controls. An AI and younger-person giveaway.
  Custom icons designed for specific things are fine ("Icons"). An icon
  earns its place when it helps understanding or wayfinding, never as
  decoration on every heading.
- **Colors from somewhere else.** Stock HTML defaults are fine when
  there's no reason to differ, except where they fail accessibility (the
  browser's placeholder gray, 4.35:1). With a reason to differ, use a
  Wjerk color that passes. The tell is a third-party theme's leftover
  color (Bjornpaedia's ContrastLight green), not browser defaults.
- **The kit on autopilot.** Cream ground, double frame, everything at
  defaults: "too much cream" (toreallyappreciatedesignyou). *Why:* the
  model learns the system and applies it as one more template. *Ask:* what
  in this project's content should push the kit somewhere? Things should
  go together without bland uniformity.
- **A highlight with no reason.** Part of the content colored or filled
  to give the piece visual interest: *A Library*'s black spines for the
  books about the commons. *Why:* "I wanted visual interest, but it didn't
  really seem to make sense once we were working on it." It's hard to say
  exactly what was missing (a je ne sais quoi); his own wording is still to
  come. *Ask:* does it
  answer what the piece is about? If not, find the accent in better
  material: a better quote, better supporting images. *The reason that
  passed* (2026-11-27): the books the essay talks about, as green spines,
  so the text and the shelf point at each other. "That's a good reason to
  mark something."
- **British spelling by default.** "Catalogue," "colour," "centred" in
  copy, comments and docs. *Why:* he writes in US English; *A Library*
  and its site had drifted into British spelling, and he had the whole
  repo converted (2026-11-27). *Ask:* does this project have its own
  reason for another spelling (a UK client, a quoted source, a title)?
  That reason comes from the project, never from habit. Other people's
  text keeps its own spelling: book titles, catalog data, quotes.
- **The shrink tell.** Inline font-size overrides to fit more text on a
  slide. *Why:* the model fits the script onto the slide instead of
  cutting it. Slides carry one aphorism, a prompt for what he's saying,
  and lean on images and graphics that show it ("Presentations: density,
  and the shrink tell").

**Standard AI defaults**

- **Made-up stats and proof.** "10k+ users," "Trusted by," logo walls,
  stock testimonials. Never. A number appears only if it can be looked up
  and cited right now.
- **Badges that claim something untrue.** "New," "Beta," "Popular" pills
  added for liveliness. Only when it's actually true and necessary.
- **Hollow button copy.** "Get started," "Unlock," "Seamless,"
  "Supercharge." Write what the button actually does (the `bjorn-voice`
  tells, in interface form).
- **Hover lift, glow, scale.** Less hover, not more ("Structure: rules,
  not chrome").
- **Everything fades up on scroll.** No motion unless it conveys meaning
  ("Motion").
- **A gradient for mood.** Only when it carries data or meaning, and then
  it's the preferred choice ("Structure").
- **Rounded cards with soft shadows everywhere.** Cards themselves are
  fine when the content makes sense as cards, as in oblique and onething.
  Those are square-cornered, and that's the preference: square corners,
  as little design as possible, to avoid the other tropes ("Structure":
  radius only on floating content and pills, shadows last).
- **Default blue (or purple) as the accent** ("Color: pink is the home
  accent").
- **Mid-gray "muted" text.** If it doesn't meet AA, it's off limits
  ("Contrast").
- **Tailwind's own palette** (`slate-500`, `blue-600`). Use Wjerk colors
  ("Using the kit with Tailwind (v4)").
- **Stock or placeholder photography.** Avoid where possible ("Images").
- **A skinny centered column with empty sides** ("Layout: mobile-first,
  the browser's own flexibility").
- **The centered hero** (huge headline, subhead, two buttons, a blurred
  color blob), **three or four equal feature cards** (icon, title, two
  lines), and **a numbered label over every heading** ("01 — FEATURES").
  Avoid. They look like every webpage ever made: not interesting, not
  special, not particularly thoughtful. *Ask:* what does this project
  show first, and how many things does it really have to say?
  Equal columns of mostly plain text are fine: a heading, a short
  paragraph and a link, each under a rule, with no icon and no boxed
  card. The tell is the decorated card, not the column count.
  (Wjavelength's home page, ruled 2026-11-24.)

## Scope note: the ookb.co / wjerk.shop family

Projects sit under two domain families — `ookb.co` (+ subdomains like
`oblique.ookb.co`) and `wjerk.shop` (+ subdomains like `a.wjerk.shop`,
`bjornpaedia.wjerk.shop`, `stuff.wjerk.shop`). The intent is modular: shared tokens/rules here,
each project free to pick its own typeface and emphasis on top. The old
`ookb.co` repo should get pulled down and checked against this doc too.

## Signatures: what makes it a Wjerk project

The projects are one aesthetic universe that keeps evolving. It should be
obvious that something is a Wjerk project **without** relying on the palette:
dark ink on warm cream is the ground everything stands on, not the identity.
The identity is a set of recurring moves (signatures) that travel from
project to project, each changing a little as it goes.

**Match the depth to the time.** A quick page gets the *five-minute
version*: the house default rolled out the same way every time (kit.css,
system stack, cream and ink, ink-ruled controls, a compact header beside the
content, the footer order and Elsewhere list, one signature). A project that
gets hours gets the *deep version*: find the content's metaphor, compose the
whole screen, try many things. Either way it should look like family.

**Avant-garde, and still intuitive.** The aim is work that looks ahead of the
average web, not like it, while staying obvious to use. The bridge between
the two is a novel metaphor that people already understand physically, plus
the whole screen used as one composition. Prime example: *wjeather*, where
the screen *is* the forecast: time runs down the page, temperature across
it, the current temperature set large over the line, the sky's color the
time of day. No widgets, no cards of numbers, and nobody needs instructions.

Signatures come from **designing, not arranging**: the visual language is
derived from a metaphor in the project's own content (a library has shelves,
planks, spines and shelf labels; a vote has stamps), and space is a material
(what bleeds to the edge, what's inset, what overlaps, what tilts). "Do more
with less" means restraint in the number of moves, not settling for the
average layout. When a bold idea is too much, shrink it to a smaller form of
the same metaphor; don't fall back on the generic. Try many things: the wild
versions that don't ship are how the better ones turn up, so keep each
attempt cheap enough to make the next.

**Use the space to reach the content.** When a screen is wide, spend the
width: put the tools beside the title rather than under it, so the real
content starts high on the first screen. Compose the whole layout so it's
interesting and beautiful, not a functional, austere default stack of UI.
Before adding a line or a box, see if the information can live in text
that's already there (the library's blurb doubles as the live description
of the filter).

**Make it from what's true.** Habits from *A Library* that Kristian says
are how he designs generally (draft, 2026-11-26, his words to come):
- Plan the whole, not the piece: a spread, not a page; a site, not a screen.
- Draw things to scale, from the data.
- Let numbers come from the data, and check every claim against it.
- Size things by measuring, not by eye: the running line fills the shelf
  exactly because the type was measured.
- Show the whole once, then walk it: the cover holds every book, the
  pages go through them.
- Nothing is only padding: a page or a space that has to exist gets a job.

**The rule:**
1. Every project uses at least two existing signatures, adapted to it rather
   than pasted in.
2. Every project tries to contribute one new signature, or a new version of
   an old one, and records it here with its source.
3. Before inventing a control, check the list (and the projects behind it).
   Name the source when borrowing.

**The signatures so far** (source project first):

- **The stamp.** Basteleur, uppercase, tilted about -8deg, a solid fill and a
  2px rule; lands with a quick scale-down. For the one loud action. *wjavelength*
  (yes/no votes) → *library* ("Show all the books", cream on navy) →
  *wjall* (PLAY, after the setup sentence; before a channel is named it's a
  dashed outline of itself, waiting to be inked) → *libreFontLibrary*'s
  review screen (NO in cream on red-7, MAYBE in ink on goldenrod, YES in cream on navy, SOURCE in ink on cornflower-2, over a card on a
  goldenrod pile: would I use this typeface?).
- **The tilted card on its pile.** A card in its own color, rotated about
  -1deg, with a cream card offset behind it instead of a drop shadow.
  The oldest of the signatures: it began in the lecture decks (Figma,
  AY26–AY27, and the 2021 ghost build before them), where each click lays
  another tilted card on the pile and the ones underneath stay in view, so
  the pile is the argument so far. *decks* → *oblique* (tilt) → *onething*
  (pile) → *wjavelength* (the vote page's deck of sets) → *library* (book
  card).
- **Objects keep their own paper and ink.** Things that stand for physical
  objects (book covers, spines, cards, stamps) keep fixed colors in dark mode,
  like the object would. *bjook* → *library*.
- **Drawn to scale.** Represent real objects at their real proportions (book
  spines from measured heights and thicknesses). *library*.
- **The plank.** A structural rule that runs wall to wall under inset content:
  padding stops the content, a clip on the outer box stops the decoration.
  *bjornmeansbook* → *library* (boards).
- **The label on the structure.** A small paper card fixed to the structure,
  carrying the caption, the way a library labels a shelf. Real-world
  conventions before UI conventions. *library* (shelf label).
- **Ink-ruled controls.** Inputs and buttons get a 2px ink rule on the ground,
  no radius, and invert when pressed. Hover changes color by default;
  movement only when the project's metaphor calls for it (something you'd
  pick up or pull out), not as decoration. *onething* (`.btn`).
- **The face named in itself.** A colophon sets each typeface's name in that
  face. *library*; see "Typography: the roster".
- **The linked list of elsewhere.** Where-else links as plain text grouped by
  kind, no icons. *kristian.bjornard.com* → *library* footer.
- **The palette at full breadth.** The Wjerk originals and their ramps,
  seen over and over across projects, are part of the identity; cream and
  ink are only the ground. A project carries several of them, not one
  accent: the library's spines use 33 tints, its stamp is cream on navy.
  Pick pairings from a drawn, contrast-checked lineup, and lean on the
  wjavelength vote results for which ones he likes. *library*, *wjavelength*.
- **The footer order.** Who / how it's made (honestly: hosting, weight,
  source, licenses) / where else / credits. *a.wjerk.shop* → *library*.

When a signature changes in a new project, update its entry: the list
records how each one has evolved, not just where it started.

## Open by default: the design commons and the family web

Every project gives something back and points at the others.

**The design commons, where it's possible and intellectually safe:**
- Say how it's made: a short "how it works" in plain words, and a colophon
  (typefaces named in themselves, hosting, sources of data and images).
- Open licenses, stated in the footer and in the repo: text and design
  CC BY-SA 4.0; code Apache 2.0 or AGPL-3.0 (wjeather), or public domain
  (wjavelength).
  Public source where the repo can be public.
- Share the data when it's ours to share (the library's book list is
  already a plain JSON file in a public repo; say so).
- **One source, many outputs** (CAPE: create anywhere, publish
  everywhere). The library's Notion data becomes the website, the open
  `library.json`, the printed book, its riso masters and the book's web
  page, each built from the same source by a script, never retyped.
- Give away the files to make the thing: *A Library*'s riso masters are
  on its page, so anyone with a riso can print one.
- Safe means: credit every source; say plainly what belongs to others
  ("the books, their titles and details belong to their authors and
  publishers"); never publish private fields, people's details or
  anything that came in confidence.

**The family web: every project links in and is linked to.**
- Each project's footer carries the "Elsewhere" list: grouped links to the
  studio, the index of projects, kristian.bjornard.com, teaching, writing,
  the color system, the archives.
- Launching a project isn't done until the hubs point back to it:
  kristian.bjornard.com's list, a.wjerk.shop's footer and index, and, if
  it's a case study, `a.wjerk.shop/connections.json` (its per-page
  Elsewhere block). Older projects get a link to the new one when they're
  next touched.
- Link generously between related projects in the body too, not only in
  footers: the more paths in, the more likely someone finds it and gets
  excited.
- **When two projects hold the same things, link the things, both ways.**
  The library's books and bjornpaedia's book and author pages: each book
  card says "My notes on bjornpaedia", each wiki page has a "Library" row.
  Match once, in one script, and write both directions from it
  (`library-links.py`, like `case-study-links.py` and
  `connections.json`), never by hand. Link only to what's published
  (2026-11-27).

## Auditing: one card per finding

When auditing a project or a component against WCAG, follow Cook's
three steps. Pick the scope (one component, a group, a theme, or the
whole site). Capture every place it exists (Figma, code, live page),
because they drift apart. Then cross-reference them into an inventory.
Each finding is logged the same way, so findings can be compared and
fixed in order:

- **Component**: what and where (`oblique` nav link).
- **Criterion**: WCAG number, name and level (1.4.11 Non-text Contrast, AA).
- **Measured**: the number, from `scripts/contrast.py` or a tool, quoted.
- **Impact**: who it stops and how badly (Blocking, Serious, Minor).
- **Fix**: the change, and which repo it belongs in.

Contrast is the easiest to measure and the least of it. Also walk the
rest of Cook's list: copy and readability, headings and page titles,
link purpose, hover and focus states, forms, layout and reflow, media
(captions, alt text), tab order and skip links, timing, and type.
Automated checkers catch some of it; keyboard and screen reader passes
catch the rest. Full list: the
[WCAG quick reference](https://www.w3.org/WAI/WCAG22/quickref/).

**First pass: `scripts/lint.py`.** It loads each page at phone width,
desktop width and in dark mode, and reports every finding as the rule,
the element, the measured value and the fix. It tests what a script can:
contrast of every text pair against what is actually painted under it,
`lang`, alt (including photos set as CSS backgrounds), skip link,
`aria-current`, focus rings, 44px nav targets on a phone, no radius or
gradient on chrome, no `disabled`, zoom not locked. Pages with a picked
set on `<html>` also get the candidate Rooms and Dates checks, as
warnings. Text on a photo comes back as EYE: a person looks. Run it,
then do the keyboard and screen reader passes; it doesn't replace them.
Validated 2026-12-08 on Kinderplatz: it found every failure from the hand
review (six section colors, 1.76 to 4.44:1; no `lang`; six photos with no
alt; no skip link; no `aria-current`; three phone numbers not `tel:`).

## Transparency: the receipt

Show what a piece cost, what it's made of, who got paid and what it put
into the air. The working file is [The Receipt](#The%20Receipt) (ideas, sources, the
method, the first draft for *A Library*, the library's fields). The rules
so far:

- **Two receipts.** What I make gets a production receipt (materials,
  process, run, cost, who got paid, carbon). What I collect gets a
  provenance receipt (where it came from, how, what it cost, what the
  collection earns). bjornmeansbook.com and the case studies carry the
  first; library.wjerk.shop carries the second.
- **Every count is dated.** "571 books, 2026-11-30", never a bare 571.
  Catalogs move; a number without a date goes stale and lies.

- **A spec line on the object, not a page in a corner.** Same columns on
  every book, case study and product, in the order a printer would ask.
  Patagonia moved theirs onto every product page; that's where it gets
  read.
- **One method, published once, linked from every line.** It names its
  boundary, its emission factors and their sources, and what it leaves out.
- **Reused material counts as zero fiber.** Its making was charged to its
  first life. The method should reward printing on paper that's already
  waiting.
- **Ranges, not decimals.** And publish the bad numbers too.
- **The website is an object too.** Its page weight sits in the spec line
  (see "Images: Weight, shown").
- **Open about one thing doesn't excuse closed about another.** Carbon
  numbers next to a hidden balance sheet is a costume.

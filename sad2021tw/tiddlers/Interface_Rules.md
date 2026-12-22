Part of [Design Rules](#Design%20Rules). Color and type rules are on [Wjavelength](https://wjavelength.wjerk.shop/rules). The fonts are in [libreFontLibrary](https://github.com/bjornmeansbear/libreFontLibrary).

How pages and screens should work: structure, states, settings, images, motion, layout, navigation, data and icons.

Moved from `RULES.md` in Wjavelength (color-system-and-guidelines) on 2026-12-22. The text is unchanged. A section name in quotes points to a section in this folder, or, for color and type, to `RULES.md` in Wjavelength.

## Structure: rules, not chrome

No gradients and no border-radius on *structural chrome* — panels,
buttons, dividers, the elements that frame content. Structure comes from
solid 1–2px borders and whitespace.

**Shadows are a last resort, not banned.** When two things need to read as
separate, reach first for a border, a ground change (a card fill against a
different page ground), whitespace, or an offset outline. A drop shadow is
fine when those genuinely do the job worse — e.g. oblique's strategy card,
a physical object lifted off the page. It should never be the default way to
separate a panel from the page, and never stand in for missing contrast.

The rule is about chrome, not about scale. It read "no radius at panel scale"
until 2026-09-02, which was wrong: the talk decks have always used large
rounded cards for quote slides, and those are content floating on an image,
not chrome framing a layout. Radius is fine on a floating content block at any
size. Small pill/tag elements (`border-radius: 999px`, see oblique) are the
other standing case.

Same logic covers a soft shadow on a *content image* that is deliberately
set on top of another image, to read as a physical object lying on it. Standing
case: the tilted poster over the MICA admissions tile on a.wjerk.shop's
homepage — a faint `1px 1px 5px rgba(0,0,0,.3)`, scoped to that one image.
Don't generalize it to panels or tiles.

**Divider grids: draw the lines with `gap`, not per-cell borders.** Give the
container the line color as its background, the cells the page background,
and `gap: 1px`. The gaps are the dividers, and they stay right however the
cells wrap — no `:nth-child` border-borrowing that has to be re-derived at
every breakpoint. Use flex (not grid) so a short last row grows to fill
instead of leaving a line-colored hole. First used for a.wjerk.shop's
header nav (2026-09-27).

**The surface tokens start equal to the ground.** `--color-surface` and
`--color-surface-2` both default to `--color-bg`: the kit has no elevation
ladder. Don't build a card hierarchy that assumes they differ. A project that
needs cards to read as sheets sets them on purpose, a deeper paper under them
(see "A canvas is a deeper paper", in "Data on screen").

Buttons and interactive elements show state by inverting foreground/
background on press, not by adding elevation or a hover-glow.

Choice chips follow the same logic: a real radio input under a pill label
(the pill case above), and the checked chip is inverted — text-color ground,
bg-color text — like a button held down. No accent fill for "selected";
the accent stays for focus rings and the one primary action. The input sits
invisible over the label, not `display: none`, so it keeps keyboard focus
and the focus ring can draw on the pill. Size the pill to a 44px touch
target (`--leading-sm` plus 13px padding top and bottom). First built in
di200-fieldnotes (2026-09-11).

A chip group can carry a free-text escape hatch: di200-fieldnotes picks a
student from the names already in the database and keeps a text box under it
for one that isn't. The *group* is what's required, so neither control may
carry `required` — a picked chip leaves the box legitimately empty, and
native validation would block the submit event before any script could read
the group. Validate in script and say which. Whichever control you touch last
clears the other.

An action bar may stick to the bottom of the viewport (`position: sticky;
bottom: 0`) so a long form never hides its own submit button. It follows the
same rule as the rest: a solid 2px top border and the page background, never
a shadow to float it above the content. Scope it to the form rather than the
page, so it scrolls away with the thing it acts on. di200-fieldnotes
(2026-09-11).

Gradients follow the same chrome/content line. A gradient that *encodes
data* is content, not decoration — wjeather's sky bands (2026-09-10), one
tint per forecast hour. Allowed. A gradient laid on for mood or depth is
still not.

More than allowed: wherever a gradient, or any other visual choice, can
convey data or meaning, that is the preferred design choice (2026-11-24).

Those bands started out blending into each other, softening by cloud cover.
The blur came out on 2026-09-11: a fading edge reads as softness rather than
as data, and an hour is a hard fact. Hard stops at every boundary — which is
the "rules, not chrome" instinct arriving in a data layer.

## States and errors: never by color alone

Contrast is one guideline of many. A state or status (error, warning,
success, selected, required) is always carried by a word or a shape as
well as a color (WCAG 1.4.1). Measured reason, in this kit: in dark mode
`--color-danger` (`red-3`) against `--color-accent` (`pink-3`) is 1.13:1,
and in light mode (`red-6` against `pink-5`) it's 1.64:1. For anyone who
doesn't see the hue, a pink link and a red error are the same mark.

**Status icons say what they mean.** An icon that carries the status
gets a text alternative naming it (`aria-label="Error"`, or `alt="Error"`
on an image), not its shape ("red circle"). When a visible word next to it
already says it ("Error: city is required"), the icon is decoration:
`aria-hidden="true"`, so it isn't read twice. Prefer the visible word.

**Form errors come in two layers.** On a failed submit:

1. **A summary at the top of the form.** A short heading ("Fix 3 things
   before sending"), then a list, each item a link to its field. Move
   focus to the summary (`tabindex="-1"`) so screen readers read it and
   keyboard users start there. Drawn the system way: a solid
   `--color-danger` border, `--color-danger-bg` ground, no radius, no
   shadow.
2. **A message under each field.** Icon plus a sentence that says how to
   fix it ("Enter a city"), tied to the input with `aria-describedby`,
   and the input marked `aria-invalid="true"`. The field's border gets
   thicker as well as turning red, so the change shows without hue.

Validate on submit or on leaving a field, never on every keystroke.
Messages clear as each field is fixed. Pattern from Anna E. Cook,
"Auditing design systems for accessibility" (Config 2021).

**Don't disable; explain.** Buttons stay live. Pressing submit early
shows the error summary saying what's missing, instead of a greyed button
that gives no reason. WCAG exempts disabled controls from contrast, and
that exemption is how faint, unexplained buttons get shipped. Where a
control truly can't act (a sold-out size), it keeps full contrast (label
4.5:1, edge 3:1), shows it with a dashed border, says why in text, and
uses `aria-disabled="true"` rather than `disabled`, so it stays
focusable and its reason can be read. Kristian, 2026-12-02.

## Phone numbers: tap to call

A phone number written on a page is a `tel:` link, so a phone can dial it
with one tap. The visible text stays the way a person writes it; the
`href` is the full international number, digits only.

```html
<a href="tel:+16125551234">(612) 555-1234</a>
```

Found missing on Kinderplatz (three numbers, 2026-12-08). Decided
2026-12-08: it costs nothing and it's the shortest way to reach a person.
Check: `scripts/lint.py` fails any phone number in text that isn't inside a
`tel:` link (code samples excepted).

## Viewer settings: theirs to set, always honored

The style is the designer's call: colors, type, mood, and whether a page is
light or dark by default. A dark-by-design page is a legitimate choice. But
some settings a visitor makes are about being able to see, read or use the
page at all, and those win over the style, every time, in every project.
Decided 2026-11-09, while rebuilding toreallyappreciatedesignyou.

1. **Text size and zoom.** Every size is in rem and `kit.css` sets no root
   font-size (see "Typography: baseline grid"), so a larger browser text
   setting scales the whole system. Never `maximum-scale` or
   `user-scalable=no` in the viewport tag. Layouts reflow at 200% zoom
   without sideways scrolling.
2. **Reduced motion.** `prefers-reduced-motion: reduce` skips a flourish
   outright and slows an auto-advancing medium rather than removing it.
   Details in "Motion".
3. **Increased contrast.** `prefers-contrast: more` is asked for on purpose
   (macOS and iOS "Increase contrast", Windows contrast settings). `kit.css`
   answers it by making the muted and subtle text tiers the full text color.
   A project with softer tones of its own (captions at 70% ink, tinted
   wells, rules in a mid color) brings those to full ink too. A project
   that picks among color sets narrows the draw to sets that reach AAA.
4. **Forced colors.** Windows high-contrast themes replace every color
   with the visitor's own. Nothing survives that only as a color: the
   ending on toreallyappreciatedesignyou is pink *and* italic, a selected
   tab is inverted *and* bold, links are underlined. Borders and outlines
   carry structure, so they keep working (the browser recolors them).
   Shadows and background tints disappear, which is one more reason the kit
   builds structure from rules.
5. **Dark mode, one way.** `prefers-color-scheme: dark` is usually a
   deliberate choice (comfort, light sensitivity, or "Auto" switching at
   sunset), so never flash a bright page at it. `kit.css` flips its tokens.
   A page that changes its ground draws only from dark grounds, and "dark"
   is measured, not eyeballed: a mid-tone like `pink-5` carries light type
   but is not a dark ground. Light mode is the default most people never
   changed, so it isn't a request: a dark-by-design page stays dark for
   everyone. Respond to the setting changing while the page is open, too.

Contrast numbers are symmetric (`pink-2` on `cornflower-7` scores the same
as `cornflower-7` on `pink-2`), so any passing pair has a dark-mode twin
with its roles swapped. The eye isn't symmetric: light type on dark reads
heavier and can bloom, especially thin weights, so a dark twin may want a
slightly lighter weight or more letter-spacing. APCA, the proposed WCAG 3
method, scores the two directions differently for this reason.

Optional, not owed: following a light-mode setting on a dark-by-design
page, and a light/dark toggle (worth it on pages read at length; the recipe
is in "Dark mode").

## Images

**Winslow Homer recurs.** He appears in all three 2026 decks — *Mending the
Nets* (1882), *Art Students and Copyists in the Louvre Gallery* (1864),
*Blackboard* (1877), *The Veteran in a New Field* (1865). Working people,
plain light, no rhetoric. Worth checking him first when a brief involves labor,
attention, or instruction.

**Style**: Victorian etchings are a recurring source material — their
linework pairs naturally with the "dark brown line work on a warm ground"
color trope above, and they're public domain more often than not, which
also serves the sourcing preference below.

**Treatment**: bitmaps get tinted or color-overlaid into the page rather
than dropped in as an untouched rectangle — a.wjerk.shop uses
`mix-blend-mode: multiply` on every photo. Originally a file-size trick
(skip exporting separately tinted variants), it's kept because it also
visually unifies photos from different sources into one consistent page
instead of looking like stock art sitting on top of the design.

**Sourcing**: prefer free, public-domain, or Creative Commons / libre
imagery — flickr.com/commons, unsplash.com, and other sources TK. Also
check the relevant are.na channel(s) for already-collected material before
sourcing new images. *(Links pending — add here once supplied.)*

**Sizing**: `object-fit: contain` fills the box it is given and nothing
more. `max-width`/`max-height` let that box shrink to the image's natural
size, so a small image sits small in the middle of the frame. Pin the box —
`width: 100%; height: 100%` — and contain scales up into it.

Cap the upscale. Read each image's real pixel dimensions at build time and
cap around 2.5x; a 150px source blown up to fill a projector is mush. Set a
minimum source size and drop what falls under it.

**Type over images**: put it on an opaque block. Never straight on the
photo, never on a gradient scrim. You cannot know what is behind it — half
the chair-ness images are museum shots on white, where light type
disappears. An opaque block holds its ratio whatever the image does.

Anchor that block to a corner, a full edge, or dead center. A panel at an
arbitrary offset reads as a rendering tear rather than a layer.

**Weight, shown**: a site that states its page weight should also publish the
list behind it — every image file with its size, largest first, generated by
the build so it can't go stale (a.wjerk.shop `images.html`, 2026-10-07). Two
rules for that page. It is text only: links to the files, no `<img>`, and no
logo in the header, so the page that lists the images loads none of them.
And it flags files that ship but that no page uses, which is what makes it
a to-do list and not only a statement. Put a size label on a page itself
only where the visitor chooses to load something heavier; on every figure
it is noise.

**Favicons: one mark per surface, a letter in the family's frame.** A site's
tab icon is the project's own drawn mark, not a default or an emoji. When a
site has more than one surface (a reading side and a working side), give
each its own letter in the same frame, so the tab says which one you are on
and the two still read as one project (library, 2026-12-17: an "L" for the
public shelf, an "A+" for the add-a-book page, same stacked-pages frame, same
purple ground, ink #191513 on #A38DA1 at 5.94:1). Ship an SVG, a 32px PNG,
and a 180px PNG for iOS's home screen (which ignores SVG). Set a light
ground (brown-0, #FBF5F2) *inside* the icon and not a transparent one,
because the ink outlines vanish on a dark tab and iOS fills transparency
with black. Pick the icon in one place (the layout, by route) so a page never
carries two `rel="icon"` links. Draw it for 16 to 32px: the letter and the
frame survive, fine detail (the text lines) turns to a smudge, and that's
fine.

## Motion

Not part of the base kit — `kit.css` ships no animation utilities.
Animation is a per-project, special-idea flourish, not a system default.
a.wjerk.shop's homepage logo (grayscale→color, red→green over 30s) is that
kind of one-off, not a pattern to reuse elsewhere. This may change as more
projects need it, but the starting rule is: ignore motion unless a
specific idea calls for it.

Auto-advancing media is the exception — a slideshow left running is motion
as the medium, not as a flourish. It carries two obligations. Honor
`prefers-reduced-motion: reduce`, slowing the thing down rather than
stripping it out. And scale dwell time to content length: a 30-character
line and a 270-character passage do not need the same time on screen.

wjeather's wind drift (2026-09-11) is the one-idea flourish in practice:
when the app opens or refreshes, each hour's wind lines (long dashes, so
movement along them shows) drift the way that hour's wind blows for ~4 s,
then settle still. The motion carries meaning — it tells a north wind from a
south one — and it's brief on purpose: under WCAG 2.2.2's 5-second threshold,
so no pause control is needed, and near-zero battery cost. Unlike an
auto-advancing slideshow, it's a flourish rather than the medium, so under
`prefers-reduced-motion` it's skipped outright; the still lines keep their
angle and spacing.

onething's stamp (2026-10-07) is the second: the card just acted on stays on
top for about a second — a pink "✓ Done" sticker slams onto its right
corner, or a dark "Skipped" tab pops up on its left — then leaves toward the
side of the button that was pressed. The motion says which thing happened and
where the card went (gone, or to the back of the pile). The state has already
changed underneath, so nothing waits on the animation. Under
`prefers-reduced-motion` the stamp or tab still appears and the card is then
simply gone.

## Layout: mobile-first, the browser's own flexibility

Base styles are always the stacked/single-column mobile layout, and wider
treatments layer on top. Beyond that, use the natural flexibility of HTML,
CSS and the DOM as much as possible: grids and flex rows that wrap and
rearrange continuously as the space changes (`auto-fit`, `minmax()`,
`flex-wrap`, `clamp()`), rather than a skinny column with empty space on
both sides. Add as many breakpoints as the design needs to stay smart,
and no more. Decided 2026-11-24.

**No overall page cap.** The page's content runs out to its side gutters
on any screen; grids and rows fill the width. Paragraphs keep their own
measure (about 40rem) so lines stay readable. The measure belongs to the
text, not to the page. First applied to Wjavelength, replacing a 72rem
centered wrapper (2026-11-24).

When a breakpoint is needed, `40rem` (tablet / two-column) and `55rem`
(desktop / widest treatment) are the conventional starting values. No
custom-media variables — the kit has no build step and needs to work as a
plain `<link>`, so these are documented values to reuse by hand, not a
variable to reference.

## Layout: a record as one table

For a long list of like things (a teaching record), one full-width table,
newest first, one line per entry, beats grouped lists: type, date and place
become columns, and links sit beside the title, not in a mostly empty column
of their own. Rules fall between years, not rows. Under `55rem` each row
stacks, title first; because that changes `display`, keep explicit
`role="table"`/`row`/`cell` so it stays a table to screen readers. First used
on teaching.kristianbjornard.com (2026-12-19), after designforthe.net.

## Layout: a talk as an essay with slides

A talk turned into a page reads as running text, with the slides alongside as
illustration, not one row or card per slide. A short measure (about 38rem) on
the left; on a wide screen each passage's slides float into the remaining
width, the lead slide of a long passage large and the rest small. A slide with
no words joins the passage before it, short passages merge, and headings start
new ruled sections. On a phone the slides sit above their words. First used on
teaching.kristianbjornard.com talk pages (2026-12-19).

## Layout: the spread, two archives side by side

A candidate pattern, not shipped yet. Two columns that scroll on their own
on a wide screen, read side by side like a newspaper spread. Source:
haroldbennett.co.uk (looked at 2026-11-30): design work on the left,
writing on the right, one page, no navigation.

**Use it only when the two columns talk to each other.** Making beside
writing (the shirt and the essay behind it). Upstream beside downstream
(the Jones Falls sign: wetland and harbor). Claim beside evidence (a
syllabus and the student work). In beside out (Wjorth: income and
spending). Source beside output (a reading list and the issue it fed). Two
unrelated lists get one column. Same instinct as "Signatures": the layout
comes from the content's own metaphor, not from wanting two columns.

**The HTML order is the mobile order.** On a phone the spread stacks into
one long column and the two scrolls go away. Write the HTML in the order a
phone reader should meet it, and let the grid place the columns on wide
screens. Never reorder with `order`, `grid-template-areas` or
`column-reverse` to fake it: screen readers and the Tab key follow the
HTML, not the screen (WCAG 1.3.2, 2.4.3). `reading-flow` would fix that,
but it is Chromium-only so far. Put a jump link to the second column at the
top of the stack so it isn't buried thousands of pixels down.

**Independent scroll only from `55rem`.** Below that, one scroll. Each
scrolling column is a landmark (`<section aria-labelledby>`) with
`tabindex="0"`, so a keyboard can reach and scroll it, and it takes the
kit's focus ring. `overscroll-behavior: contain` stops a column's scroll
from dragging the page.

```css
.spread { display: grid; gap: 3rem; } /* 48px, on the 6px grid */

@media (min-width: 55rem) {
  .spread { grid-template-columns: 1fr 1fr; height: 100dvh; }
  .spread > section { overflow-y: auto; overscroll-behavior: contain; }
  /* HTML is in mobile order; place the columns here. */
  .spread > .first-on-wide  { grid-column: 1; grid-row: 1; }
  .spread > .second-on-wide { grid-column: 2; grid-row: 1; }
}

.spread > section:focus-visible {
  outline: 0.25rem solid var(--color-accent);
  outline-offset: -0.25rem;
}
```

**Captions like a museum label.** Each entry: title, then a spec line
(format, client or maker, size, year; for objects, material and carbon),
then the story. The spec line is `.caption-muted`. Matches "Book
documentation" and "Transparency: the receipt".

**Section heads as rules.** A 1px rule above and below each column's head
(`border-block: 1px solid var(--color-border)`), per "Structure: rules,
not chrome".

**Display size: ASK ME.** The source sets its column heads far past the
type scale, tight-tracked, running off the screen edge. The kit's largest
rung is `--text-3xl` (48/54), on the 6px baseline grid ("Typography:
baseline grid"). Options: (a) stay on the scale, `--text-3xl`; (b) add one
display rung above it, still on the grid; (c) a `clamp()` display size
outside the grid, only for the spread's column heads. A head that runs off
the screen clips its own words: keep the full text readable, either by
letting it wrap below `55rem` or with an `aria-hidden` display copy beside
the real heading.

Not borrowed from the source: its emoji ("Tells") and its pure black on
white (the kit's ground is cream and ink).

## Layout: stacked sheets (candidate, not shipped)

Drafted 2026-12-02. For wide screens. Each sheet is one level, broad to
specific, and each leaves an edge showing. Source: post.design.

**Use it when levels nest.** Map, then kind, then page. Three at most.
For two columns that talk side by side, use "the spread" instead.

- Depth means specificity, not click history.
- Each edge is a real link or button with a visible label, 44px or wider,
  with the kit focus ring.
- One ground for every sheet. Square corners. An ink rule marks the edge.
  No shadow.
- No motion required. Any transition is off under reduced motion.
- HTML order is phone order. On a phone, edges become top tabs.
- Static first: one page per level, plain links, no client JavaScript.

**Huge heads: ASK ME.** Liked on post.design. Open: (a) stay at
`--text-3xl`; (b) add one display rung on the 6px grid; (c) `clamp()` for
sheet titles only.

## Notes: marked by kind (candidate, not shipped)

A highlighted phrase says there is more, and what sort. The mark and its
note share a color. Reuses the kind tints in "Color: tints behind text".

| Kind | Mark fill | Note rule | Label | The note shows |
|---|---|---|---|---|
| Someone else's words | yellow-2 | yellow-6 | Quote | quote, who, source |
| A thing | cornflower-2 | cornflower-6 | Object | image, maker, year, material |
| A person | orange-2 | orange-6 | Person | name, one line, links |
| A definition | gray-2 | gray-6 | Term | one or two sentences |

- Your own pages are plain underlined links. Color is for what was brought in.
- Color never carries the kind alone. The note has a written label, and the
  mark has the same label in its accessible name.
- Four kinds is the ceiling.
- Wide screen: the note sits in the margin. Phone: a sheet from the bottom.
- Opens by tap, click or keyboard, never hover alone. Esc closes it.
- Try the native `popover` attribute first (no script). Every note links to
  its full page.

Measured (`scripts/contrast.py`), light mode: `--wjerk-black` on the fills,
yellow 10.06, cornflower 9.81, orange 9.44, gray 10.04. Step-6 rules on
`--wjerk-white`: 7.20, 7.38, 7.71, 7.34. Dark mode: not yet measured.

## Rooms: one shell, many rooms

Drafted 2026-12-07 from a study of robinsloan.com. The skeleton is the
same on every page: header, three nav items at most, `<main>`, footer.
What changes from room to room is its color set and its display face.
A room is a section of a site with one kind of content (the journal, the
essays, the index). Being tested first on kristian.bjornard.com (risky)
and then teaching.kristianbjornard.com (stable).

**Shipped** on kristian.bjornard.com, 2026-12-08: `.frame` and `.panel`
in `kit.css` ("frame and panel"). The rest of this section stays a
candidate until a second room uses it.

**A page is a surface on a ground.** The frame is a picked set on
`<html>`; the panel is a second picked set on `<main>`. It reads like
paper on a desk. The frame is thin. Nav lives on the ground, outside the
panel. Each region keeps its own contrast, so nothing on the panel is
checked against the frame, and the reverse.

**Every element has a job a reader would name.** If the reader couldn't
say what a thing is for ("the date", "the way home"), it goes. Sloan's
home page has three nav items and one directory. Check: list each
element on the page with its job; a blank is a cut.

```html
<html lang="en" data-set="blackout-neon">
  …
  <main data-set="butter-jam">…</main>
```

Check:

- Both sets are picked sets (`pick.py list`). Their text, muted and
  accent pass on their own grounds (`contrast.py`).
- The panel's ground against the frame's ground clears **3:1**, so the
  panel's edge reads without a shadow (WCAG 1.4.11, non-text contrast).
  `contrast.py pair <panel-ground> <frame-ground>`. Blackout-Neon around
  Butter-Jam: 18.97:1. Kiln-Spark (`red-6`) around Butter-Jam: 7.77:1.
- Text that sits on the frame (header, nav, footer) uses only the frame
  set's tokens. Text inside `<main>` uses only the panel's.
- Every set states its own `color-scheme`, light or dark, so form controls
  and scrollbars inside a light panel don't inherit a dark frame's.
  `color-scheme` is inherited, so without it Butter-Jam inside
  Blackout-Neon gets dark form controls. `pick.py` writes it.
- The frame is thin: about 6px (`0.375rem`, one grid unit) at every
  width, phone included.
- **Panel corners are square.** Tested live at 14px; a radius made the
  panel read as an app card, not paper on a desk. Square matches
  "Structure: rules, not chrome" and the stacked sheets. Decided
  2026-12-07. Check: no `border-radius` on `main` or the frame.

**Frame: Blackout-Neon to start.** Blackout-Neon frame, Butter-Jam
panel: panel edge 18.97:1. Kiln-Spark (`red-6`) stays the warm
alternative, 7.77:1 around Butter-Jam. Decided 2026-12-07, as a place to
start, not a final answer.

**One loud face, one quiet face.** A room uses one display face for heads
and one text face for reading, both from the roster and self-hosted. A
monospace face is allowed for code only. Check: count the families in the
room's `@font-face` rules and `font-family` stacks. Two, or three with a
mono.

- First room, kristian.bjornard.com (2026-12-07): **Fraunces** heads in
  the Butter-Jam accent `red-6` (`#8E2A2F`, 7.77:1 on `goldenrod-0`),
  **Libre Franklin** body. Tried and dropped: Bowlby One (too loud for an
  index page) and Playfair (too common).
- A head in the panel's accent is fine, because every picked accent clears
  4.5:1 on its own ground.

**Reading measure and hyphenation.**

- Body measure is 60 to 70 characters a line. Use `.measure` from
  `kit.css` (`31em`); not the page, which has no width cap ("Layout:
  mobile-first"). Check: count the characters in one rendered full line of
  body text, at desktop width. Not `ch`: it's the width of a zero, and in
  Libre Franklin `65ch` ran to about 93 characters (2026-12-08). Recount
  for another face and set `--measure`.
- `hyphens: auto` on body paragraphs inside `<main>` only. Never on heads,
  nav, links, labels, code, URLs or table cells. It needs `lang` on `<html>`: no
  `lang`, no hyphenation.
- Check: `grep -n 'hyphens' *.css` finds it only on the body-text
  selector, and `<html>` has a `lang` attribute.

**Body leading: 18/30.** The Sloan study liked line-height 1.6. At 16px
that's 25.6px, off the 6px grid ("Typography: baseline grid"). The
nearest grid fit: body text in a room at `--text-md` (18px) with
`--leading-lg` (30px), 1.67. Decided 2026-12-07. Check: body paragraphs
in `<main>` compute to 18px / 30px. Only reading text: labels, captions
and nav keep their own steps.

## Dates and places (candidate, not shipped)

**Every published page carries a date.** Show the year with five digits,
the Long Now way. Keep machine-readable values standard ISO.

```html
<time datetime="2026-12">December 02026</time>
```

- Five digits are for text a person reads. Never put a five-digit year in
  an attribute: `datetime`, URLs, file names, feeds and metadata stay ISO
  (`2026-12`, `2026-12-07`).
- Check: every page has at least one `<time datetime>` whose value matches
  `^\d{4}(-\d{2}){0,2}$`, and every year shown in text matches `0\d{4}`.
- Not yet tested: how VoiceOver, NVDA and TalkBack read `02026`. A screen
  reader reads the text, not the `datetime`. If one reads it badly, add
  visually hidden text with the plain year and hide the five-digit form
  from it (`aria-hidden`), rather than `aria-label` on `<time>`, which
  readers ignore unevenly.

**A place, by content type.** Journals, essays, case studies and the
colophon carry month, year and place. Everywhere else the place is
optional. A content-type default is checkable; "when the place matters"
isn't. The place comes from the page's front matter.

- Check: every page of those types has a dateline with a month, a year
  and a place.
- The dateline separator is a middle dot with a space on each side, the
  first a no-break space so the dot never starts a line:
  `December 02026&nbsp;· Baltimore`. Check: `grep -nP '\S·|·\S'` finds
  nothing in rendered text. Found missing on the teaching site
  ("Spring 2027· Maryland"), 2026-12-07.

**The colophon gives a reason.** Each typeface (name set in itself, with
designer and license), tool and style rule on the page gets one line of
why. Check: every family in the site's `@font-face` rules is named in the
colophon. Fonts are self-hosted, and each license is checked in
`libreFontLibrary/fonts.toml` before it ships; the license file ships
beside the font.

## Navigation: one bar, grouped, a second row for the group

An app with more than a few pages gets one site-wide bar in the layout, not
a button row hand-built on each page (Wjorth had eight pages with eight
different rows, and the only page that linked to everything was the
dashboard). Group the pages by the job they do, not one link per page: four
top-level links fit at phone width, seven don't. A group with more than one
page gets a second row, shown only while you're inside it. Pages keep only
controls that belong to them (a month stepper, a Print button); "back to
the dashboard" is the wordmark.

Built from the structure rules, not around them: a solid 1px border under
each row, square links, no fill or shadow. The current page is marked by
**weight plus a 3px underline in the ink color**, never by color alone, and
nav links use the full text color rather than the muted tone (the muted
tones are the ones that quietly fail contrast; ink on the ground measures
13.73:1). `aria-current="page"` on the exact page, `"location"` on the
group; the two rows are separate labelled `<nav>` landmarks. Link height is
44px. At phone width the wordmark and the theme toggle share the first row
and the links take the full row below; from `40rem` it is one row. First
built in Wjorth `app/` (2026-10-05); the site map lives in one file so a new
page is one line.

## Data on screen

From wjeather (2026-09-10), the first project where the kit carries data
rather than prose:

- **One variable per visual channel** — position, hue, texture. Two variables
  sharing a channel means neither reads.
- **Pink is the primary series,** a 2px line. A second series takes a hue no
  other layer uses *and* a dash (6/6, on the grid), so it survives grayscale
  and color-blindness.
- **Data tints sit inside the text budget** above, because the number and
  labels sit on them.
- **A big number scales to its card, not to the viewport.** Size a stat
  tile's amount from the tile's own width: wrap it in a size container
  (`container-type: inline-size`) and set `font-size: clamp(0.75rem, 13cqi,
  var(--text-lg))`, `white-space: nowrap`. Monospace digits are 0.6em wide, so
  13cqi fits about twelve characters (`-$100,000.00`) with room to spare, and
  the cap keeps it at full size when there's room. A fixed size with a
  breakpoint can't do this: four tiles at 640px are narrower than two at
  390px, so a breakpoint tuned for one breaks the other. Pair it with
  `break-words` on any text value (a category name) in the same tile. Wjorth
  KPI row, 2026-10-06.
- **Texture is line work:** wind as hatching, stars as stipple. The etching
  trope, and a way to add a variable without adding a hue.
- **The sky splits by day and night; falling weather doesn't.** In a
  weather encoding, conditions that are about light (clear, cloudy) get a
  day tint and a night tint, since a clear noon and a clear midnight really
  look different. Conditions that are about what falls (rain, snow, storm)
  keep one tint at any hour: "it's raining" is the fact, whatever the
  time, and a separate mark (the sunrise/sunset rule, below) carries day
  and night. It also saves tints: in light mode a night tint can't get
  darker than step 2, because the pink line drops under 3:1 on step 3, so
  a night version of a pale tint only gets grayer or shifts hue (wjeather's
  trial rainy night came out a brighter periwinkle, which reads as the
  opposite of night). In the key, show it as a table: By day | At night
  columns, the light skies in two cells, the falling weather spanning both,
  swatches touching with shared 1px ink lines (no gaps, so pale tints keep
  an edge against the page). wjeather, 2026-11-23: six sky tints.
- **A moment is a rule, not a tint.** When the thing to show is an instant
  (sunrise, sunset) rather than a span, draw a 1px solid rule edge to edge
  (in wjeather, Golden Rod for the sun: `goldenrod-6`, `goldenrod-3` dark), labelled in words ("sunset 4:42 PM") beside the time ticks, and drop
  any tick it would crowd. Snap the rule to the data's own grain (in
  wjeather, the hour break where the sky's color turns) and let the label
  carry the exact time. The picture is a painting of likely weather, not a
  timetable, and a rule off the grid would leave a sliver of mismatched
  color. Straight, solid and full-bleed, it
  can't be read as a data series (those curve) or as texture (hatching is
  faint dashes). wjeather, 2026-11-23: day versus night is better shown by a
  line than by giving every sky a second, night-time color, because the
  palette has few distinct pale tints left.
- **Anything drawn gets a spoken summary** for screen readers. Color and
  position are never the only carrier.
- **A progress bar is a bordered track and a flat fill,** square, no gradient
  or rounding. Fill is the primary data series (`--color-data-primary`, which
  already flips to pink-3 in dark mode); the track border is the text color.
  The amount is always stated in words next to it, and the bar carries
  `role="progressbar"` with `aria-valuenow`. Wjorth Baby Steps, 2026-10-02.
- **An abstract screen earns an on-demand key.** Sighted viewers get nothing
  from a spoken summary, and a system this compressed has to be learnable
  without being explained every day: a small `?` beside the other controls,
  opening a native `<dialog>` (focus trapped, Esc closes, focus returns).
  Never shown first — always one tap away. Draw the samples from the same
  tokens the screen uses, so the key can't drift out of sync with it.
  wjeather, 2026-09-11.
- **A plain-text numeric readout gets its own type texture, not just the
  body font at a smaller size.** wjeather (2026-09-20) added a humidity
  percentage under the hero temperature (`--font-display`, Basteleur) and
  set it in a self-hosted OFL monospace (IBM Plex Mono) instead of
  `--font-sans`. Same logic as texture-as-a-channel above, applied to type:
  the number reads as its own data channel — and fixed-width digits don't
  reflow the layout as the value updates. Colored with `--color-text-muted`
  (already verified against every sky-band tint, light and dark, per the
  "labels" contrast figures logged with each band above), not a new token.
  Reach for a mono face specifically for numbers that update in place; a
  static label has no reason to leave `--font-sans`.
- **Map a value so its everyday range gets most of the visible change.**
  A straight min→max mapping wastes the range when real data clusters at
  one end. wjeather's wind hatch (2026-09-26) ran line spacing linearly
  from 5 to 60 km/h. Everyday winds (6–20 km/h) moved it only 7px, so it
  read as constant, and only gales looked different. A square root on the
  normalized value (`t = √((v − min) / (max − min))`) spread 6–20 km/h over
  12px with the same end points. Use `t ** p` to tune it: a smaller `p`
  gives the low end more change. Log does the same for data spanning
  orders of magnitude. The curve distorts on purpose, so use it for
  at-a-glance or ambient encodings only. Never use it for bar lengths,
  axes, or anything read as an exact comparison. Related: any size drawn
  as an area (circles, squares) needs √ just to be honest, since area
  grows with the square of the radius.
- **One value may take two channels when one alone is too quiet.** This
  is the reverse of "one variable per channel" above: a channel still
  never carries two variables, but one variable can use two channels. The
  wind hatch gets both closer and darker as the wind strengthens (spacing
  36→6px, opacity 0.25→0.4), both driven by the same `strength(t)`, so
  they can't disagree. It's the same logic as the humidity line being hue
  *and* dash. Keep the second channel's range narrow: here the darkest
  hatch has to stay under the "quieter than the number and labels"
  budget, and the lightest has to stay visible on the darkest sky band.
  In wjeather, 0.25 has only been checked by eye on the partly cloudy
  bands so far.
- **A canvas is a deeper paper than what sits on it.** taste-translator
  (2026-10-16) puts the map on `white-4` and keeps cards and chrome on
  `white-0`, so cards read as sheets on a desk without a shadow (5.5 apart in
  OKLab, the same pairing as the Wjorth ledger stripe). Everything drawn
  straight on the canvas still passes: ink lines 11.81:1, `gray-6` lines and
  labels 6.32, the pink line 4.11. `white-2` was too faint to hold on a dim
  screen; `white-6` and deeper started to warm the pinks. In dark mode the
  logic runs the same way up the brown scale: the canvas stays `brown-9`
  and cards lift to `brown-8` (`brown-0` text 16.79, `brown-3` 9.37,
  `pink-3` 7.85).
- **A canvas gets a dot grid.** An infinite pan-and-zoom canvas on a plain
  ground gives no sign that it moved. taste-translator (2026-10-15) lays one
  dot per 24 world px (four 6px units) at ~25% ink, a hard-edged 1px dot
  that is quieter than the faintest edge. It scales and offsets with the
  viewport, and halves its density whenever dots would sit closer than 18
  screen px, so it never turns to noise at low zoom. It's texture as a
  channel, like wjeather's stipple. It carries position, not decoration.
  The on-demand key (below) applies here too: taste-translator's `?` copies
  wjeather's `Legend.svelte`.
- **A network graph is line work too.** taste-translator (2026-10-15) maps a
  web of rated films, books and records, and gives each edge variable its own
  channel: *hue* is preference (`--color-accent` where either end is loved,
  `--color-text` from a seed, `--gray-6`/`--brown-3` otherwise — 7.34:1 and
  10.49:1 on the ground, so even the quiet lines pass 3:1); *dash* is kind
  (solid parent→child, 6/6 dashed bridge, 1/4 dotted hand-drawn link);
  *weight* is strength (2 / 1.5 / 1px). Dash lengths and stroke width are
  divided by the canvas zoom so the line work stays the same on screen at any
  scale. No glow filter — a blur is softness, not data.
- **Node state is carried by the rule, not by fading the text.** The same
  project's cards: seed = 2px ink frame; loved = pink rule; "part of me" =
  2px pink rule on `--color-accent-subtle` (ink 10.44:1 on `pink-0`, the rule
  3.63:1); disliked = dashed rule and `--color-text-muted` text; hidden-but-
  shown = dotted rule and struck-through title. Ink before a second hue, as
  with onething's state marks. Opacity fades stay on the *lines* (a disliked
  edge at 35%), never on text someone has to read — a 45%-opacity card is
  how the previous version quietly failed AA.
- **A printed map groups places with hue, and the pale step is too pale.**
  Where color says which trip, season or set a place belongs to, give each
  group its own Wjerk hue: step `2` fills, step `6` dots, labels in ink
  with the year or name written out, so nothing rides on color alone. Step
  `0` fills (cornflower, green, goldenrod) all but vanished into the White.
  Ink on the step-2 fills runs 7.93:1 or better (green, goldenrod, orange,
  cornflower, pink). Chosen from a drawn lineup, 2026-12-09.

## Data portability: plain text as the canonical form

From Wjorth (2026-09-19), a budgeting dashboard: prefer Markdown, JSON, or
CSV as a project's durable, canonical representation of its own data over
an app-specific opaque store — because it stays reusable as needs change,
without waiting for that need to be anticipated in advance. "Create
anywhere, publish everywhere": collect and organize data once, in a form
plain enough that a different tool, a script, or a future rebuild can pick
it up without a migration.

Concretely: Wjorth's state (transactions, budgets, categorization rules)
lives in a plain `state.json` file on disk, not browser `localStorage`,
specifically because (1) it survives a browser cache clear or a switch
between browsers on the same machine, (2) it's inspectable and hand-editable
without a debugger, and (3) the project already needed local filesystem
access for its CSV inbox, so this cost nothing extra. Same instinct as
`chair-ness`'s are.na-channel-plus-`manifest.csv` pattern (this repo,
"Images: local cache, shared and gitignored") — the heavy/derived asset is
disposable, the thin structured record is the thing worth keeping.

This is a general project-shape preference, not a hard rule: a real
multi-user or concurrent-access need is a legitimate reason to reach for an
actual database instead. The default assumption for a personal, single-user
tool should still be plain text first.

## Capture screens: the screen is the physical thing

A page whose job is to record what's in front of you (library /scan: add a
book, walk a shelf) is composed around the camera, not a form. Camera first,
full width, in the dark panel; the controls sit around it.

- **Show the physical thing as it's captured.** Walking a shelf draws the
  shelf as scanned: one spine per book, in scan order. Don't draw what the
  database already knows (that answers "where is it", not "what's missing").
- **Quiet for agreement, loud for news.** A match is a short outlined spine
  and stamps itself; the books that need a decision (moved, new) are full
  height, ink and accent. A shelf with nothing to fix looks calm. Encode by
  height and fill as well as color, and say the same in the tally.
- **Stop only for the exception.** Auto-confirm what matches; pause the
  camera for the one thing that needs a person, then resume.
- **One load, then local.** Fetch the whole catalog once so each scan is
  answered instantly; only unknowns call out.

## Icons: one family across sites and apps

Every site and app gets a mark from one family (2026-09-11: onething, oblique
stuff, bjornpaedia, the wjerk.shop stores, wjeather). The frame is constant;
one thing varies.

**Constant**

- **A solid white, full-square background.** Never transparent — iOS fills
  transparency with black — and the white ground is what makes the set read
  as a set on a home screen or tab bar.
- **A bordered square in dark brown line work** (`--brown-8`, #191513), with
  its shadow built from stacked offset outlines rather than a blur. "Rules,
  not shadows," as the mark itself.
- **Generous white margin** around the frame, so platform crops (Android's
  circles and squircles, iOS rounding) only ever trim background.

**Varies, one per site**

- **A single pale fill** inside the square. Prefer a kit tint (steps 0–2,
  measured against the brown); a custom fill is a deliberate exception.
  OneThing's plain white is the neutral root.
- **A monogram in the site's own typeface** — the type rule again: letterforms
  vary by project, the license stays constant. Outlined OFL glyphs are fine in
  a logo.

a.wjerk.shop's etched globe breaks the frame — see NOTES.md.

taste-translator (2026-10-15) keeps the frame and takes a custom fill: a
dusty rose, `#C98F8E`, darker than any kit pink step 0–2. The brown line work
measures 6.74:1 on it. Its mark is the app's own subject, a hub of radiating
nodes, with a "TT" monogram at the center.

Wjaffle (2026-11-06) takes a kit tint: `goldenrod-1` (#FFEAAE), toast-colored
for an app named after a toasted sandwich, the brown at 15.23:1 on it. The
monogram is an italic W outlined from Newsreader (OFL) at weight 500, the app's
display face. 300 matched the page's headline but went spindly at tab size.
Next.js serves `app/icon.svg` and `app/apple-icon.png` by file name, no
`<link>` needed.

toreallyappreciatedesignyou (2026-11-09) takes `yellow-1` (#F1EEAB, the brown
at 15.16:1) and swaps the monogram for three dots, the ellipsis in its
sentence. A mark drawn from shapes skips the outlining step.

Wjould you use it? (2026-12-08, libreFontLibrary) takes `pink-1` (#F6C0D8) and
a "W?" outlined from Basteleur Bold (OFL), the face its stamps are set in.

**Export, all from one SVG**

| Where | File | Notes |
|---|---|---|
| Browser tab | `favicon.svg` | The source SVG as-is |
| iOS home screen | `apple-touch-icon.png`, 180×180 | Opaque; `<link rel="apple-touch-icon">`. iOS rounds the corners — don't pre-round. iOS keeps the icon from when a site was added; re-add it to see a new one |
| Android / installable web app | 192×192 and 512×512 PNG, in a web manifest | Keep the mark inside the center ~80% (the maskable safe zone) |
| App Store, if ever native | 1024×1024 PNG | Opaque, square, no rounding |

On macOS the PNGs render straight from the SVG with Quick Look —
`qlmanage -t -s 180 -o . icon.svg`, repeated for 192 and 512. Check the result
is fully opaque: Quick Look writes an alpha channel even when no pixel is
transparent.

## Interface icons: where to find them

For icons inside a page or app (the site's own mark is "Icons: one family",
above). A shelf to reach for, checked 2026-12-08. Nothing here has been used
in a project yet.

**A word first.** Stock icons nobody asked for are a tell ("Tells: defaults
nobody asked for"). Add one where a word won't do.

**SVG, not an icon font.** Easier to make accessible, and only the icons used
get shipped. An icon that carries meaning needs a text label or accessible
name; a decorative one gets `aria-hidden="true"`.

| Set | License | Reach for it when |
|---|---|---|
| [Lucide](https://lucide.dev/) | ISC | The default. General interface icons, grown from Feather. SvelteKit: `npm install @lucide/svelte` |
| [Phosphor](https://phosphoricons.com/) | MIT | The icons need several weights |
| [Tabler](https://tabler.io/icons) | MIT | Lucide doesn't have it; very large set |
| [Octicons](https://primer.style/octicons/) | MIT | GitHub's set, small and consistent |
| [Weather Icons](https://erikflowers.github.io/weather-icons/) | OFL | Weather symbols (wjeather). No updates since 2023 |
| [Devicon](https://devicon.dev/) | MIT | Programming and tool logos. The logos remain trademarks |

Not Remix Icon: it moved from an open license to its own in January 2026.

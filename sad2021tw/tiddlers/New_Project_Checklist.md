Part of [Design Rules](#Design%20Rules). Color and type rules are on [Wjavelength](https://wjavelength.wjerk.shop/rules). The fonts are in [libreFontLibrary](https://github.com/bjornmeansbear/libreFontLibrary).

Moved from `CHECKLIST.md` in Wjavelength on 2026-12-22. The text is unchanged. A section name in quotes now points to a file in this folder, or, for color and type, to `RULES.md` in Wjavelength.

Run this before any design work starts, on any project: OOKB, Wjerk, or
personal. Answer in fragments. If a box won't check, stop and find out why.

Copy it into the project as `brief.md`. Section names in quotes point to
RULES.md.

---

## 1. Home

- [ ] Which family? `ookb.co`, `wjerk.shop`, or neither ("Scope note").
- [ ] Does it already exist under another name? Check before starting fresh.
- [ ] Where do its files live? Its own repo, or a folder in an existing one?
- [ ] Public or private? If the code is public, where do the private notes go?
- [ ] Does it touch money, family, or anything personal? Then no data in any repo.

## 2. Brief

- [ ] **Purpose.** What it does in the world. One sentence.
- [ ] **Audience.** Who it's for. What they leave with.
- [ ] **Action.** What they should do next. One thing.
- [ ] **Done.** What "working" looks like. How you'd know in a year.
- [ ] **Limits.** What it will never be.
- [ ] **Links.** What it feeds, and what feeds it.

If Purpose takes more than one sentence, it's two projects.

## 3. Depth

- [ ] Five-minute version or deep version? ("Signatures": match the depth to the time.)
- [ ] Deep: what is the content's own metaphor? A library has shelves. A vote has stamps.
- [ ] Which signature does it carry, so it reads as family without the palette?
- [ ] Can it reuse collected materials before anything new? ("Ethos")

## 4. System

- [ ] `kit.css` linked, not copied by hand into new values.
- [ ] Every decision marked measured, ruled, or ASK ME ("Decisions").
- [ ] Contrast measured with `scripts/contrast.py`, both modes ("Contrast", "Dark mode").
- [ ] Viewer settings honored: color scheme, contrast, motion ("Viewer settings").
- [ ] Mobile first. The HTML order is the phone's reading order ("Layout").
- [ ] Type from the roster, open/libre first ("Typography").
- [ ] Run the tells: emoji, centered hero, feature cards, muted gray, hover glow ("Tells").

## 5. Form

- [ ] Which reference is closest? What's borrowed, what isn't?
- [ ] One column or two? Two only if they talk to each other ("Layout: the spread").
- [ ] What's the one big thing on each screen?
- [ ] Captions: the spec line first, then the story ("Transparency: the receipt").

## 6. Scope

- [ ] Smallest version worth shipping?
- [ ] What's cut from version one? Write it down.
- [ ] Ship date. A date, not a feeling.

## 7. Record

- [ ] Any ASK ME answered gets written back into RULES.md as a rule.
- [ ] Project decisions logged where the project's notes live.
- [ ] Brief filed.

---

## Before shipping

- [ ] Brief still true? If the project drifted, update the brief or pull it back.
- [ ] Keyboard only: everything reachable, focus always visible.
- [ ] Screen reader: reads in a sensible order.
- [ ] No state shown by color alone: every error, status and selection has a word or shape too ("States and errors").
- [ ] Forms: submit with everything empty. A summary at the top, a message under each field, focus lands on the summary.
- [ ] No disabled buttons. Anything that can't act says why, at full contrast.
- [ ] `scripts/lint.py <site>` passes. Read the warnings and the EYE lines too.
- [ ] `scripts/contrast.py` passes every pair, light and dark.
- [ ] `scripts/drift.py`: no stale pasted colors.
- [ ] Phone, slow connection: loads and makes sense.
- [ ] Page weight measured. Carbon per visit stated honestly ("Transparency").
- [ ] Links between projects work both ways.
- [ ] No secrets, keys, or personal data in the repo.

What the linter can't judge, by eye:

- [ ] Text on photos reads. The linter flags these as EYE.
- [ ] Alt text says what a sighted reader gets at a glance, not "photo".
- [ ] Every element has a job a reader would name. Cut the blanks.
- [ ] Every claim and number checked against the data.
- [ ] Motion only where it says something.
- [ ] Addresses open a map. (Phone numbers as `tel:` links: the linter checks.)

Part of [Design Rules](#Design%20Rules). Color and type rules are on [Wjavelength](https://wjavelength.wjerk.shop/rules). The fonts are in [libreFontLibrary](https://github.com/bjornmeansbear/libreFontLibrary).

Copied from the Claude Doc of the same name on 2026-12-22. Only section 1 changed, so it points at the repo map. From now on, edit it here.

How Bjorn hands over taste, mockups and ideas so new work rolls out the way he would roll it out. Drafted Dec 18, 02026, from a voice call. Edit freely.

## 1. One source of truth

- The rules are the boss. Taste lives in them, not in memory or on Are.na. The README in wjerk-notes says which repo holds which rule: color and type in Wjavelength's `RULES.md`, everything else in wjerk-notes `public/`.
- Code leads, mockups borrow. If Penpot and the repo disagree, the repo wins until you change it.
- Every new build starts by reading the rules. Every build ends with a check against them.

## 2. Tokens: repo first, Penpot second

- kit.css already holds the real values. Its names become the token names.
- Load the same names into Penpot so a mockup and the code speak one language.
- Start small: color, type scale, spacing. That covers most decisions.
- Accessibility is part of a token: every text and background pair carries its computed contrast ratio (WCAG AA minimum).

## 3. Mock up in Penpot

- Penpot runs on your laptop and has an MCP setup. When it’s on, Claude reads the file directly and builds from it.
- When it’s off: export SVG and CSS into the repo beside RULES.md. Never hand over only a screenshot.
- Figma still works as a fallback, since it’s readable now.

## 4. Taste reference: one small, labeled channel

- Make one Are.na channel of 20 to 30 blocks.
- Each block gets one line on what you like about it (the type, the density, the way links behave).
- A labeled small set beats a thousand silent saves. The big channels stay as background.

## 5. Layouts as named patterns

Every layout becomes a pattern with a name, not a picture. Each pattern entry holds four things:

1. **Name:** plain, sayable. “The two-column spread.”
2. **Mockup:** a quick Penpot frame.
3. **Structure:** the actual CSS grid (or page grid for print).
4. **Purpose and limits:** what it’s for, and what it does at 320 px.

Then you can just say “use the spread here.” A picture alone gets copied on the surface. A name plus a reason gets applied where it fits.

## 6. From concept to constraint

An idea can’t be built until it’s a rule you can check.

1. **Idea:** the place sets the grid.
2. **Constraint:** page sizes come from the building’s measurements.
3. **Rule:** these ratios, these columns, these margins.

Write it as plain text: page size, margins, main grid lines as numbers, plus one line on why (“the gutter matches the nave’s aisle”). Numbers let it be built. The reason says what to do when something doesn’t fit.

## 7. Units: ratios carry the idea

- Write the idea as a ratio: “the margin is one twelfth of the page width,” taken from the source (the building, the content, the object).
- Print: put the real millimeters beside the ratio. Keep one unit system per document.
- Screen: the same ratios become percentages or fr units, so the logic carries over.

## 8. The build loop

1. Read RULES.md and the named patterns.
2. Read the Penpot file (live or exported).
3. Build.
4. Critic pass: check the build against RULES.md and the interface rules (alt text, text index, under 500 KB, works without JavaScript, AA contrast, 320 px).
5. Anything new that worked becomes a rule or a pattern. Anything that broke a rule either gets fixed or changes the rule, on purpose.

## Pattern template

Copy this for each new pattern in RULES.md:

```
### Pattern: <name>
For: <what content or job it serves>
Idea: <the concept, one line>
Ratios: <margins, columns, gutters as ratios>
Print: <real sizes in mm, if any>
Screen: <CSS grid in % or fr>
At 320 px: <what collapses or stacks>
Why: <one line, the reason that settles edge cases>
Mockup: <Penpot frame or exported file>
```

## Related

- Interface lessons from six web references (the 11 rules): https://claude.ai/artifact/GtjSYgQcHR1axZtVzp1op1

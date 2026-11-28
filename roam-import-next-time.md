# Roam import: what's left (Section 4)

**Status, Nov 28 2026: section 4 is done.** Everything still useful in the Roam export is now in the wiki. Not yet committed. What happened:

- **Added to existing tiddlers.** Roam content the tiddler lacked went into: Education, Climate Designer (Kalmus reading), Spontaneous Lamps (the four rules), GNU (definition + gnu.org), Maintenance (Hail the Maintainers), Stewart Brand, Brian Eno, Dieter Rams (Vitsœ quote), Sustainable Graphic Design (class guests, themes), Sustainability (two short definitions), Systems, The Sustainabilitist (related notes), Long Now Foundation (people), A Library (the Sustainabilitist Library, plus the new library site), Everything Is Connected, How Buildings Learn (citation), The Futures Cone (Voros link), Blender, Grafting, Principles.
- **What Is Sustainability?** The Heinberg reading notes, including the five axioms, now sit in the existing Source tiddler.
- **Already in the wiki, nothing to add.** The Sustainabilitist Manifesto: every principle is its own tiddler with the Roam wording. Teaching Philosophy: every paragraph is its own tiddler (A Good Teacher, Complexity, On Practicing…). These Gestures, Make/Unmake, Ten Principles, Buckminster Fuller, Super Normal, Inkscape, GIMP, the people pages.
- **A second pass** over every Roam page with real content, Nov 28. It added the nine Rams principles that [[Ten Principles for Good Design]] linked to but didn't exist yet (each with Rams' own explanation, from Vitsœ) and a [[Utopian]] definition. Butler, Obsolescence and the Tversky quote were already in.
- **Left out on purpose:** the February 2021 daily-note pages that are diary ("Freaking out", the icy beach drive, IRB courses).
- **Dropped, per the working rules:** Roam hashtag and keyword lines, "Notecard" scaffolding, Firebase image links. The near-miss pages in 4b and the F/LOSS pages in 4c are empty in Roam (0–10 bytes).


Source: `~/Library/CloudStorage/Dropbox/TO SORT/020210415-InsaneDesktopCleanup/Roam-Export-1614486916757` (305 files, exported Feb 27, 2021).
Target: `sad2021tw/tiddlers/`.

**Working rules we settled on:**
- Skip empty Roam stubs (link targets with no body).
- Thin pages are fine; interlink more later.
- Leave out personal/diary lines, other people's emails, and email addresses (the wiki is public).
- Use Roam dates for `created` where known.
- Drop Roam hashtags, link to existing tiddlers instead; avoid red links where a tiddler exists.
- Alternate spellings get a small pointer tiddler (see "aliases for a tiddler").

---

## 4a. Same title, but Roam has content the tiddler lacks
Decision for each: append the Roam extras under a heading, show a side-by-side first, or skip.

**Bigger (most worth a look):**
- [x] **The Sustainabilitist Manifesto**: Roam 6.2 KB, only ~26% overlap with the tiddler
- [x] **What Is Sustainability?**: Roam is Heinberg reading notes (~4.7 KB); the wiki tiddler "What is Sustainability" is a different thing. Probably its own Source tiddler
- [x] **Education** (~1 KB, 32% overlap)
- [x] **Climate Designer**: image + links (Peter Kalmus "live with the climate crisis" article, "Potential readings")
- [x] **These Gestures Are Undoubtedly Utopian** (~560 B, 51%)
- [x] **Spontaneous Lamps** (~530 B)
- [x] **GNU** (~470 B); **Maintenance** ("Hail the maintainers", Aeon article); **Stewart Brand** (~340 B)
- [x] **Brian Eno**, **Dieter Rams**, **Sustainable Graphic Design**, **Sustainability** (~270–350 B each)
- [x] **The Sustainabilitist** (~370 B, 25%), **Systems** (~360 B, 75%)

**Smaller:** How Buildings Learn, Everything Is Connected, Super Normal, Michael Bierut, Pragmatic Utopian, Biomimicry (Biomimicry already got the 9 principles + tags), Inkscape, Blender, GIMP, Kristian Bjørnard, Charles Sanders Peirce, Stephen Farrell, Marc O'Brien, People Doing People Things, The Futures Cone, ReCycle / ReDuce / ReUse, All Designs are Predictions, Alain de Botton, Andrew Shea, Eric Benson, William James, The Architecture of Happiness, The Libre Designer, Principles, Grafting. Most are a line or two.

## 4b. Near-miss titles (probably the same thing under a different name)
- [x] 10 Principles of Good Design ↔ **Ten Principles for Good Design**
- [x] A Teaching Philosophy (10 KB) ↔ **Teaching Philosophy**
- [x] Buckminster Fuller ↔ **R. Buckminster Fuller**
- [x] The Long Now Foundation ↔ **Long Now Foundation** (questions already merged)
- [x] The Sustainabilitist Library ↔ **The Sustainabilitist**
- [x] How Do We Define Sustainability (two files) ↔ **Define: Sustainability** / **Definitions of Sustainability**
- [x] Design-a-Days ↔ **Design Atlas**
- [x] Vernacular Design ↔ **Vernacular** (already resolves; check for any Roam content)
- [x] Whole Earth Catalog, Tiddly Wiki / Tiddly Roam (done), BigIdeas ↔ Big Ideas, Essay ↔ Essays, GraphicDesign / Graphic Design 3 ↔ Graphic Design, Lectures ↔ Lecture, ProductDesign ↔ Product Design, sustainable ↔ Sustainability: mostly empty Roam pages, likely nothing to do

## 4c. Roam-only pages about Roam / tags
- [x] `F/LOSS`, `F/LOSD` (folder `F/`), `Free/Libre Open Source` (folder `Free/`), `Make/Unmake` (folder `Make/`): decide keep or skip

---

## To resume
Tell Claude "continue the Roam import from `roam-import-next-time.md`". The comparison script from this session was in a temp folder; Claude can re-run a fresh comparison if needed.

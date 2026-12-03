# PROOFLINE — Visual Memory

**The single canonical visual-learning memory for Proofline.** Only images explicitly authorized by the user for `/decode`, `/decode batch`, `/decode & learn`, or an equivalent clear request are registered here. Each image receives one chronological record. This file also stores cross-reference learning: visual techniques, storytelling techniques, composition recipes, and visual quality benchmarks, each linked to source IMG IDs. Read it before visual planning, image prompting, or visual QA. There are no other visual-memory stores.

**Structure of this one file:**
- **Intake Index** — one row per image (the registry).
- **Consolidated visual knowledge** — motif inventory, palette evolution, episode vocabulary, accepted/rejected directions, visual technique library, storytelling technique library, composition recipe library, visual quality benchmarks, and learning status register.
- **Image Decode Records** — appended sections at the bottom, one per image, following `templates/IMAGE_DECODE.md`.
- **Cross-Reference Learning Records** — dated synthesis records comparing authorized images and citing source IMG IDs.

**Merge rules:** factual visual observations come only from `VERIFIED-VISUAL` records; storytelling interpretations are explicitly labeled and traceable; cross-reference claims cite multiple verified IMG IDs; history is append-only; corrections are dated notes, never silent rewrites; an image whose SHA-256 already exists reuses its existing section instead of creating a duplicate. Original image files are not stored here — they are referenced by path + SHA-256 (reference-only policy).

---

## Intake Index

| IMG ID | Date | File / SHA-256 prefix (16) | Origin class | Rights / disclosure class | Episode | Status |
|---|---|---|---|---|---|---|
| _(none yet — the first explicitly authorized decode creates the first row)_ | | | | | | |

## Consolidated Motif Inventory

### Paper stocks & surfaces
_Tone families observed (light cream / bleached newsprint / aged tan / manila / darker stock), grain, fiber, lighting. Goal: beat-to-beat variety, never one flat shade._

### Depth plane structures
_Back-to-front stack patterns observed in decoded collages (which elements sit background / middle ground / foreground), overlap and occlusion habits, and which plane carries the hero. Record the static back-to-front arrangement only; this shelf does not describe or prescribe animation._

### Archival elements
_Newsprint blocks, map fragments, halftone photographs, documents, stamps, ledger lines — and which read as authentic evidence._

### Cutout treatments
_Scissor-cut edges, torn edges, drop shadows, layering order, overlap patterns._

### Annotation devices
_Typewriter caption strips, handwriting, masking tape, red string, brass pins, rubber stamps, plus handwritten arrows, irregular circles, translucent highlights, underlines, margin notes, connectors, and labels. Record mark type, stroke weight, material, target, placement, exact wording, editorial/source distinction, and whether it preserves legibility. Candidate techniques never override `workflow/HANDWRITTEN_ANNOTATIONS.md`.

### Signal accents
_Hot-red usage (what it marks) and restrained mustard usage; deviations from the approved palette._

### Color plate moves
_Recurring color-plate decisions worth reusing: dominant / texture / accent ratios, accent placement rules, and full-palette combinations that worked, each with IMG-ID provenance._

### Composition patterns
_Focal points, reading paths, negative space, density, 16:9 handling, caption safe areas._

### Typography
_Headline lettering, caption type, legibility at small sizes._

### Visual technique library
_Reusable methods with IDs, observed construction, principle, suitable use cases, limitations, source IMG IDs, and learning status._

### Storytelling technique library
_Visual narrative function, attention path, information revealed/withheld, metaphor, and audience effect. Separate observation from interpretation._

### Composition recipe library
_Modular blueprints with purpose, plane roles, element hierarchy, negative space, text zones, materials, variable slots, beat contexts, constraints, and source IMG IDs._

### Visual quality benchmarks
_Reference-derived checks for hierarchy, legibility, composition, paper/cutout treatment, story relevance, coherence, and evidence integrity. Distinguish approved standards from candidates._

### Learning status register
_Items are LEARNED-CANDIDATE, USER-APPROVED, or REJECTED. Candidates inform creative options but never override the Channel Bible. Promotion requires explicit user approval._

## Palette Evolution Log

| Date | Shift | Source IMG IDs | Rationale |
|---|---|---|---|
| _(none yet)_ | | | |

## Episode Visual Vocabulary

| Episode | Vocabulary notes | Key IMG IDs | Status |
|---|---|---|---|
| _(none yet)_ | | | |

## Accepted / Rejected Directions

_Dated notes on visual directions accepted or rejected, with the reason and source IMG IDs. This prevents re-litigating settled looks and stops rejected motifs from re-entering prompts._

- _(none yet)_

---

## Image Decode Records

_Append image records oldest first, following `templates/IMAGE_DECODE.md`. Cross-reference synthesis records follow the image records and use IDs such as `VL-20261203-001`._

_(none yet — the first explicitly authorized decode creates the first section)_
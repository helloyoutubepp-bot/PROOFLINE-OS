# Image Decode Record — IMG-YYYYMMDD-NNN

> One record per image passed to the system. **Every image is decoded; none is skipped.**
> Layer A is filled from `tools/decode_images.py` output (deterministic, machine-verified).
> Layers B–G are filled by the assistant viewing the image directly. Describe only what is
> actually visible — never invent content. If the image cannot be viewed, mark the record
> `UNVERIFIED-VISUAL` and fill Layer A only.

## Layer A — Identity & Provenance (deterministic)

- IMG ID: IMG-YYYYMMDD-NNN
- Source filename:
- Original storage location (path / URL / user library):
- SHA-256:
- Fingerprint file: `memory/visual/fingerprints/<sha256_16>.json`
- Format / dimensions / aspect / bytes:
- Palette (tool output):
- Signal accents detected (hot red / mustard):
- Image origin: USER-SUPPLIED / AI-GENERATED / ARCHIVAL SCAN / THIRD-PARTY WEB / OTHER:
- Rights / disclosure class: AUTHENTIC ARCHIVAL / GENERATED / RECONSTRUCTION / ILLUSTRATION / THIRD-PARTY
- Episode / project association:
- Decode date:
- Decoder (assistant + tool version):
- Visual status: VERIFIED-VISUAL / UNVERIFIED-VISUAL

## Layer B — Base Surface

Paper stock, tone family (light cream / bleached newsprint / aged tan / manila / darker stock),
grain, paper fiber, lighting, matte vs. sheen. Note the stock tone so future beats vary it
(Channel Bible §10: do not repeat one flat shade).

## Layer C — Archival Layer

Newsprint blocks, map fragments, halftone photographs, documents, rubber stamps, ledger lines.
Legibility of any text. Does anything read as authentic evidence? If yes, it must remain
recognizable and unchanged in any adaptation.

## Layer D — Subject / Cutout Layer

Hero object, figures, shapes. Scissor-cut edge treatment, drop shadows, layering order,
which elements overlap which, depth cues. This layer maps to animation layer order
(Channel Bible §12: assemble layer by layer, then hold).

## Layer E — Annotation Layer

Typewriter caption strips, handwritten notes, masking-tape fragments, red string, brass pins,
arrows, circles, stamps. Transcribe any legible text exactly.

## Layer F — Signal Layer

Hot-red usage: what does it mark (evidence, contradiction, warning, key date)?
Mustard usage: secondary emphasis / hierarchy. Overall adherence to the desaturated
archival palette with restrained accents.

## Layer G — Composition, Typography & Evidence Treatment

- Focal point and reading path:
- Negative space / density:
- 16:9 suitability and caption safe areas:
- Typography (headline style, caption style, legibility at small size):
- Evidence treatment: what looks like a real record; required disclosure; anything that must
  never be altered, cropped, or restyled in a way that changes what it appears to prove.

## Reusable Motifs → Consolidated Memory

Bullet the motifs worth merging into `memory/visual/VISUAL_MEMORY.md`
(paper-stock pairings, cutout treatments, annotation devices, composition patterns,
palette moves, typographic moves).

## Beat Mapping

What kind of narration beat could this image carry (cold open, document reveal, timeline,
contradiction, aftermath, closing)? Which Proofline episode vocabulary does it fit?

## Do / Avoid Notes

- Repeat:
- Avoid:
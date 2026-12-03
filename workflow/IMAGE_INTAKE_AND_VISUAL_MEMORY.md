# Image Intake, Decode, and Visual Memory Protocol

**Scope:** applies whenever an image is passed to the system — at any production stage,
for any purpose (style references, generated assets, evidence scans, thumbnails, test probes).
This is how Proofline turns passed images into persistent, layered visual memory and then
uses that memory when designing episode visual beats.

**Purpose images:** editorial VOX-style paper-collage cutouts are the primary reference
material, but every image received is decoded regardless of type or origin.

---

## The core rules

1. **Decode every image.** No passed image is silently ignored, summarized in one line,
   or skipped because it "looks similar." Each receives an IMG ID: `IMG-YYYYMMDD-NNN`.
2. **Decoding is layered.** Every decode has a deterministic layer (Layer A) plus semantic
   layers B–G defined in `templates/IMAGE_DECODE.md`.
3. **Memory is layered.** Per-image records feed a consolidated visual memory, which feeds
   episode visual-beat design (see "Memory layers" below).
4. **Memory is saved.** Every decode record is written to `memory/visual/entries/` and the
   consolidated memory is updated in the same session. If repository write access is not
   authorized, deliver the complete files/patch to the user and say so plainly — never claim
   a save that did not occur.
5. **Memory is used.** Before designing visual beats (workflow steps 6–7), the assistant
   reads `memory/visual/VISUAL_MEMORY.md` and every cited entry, and each visual beat
   references an IMG ID or is marked `NEW`.
6. **Decode only what is observed.** Records describe what is actually visible in the image.
   If an image cannot be viewed (no multimodal access, corrupt file), the record is marked
   `UNVERIFIED-VISUAL` with the deterministic layer filled and the semantic layers left
   explicitly empty. Never fabricate decode content.
7. **Evidence protection carries over.** Anything in an image that reads as authentic
   evidence is flagged in Layer G and inherits the Channel Bible's evidence-preservation
   rules for animation and adaptation.

---

## Intake procedure (per image)

1. **Register.** Assign the IMG ID and record provenance: source filename, where the
   original lives (user library, drive, URL), origin class, and rights/disclosure class.
2. **Fingerprint (deterministic layer).** If code execution is available, run:

   ```bash
   python3 tools/decode_images.py path/to/image.png [more images...]
   ```

   This computes SHA-256, container format, dimensions, aspect ratio, and (with Pillow
   installed — `pip install Pillow`, optional) the dominant palette plus hot-red/mustard
   signal flags. It writes `memory/visual/fingerprints/<sha256_16>.json` and reports
   duplicates: an identical hash means the image was already decoded — reuse the existing
   IMG record instead of creating a second one.
   If code execution is unavailable, record what can be established (filename, user-stated
   origin, dimensions if visible) and mark the palette fields `UNVERIFIED`.
3. **View and decode semantically.** Look at the image directly and complete Layers B–G
   from `templates/IMAGE_DECODE.md`: base surface, archival layer, subject/cutout layer,
   annotation layer, signal layer, composition/typography/evidence treatment.
4. **Save the record.** Write the completed record to
   `memory/visual/entries/IMG-YYYYMMDD-NNN-<short-slug>.md`.
5. **Merge into consolidated memory.** Update `memory/visual/VISUAL_MEMORY.md`: add the row
   to the Intake Index, merge reusable motifs into the relevant inventory sections, and log
   palette evolution if the image shifts the palette.
6. **Link to production artifacts.** When the image (or a derivative) is used in an
   episode, reference the IMG ID in the asset ledger's *Visual Memory Ref* column and in
   storyboard/beat notes.
7. **Batch rule.** When several images are passed at once, process all of them in the same
   session and report the IMG ID assigned to each. Partial intake must be stated explicitly.

---

## Memory layers

| Layer | File(s) | Content | Written when |
|---|---|---|---|
| **0 — Intake registry** | `memory/visual/VISUAL_MEMORY.md` § Intake Index | One row per image: IMG ID, date, hash prefix, origin class, episode, decode status | At intake |
| **1 — Per-image decode records** | `memory/visual/entries/IMG-*.md` + `memory/visual/fingerprints/*.json` | Full layered decode + deterministic fingerprint, one per image | At intake |
| **2 — Consolidated visual memory** | `memory/visual/VISUAL_MEMORY.md` | Aggregated motifs, palette evolution, composition patterns, accepted/rejected directions, per-episode vocabulary | After every decode; merged, not overwritten |
| **3 — Episode linkage** | Asset ledger, episode log, storyboard beats | IMG IDs referenced by assets and visual beats | During production |

Original image binaries are **not** committed by default. The repository stores the text
memory (decode records, fingerprints, hashes); originals stay in the user's library and are
referenced by path + SHA-256. Commit originals only when the user explicitly asks and file
sizes are reasonable.

---

## Using visual memory when designing an episode's visual beats

1. **Read before designing.** At workflow steps 6–7 (storyboard and image prompts), read
   `memory/visual/VISUAL_MEMORY.md` in full, then read the entries cited for motifs the
   plan will reuse. Also scan the Intake Index for prior work on the same case.
2. **Match vocabulary to the case.** Choose motifs from the consolidated inventories that
   fit the episode's visual vocabulary (ledgers/receipts for financial cases, maps/links
   for disappearances, forensic records for investigations — Channel Bible §10).
3. **Vary the surfaces.** Use the paper-stock variety recorded in the memory so beats do
   not repeat one flat shade; alternate cream / bleached newsprint / aged tan / manila.
4. **Cite every beat.** Each visual beat cites its source: an existing IMG ID (reuse or
   adapt) or `NEW` (fresh prompt, to be decoded and registered when produced).
5. **Close the loop.** Every newly generated or received asset is decoded and registered
   through the intake procedure above before the episode archives (workflow step 12), so
   the next episode inherits what worked.

---

## Honesty and integrity rules

- Never claim an image was decoded when it was not viewed.
- Never merge unverified motifs into consolidated memory; consolidated memory contains only
  observations from `VERIFIED-VISUAL` records.
- Keep decode history append-only where possible; corrections to a record are dated and
  preserved, not silently rewritten (mirrors `templates/CORRECTIONS_LOG.md` discipline).
- Duplicate hashes resolve to the existing record — do not create parallel memories of the
  same image under different IDs.
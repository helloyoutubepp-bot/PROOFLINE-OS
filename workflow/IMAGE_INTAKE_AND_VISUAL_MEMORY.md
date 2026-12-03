# Image Intake, Decode, and Visual Memory Protocol

**Scope:** applies whenever an image is passed to the system — at any production stage, on any platform (Arena, Claude, ChatGPT), for any purpose (style references, generated assets, evidence scans, thumbnails, test probes). This is how Proofline turns passed images into persistent visual memory and then uses that memory when designing episode visual beats.

**Purpose images:** editorial VOX-style paper-collage cutouts are the primary reference material, but every image received is decoded regardless of type or origin.

**The visual memory is ONE file:** `memory/visual/VISUAL_MEMORY.md`. Every decode is a section appended to it; the consolidated sections above the records aggregate what the sections teach. There are no per-image files and no fingerprint files.

---

## The core rules

1. **Decode every image.** No passed image is silently ignored, summarized in one line, or skipped because it "looks similar." Each receives an IMG ID: `IMG-YYYYMMDD-NNN`.
2. **Decoding is layered and exhaustive.** Each decode has a deterministic Layer A (hash, format, dimensions, palette, signal detection) and semantic Layers B–G (surface & texture, depth planes, exhaustive element inventory, color plates, composition & typography, evidence treatment), formatted per `templates/IMAGE_DECODE.md`. The decode describes everything visible — no summary, no skipped elements.
3. **Memory is saved in the same session.** The new section is appended to `memory/visual/VISUAL_MEMORY.md`, the Intake Index row is added, and the consolidated sections are updated. If repository write access is not authorized, deliver the complete updated file (or patch) to the user and say so plainly — never claim a save that did not occur.
4. **Memory is used.** Before designing visual beats (workflow steps 6–7), read `memory/visual/VISUAL_MEMORY.md` and every cited section; each visual beat cites an existing IMG ID or is marked `NEW`.
5. **Decode only what is observed.** Records describe what is actually visible. If an image cannot be viewed (no multimodal access, corrupt file), the section is marked `UNVERIFIED-VISUAL` with Layer A only and B–G explicitly empty. Never fabricate decode content.
6. **One image, one record.** An image whose SHA-256 already exists in the memory reuses its existing section; corrections to a section are dated notes, not silent rewrites.
7. **Signal flags are a heuristic aid.** The tool's hot-red/mustard flags catch the approved accent families but can miss muted or dark variants; Layer E of the semantic decode is authoritative and records every observed accent, including deviations.
8. **Evidence protection carries over.** Anything that reads as authentic evidence is flagged in Layer G and inherits the Channel Bible's evidence-preservation rules for animation and adaptation.
9. **Reference-only storage.** Original image binaries are not committed. The memory references originals by path + SHA-256; originals live in the user's library, drive, or platform upload.

---

## Intake procedure (per image)

1. **Register.** Assign the IMG ID and record provenance: source filename, where the original lives, origin class, rights/disclosure class.
2. **Layer A — deterministic facts.**
   - **Where code execution is available** (Arena session, Claude Code, ChatGPT with code interpreter and the file reachable): run

     ```bash
     python3 tools/decode_images.py path/to/image.png [more images...]
     ```

     The tool prints SHA-256, container format, dimensions, aspect ratio, and (with optional Pillow — `pip install Pillow`) the dominant palette plus hot-red/mustard signal detection. It **writes nothing**; it also checks the memory file and flags any image whose hash already has a section. Copy the printed facts into the new section's Layer A.
   - **Where code execution is not available** (plain Claude or ChatGPT chat): record Layer A from what is directly knowable (filename, user-stated origin, visible dimensions if any) and mark uncomputed fields `UNVERIFIED — no file access`. Dedupe then relies on filename + visual comparison; say so in the section.
3. **Layers B–G — semantic decode.** View the image directly and complete every semantic layer from `templates/IMAGE_DECODE.md`, describing everything visible: each depth plane, every element, every tone, every texture.
4. **Append the section** to `memory/visual/VISUAL_MEMORY.md` under "Image Decode Records", and add the Intake Index row (16-hex hash prefix only).
5. **Update consolidated sections** in the same file: merge reusable motifs (with IMG-ID provenance), append a Palette Evolution row if the palette shifts, and note accepted/rejected directions if relevant.
6. **Link to production artifacts.** When the image (or a derivative) is used in an episode, reference the IMG ID in the asset ledger's *Visual Memory Ref* column and in storyboard/beat notes.
7. **Batch rule.** When several images are passed at once, process all of them in the same session and report the IMG ID assigned to each. Partial intake must be stated explicitly.

---

## Using visual memory when designing an episode's visual beats

The visual memory is the **inspiration and ideation bank** for beat design — not just a citation list.

1. **Read before designing.** At workflow steps 6–7 (storyboard and image prompts), read `memory/visual/VISUAL_MEMORY.md` in full — index, consolidated sections, and every cited section. Also scan the Intake Index for prior work on the same case.
2. **Ideate from the memory.** Treat the consolidated sections and decode records as an inspiration bank: mine motif combinations, depth-plane structures, texture pairings, color-plate moves, and the beat-mapping / ideation hooks inside each section to generate candidate beat ideas for this case. Select and adapt the strongest; never copy an image literally.
3. **Match vocabulary to the case.** Choose motifs from the consolidated inventories that fit the episode's visual vocabulary (ledgers/receipts for financial cases, maps/links for disappearances, forensic records for investigations — Channel Bible §10).
4. **Vary the surfaces.** Use the paper-stock variety recorded in the memory so beats do not repeat one flat shade; alternate cream / bleached newsprint / aged tan / manila.
5. **Cite every beat.** Each visual beat cites its source: an existing IMG ID (reuse or adapt) or `NEW` (fresh prompt, to be decoded and appended when produced).
6. **Close the loop.** Every newly generated or received asset is decoded and appended through the intake procedure above before the episode archives (workflow step 12), so the next episode inherits what worked.

---

## Honesty and integrity rules

- Never claim an image was decoded when it was not viewed.
- Never merge unverified motifs into the consolidated sections; they contain only observations from `VERIFIED-VISUAL` sections.
- Keep decode history append-only; corrections are dated and preserved.
- Duplicate hashes resolve to the existing section — do not create parallel memories of the same image under different IDs.
- If the memory file cannot be read or written in the current session, say so plainly and provide the section text for the user to add.
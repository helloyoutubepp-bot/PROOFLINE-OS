# Image Intake, Decode, and Visual Memory Protocol

**Scope:** applies on Arena, Claude, and ChatGPT when the user explicitly authorizes an image decode for persistent visual memory. Image uploads alone do not authorize decoding or memory intake.

**Purpose:** user-selected still-image references — especially editorial VOX-style paper-collage cutouts — build cumulative creative intelligence, not merely an inspiration folder. The system learns visual techniques, storytelling methods, composition recipes, and visual quality checks. It extracts generalizable principles rather than copying references. It does not analyze animation, motion, transitions, timing, or camera behavior; the established animation system remains separate and unchanged. See `workflow/VISUAL_INTELLIGENCE_LEARNING.md` for the full learning and synthesis procedure.

**The visual memory is ONE file:** `memory/visual/VISUAL_MEMORY.md`. Every decode is a section appended to it; the consolidated sections above the records aggregate what the sections teach. There are no per-image files and no fingerprint files.

---

## The authorization gate

**Persistent decoding is opt-in.** An image being uploaded, attached, generated, discussed, edited, or used as evidence does not by itself authorize a decode, an IMG ID, or a Visual Memory update.

Authorization is granted only when the user:
- Uses `/decode` for the image(s) supplied with that request.
- Uses `/decode batch` to decode all images supplied with that request. The batch also performs cross-reference learning from verified images.
- Uses `/decode & learn` to decode all supplied images individually and perform full cross-reference learning.
- Clearly says in natural language to decode the image and add its visual analysis to Proofline's Visual Memory (for example, "Decode this reference and save its design language to Visual Memory").

If the user only asks what an image shows, requests feedback, asks for temporary visual analysis, supplies evidence, requests image editing, or uses an image in another task, handle that task normally. Do not create an IMG ID, append a decode record, or update persistent Visual Memory. Temporary task-specific observations may be used to answer the current request but must not be retained as a decode record.

If authorization is ambiguous, do not decode or save. Ask one concise clarification only if persistent intake is necessary to proceed.

## The core rules

1. **Decode only with explicit authorization.** Never infer permission from an upload or from an image's apparent usefulness. `/decode` applies to the image(s) supplied with that request; `/decode batch` applies to all images supplied with that request.
2. **Decoding is layered and exhaustive.** Each authorized still-image decode has deterministic Layer A and semantic Layers B–J in `templates/IMAGE_DECODE.md`, including storytelling analysis, reusable techniques, and visual quality checks. Separate observation from interpretation. Describe the visible design system in detail — no summary or skipped visual elements.
3. **Learn beyond inspiration.** Extract visual techniques, narrative functions, attention hierarchy, information design, visual metaphors, composition recipes, and quality checks. For batches, compare verified images for recurring patterns, meaningful differences, unique techniques, contradictions, and useful combinations. Explain use cases and limitations; never copy references literally.
4. **Memory is saved only after authorization.** Append each individual image record, update the intake index, and merge verified observations with IMG-ID provenance. For `/decode batch` and `/decode & learn`, append a cross-reference synthesis record after the individual records. If repository write access is unavailable, provide the complete patch and say plainly that it was not saved.
5. **Maintain four libraries.** Visual Techniques, Storytelling Techniques, Composition Recipes, and Visual Quality Benchmarks. Every item cites source IMG IDs, distinguishes observation from interpretation, states use cases and limitations, and carries LEARNED-CANDIDATE, USER-APPROVED, or REJECTED status. Candidate knowledge cannot override the Channel Bible; promotion requires explicit user approval.
6. **Use memory throughout visual production.** Before storyboard design, image-prompt creation, and visual QA, read the canonical memory and relevant cited records. Adapt techniques and recipes rather than copying; cite IMG IDs and technique/recipe IDs, or NEW for original work.
6. **Decode only what is observed.** If an authorized image cannot be viewed (no multimodal access, corrupt file), mark its record `UNVERIFIED-VISUAL` with Layer A only and B–G explicitly empty. Never fabricate decode content.
7. **One image, one record.** An image whose SHA-256 already exists in the memory reuses its existing section; corrections to a section are dated notes, not silent rewrites.
8. **Signal flags are a heuristic aid.** The tool's hot-red/mustard flags catch the approved accent families but can miss muted or dark variants; Layer E of the semantic decode is authoritative and records every observed accent, including deviations.
9. **Evidence protection carries over.** Anything that reads as authentic evidence is flagged in Layer G and inherits the Channel Bible's evidence-preservation rules for animation and adaptation.
10. **Reference-only storage.** Original image binaries are not committed. The memory references originals by path + SHA-256; originals live in the user's library, drive, or platform upload.
---

## Intake procedure (per image)

1. **Check authorization first.** Confirm that the user used `/decode`, `/decode batch`, or clearly requested a persistent decode in natural language. If not, stop the intake procedure: do not assign an IMG ID and do not update Visual Memory. Use the image only for the current task.
2. **Register.** For an authorized image, assign the IMG ID and record provenance: source filename, where the original lives, origin class, rights/disclosure class.
3. **Layer A — deterministic facts.**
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
7. **Batch rule.** Process multiple images only when covered by the user's authorization (`/decode batch`, or a clear request to decode all supplied references). Report the IMG ID assigned to each. Partial intake must be stated explicitly. Never treat an ordinary multi-image upload as batch authorization.

---

## Using visual memory when designing an episode's visual beats

The visual memory is the **inspiration and ideation bank** for beat design — not just a citation list.

1. **Read before designing.** At workflow steps 6–7 (storyboard and image prompts), read `memory/visual/VISUAL_MEMORY.md` in full — index, consolidated sections, and every cited section. Also scan the Intake Index for prior work on the same case.
2. **Ideate from the memory.** Treat the consolidated sections and decode records as an inspiration bank: mine motif combinations, depth-plane structures, texture pairings, color-plate moves, and the beat-mapping / ideation hooks inside each section to generate candidate beat ideas for this case. Select and adapt the strongest; never copy an image literally.
3. **Match vocabulary to the case.** Choose motifs from the consolidated inventories that fit the episode's visual vocabulary (ledgers/receipts for financial cases, maps/links for disappearances, forensic records for investigations — Channel Bible §10).
4. **Vary the surfaces.** Use the paper-stock variety recorded in the memory so beats do not repeat one flat shade; alternate cream / bleached newsprint / aged tan / manila.
5. **Cite every beat.** Each visual beat cites an existing IMG ID when it draws inspiration from a stored reference, or `NEW` for an original direction. `NEW` does not authorize a future decode; any later intake still requires the user's explicit authorization.
6. **Close the loop selectively.** When the user explicitly authorizes a decode of a newly generated or received asset, append it through the intake procedure before the episode archives (workflow step 12). Do not automatically decode production assets. The next episode inherits only the visual knowledge the user chose to add.

---

## Honesty and integrity rules

- Never claim an image was decoded when it was not viewed.
- Never merge unverified motifs into the consolidated sections; they contain only observations from `VERIFIED-VISUAL` sections.
- Keep decode history append-only; corrections are dated and preserved.
- Duplicate hashes resolve to the existing section — do not create parallel memories of the same image under different IDs.
- If the memory file cannot be read or written in the current session, say so plainly and provide the section text for the user to add.
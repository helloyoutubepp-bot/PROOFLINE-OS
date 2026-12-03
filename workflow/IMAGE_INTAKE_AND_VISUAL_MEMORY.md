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
- Clearly asks in natural language to decode the supplied reference(s), learn reusable visual/storytelling knowledge, and save it to Proofline Visual Memory (for example, "Decode these references, learn their visual techniques, and save the knowledge to Visual Memory").

If the user only asks what an image shows, requests feedback, asks for temporary visual analysis, supplies evidence, requests image editing, or uses an image in another task, handle that task normally. Do not create an IMG ID, append a decode record, or update persistent Visual Memory. Temporary task-specific observations may be used to answer the current request but must not be retained as a decode record.

If authorization is ambiguous, do not decode or save. Ask one concise clarification only if persistent intake is necessary to proceed.

## The core rules

1. **Decode only with explicit authorization.** Never infer permission from an upload. `/decode` applies only to images covered by that request; `/decode batch` and `/decode & learn` cover the supplied reference set.
2. **Decode exhaustively.** Each authorized still-image decode uses deterministic Layer A and semantic Layers B–J in `templates/IMAGE_DECODE.md`. Describe what is visible; separate observation from interpretation.
3. **Learn beyond inspiration.** Extract visual techniques, narrative functions, attention hierarchy, information design, visual metaphors, composition recipes, and quality checks. Batch synthesis compares verified images for recurring patterns, differences, unique techniques, contradictions, and useful combinations.
4. **Save only after authorization.** Append each individual image record and update the index. For batch commands, append a cross-reference synthesis record after the individual records. If repository write access is unavailable, provide the complete patch and say plainly that it was not saved.
5. **Maintain four libraries.** Visual Techniques, Storytelling Techniques, Composition Recipes, and Visual Quality Benchmarks. Each item cites source IMG IDs, separates observations from interpretations, states use cases and limitations, and carries LEARNED-CANDIDATE, USER-APPROVED, or REJECTED status. Candidates cannot override the Channel Bible; promotion requires explicit user approval.
6. **Use memory throughout visual production.** Before storyboard design, image-prompt creation, and visual QA, read the canonical memory and relevant records. Adapt rather than copy; cite IMG IDs and technique/recipe IDs, or NEW for original work.
7. **Be honest about visibility.** If an authorized image cannot be viewed, mark it `UNVERIFIED-VISUAL`; it cannot support visual-pattern synthesis. Never fabricate decode content.
8. **One image, one record.** An image whose SHA-256 already exists reuses its existing section; corrections are dated notes, not silent rewrites.
9. **Signal flags are heuristic aids.** Hot-red/mustard detection may miss variants; the visual decode is authoritative for what is actually visible.
10. **Protect evidence.** Anything that reads as authentic evidence is flagged in Layer G. Reference-derived style must never alter, fabricate, restyle, or misrepresent documentary evidence. A visual reference is not factual proof.
11. **No animation learning.** Do not extract or store animation, motion, transition, timing, or camera techniques. The existing animation system remains separate and unchanged.
12. **Reference-only storage.** Original image binaries are not committed. The memory references originals by path + SHA-256; originals remain in the user's library, drive, or platform upload.
---

## Intake procedure (per image)

1. **Check authorization first.** Confirm that the user used `/decode`, `/decode batch`, `/decode & learn`, or clearly requested persistent decoding and learning in natural language. If not, stop the intake procedure: do not assign an IMG ID and do not update Visual Memory. Use the image only for the current task.
2. **Register.** For an authorized image, assign the IMG ID and record provenance: source filename, where the original lives, origin class, rights/disclosure class.
3. **Layer A — deterministic facts.**
   - **Where code execution is available** (Arena session, Claude Code, ChatGPT with code interpreter and the file reachable): run

     ```bash
     python3 tools/decode_images.py path/to/image.png [more images...]
     ```

     The tool prints SHA-256, container format, dimensions, aspect ratio, and (with optional Pillow — `pip install Pillow`) the dominant palette plus hot-red/mustard signal detection. It **writes nothing**; it also checks the memory file and flags any image whose hash already has a section. Copy the printed facts into the new section's Layer A.
   - **Where code execution is not available** (plain Claude or ChatGPT chat): record Layer A from what is directly knowable (filename, user-stated origin, visible dimensions if any) and mark uncomputed fields `UNVERIFIED — no file access`. Dedupe then relies on filename + visual comparison; say so in the section.
3. **Layers B–J — semantic decode.** View the image directly and complete every semantic layer from `templates/IMAGE_DECODE.md`, describing visible details, storytelling/attention structure, reusable techniques, and quality checks.
4. **Append the section** to `memory/visual/VISUAL_MEMORY.md` under "Image Decode Records", and add the Intake Index row (16-hex hash prefix only).
5. **Update consolidated sections** in the same file: merge verified motifs, palette moves, visual/storytelling techniques, recipe ingredients, and quality observations with IMG-ID provenance. Keep candidate learning distinct from approved standards.
6. **Link to production artifacts.** When the image (or a derivative) is used in an episode, reference the IMG ID in the asset ledger's *Visual Memory Ref* column and in storyboard/beat notes.
7. **Batch rule.** Process multiple images only when explicitly authorized. Report each IMG ID and any partial intake. After each authorized image has its own record, synthesize only verified references. Never treat an ordinary multi-image upload as batch authorization.

---

## Using Visual Intelligence in production

Visual Memory is a creative knowledge base and evaluation aid, not merely an inspiration list and not an authority that can rewrite channel standards. Follow the full retrieval and evaluation procedure in `workflow/VISUAL_INTELLIGENCE_LEARNING.md`.

1. Read the canonical memory and relevant source records before storyboard design, image prompting, and visual QA.
2. Retrieve techniques and storytelling methods suited to the beat's purpose; retrieve recipes for useful spatial structures; consult quality benchmarks when evaluating generated images.
3. Adapt and combine general principles; never reproduce a reference's distinctive composition, text, subject, or protected expression as a shortcut.
4. Treat recipes as modular blueprints with purpose, plane roles, hierarchy, negative space, text zones, materials, variable slots, beat contexts, constraints, and source IMG IDs.
5. Label narrative function and audience-effect notes as interpretations, not facts about creator intent or actual audience response.
6. Apply mandatory Proofline standards first; use reference-derived candidate benchmarks only as supplementary checks.
7. Cite IMG IDs and relevant technique/recipe IDs in visual planning and prompts; use NEW for original work.
8. This system learns still-image visual/storytelling knowledge only. It does not learn or change animation, motion, transitions, timing, or camera rules.

---

## Honesty and integrity rules

- Never claim an image was decoded when it was not viewed.
- Never merge unverified motifs into the consolidated sections; they contain only observations from `VERIFIED-VISUAL` sections.
- Keep decode history append-only; corrections are dated and preserved.
- Duplicate hashes resolve to the existing section — do not create parallel memories of the same image under different IDs.
- If the memory file cannot be read or written in the current session, say so plainly and provide the section text for the user to add.
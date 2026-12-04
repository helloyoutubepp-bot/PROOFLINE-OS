# ANIMATION PROMPTS — EP-002

**Status:** NOT STARTED — CASE SELECTED, NOT GREENLIT; NO ANIMATION AUTHORIZED

The established animation system remains unchanged.

# ANIMATION PROMPTS — Episode Template

Copy into the episode's animation/ANIMATION_PROMPTS.md. Every clip block must be complete and ready to paste with its explicitly listed source inputs.

## Document control
- Episode / ID: [EPISODE]
- Source visual prompt document/version: [PATH/VERSION]
- Status: [DRAFT / REVIEWED / APPROVED]
- Animation tool/model: [EXACT TOOL/MODEL or NOT SPECIFIED]
- Default duration: 10 seconds unless an editorially justified exception is recorded
- Generated audio: documentary ASMR only; no narration, dialogue, or music

## Mandatory rules
1. Create a block for every planned generated clip. Identify exact source Visual IDs, Asset IDs, filenames, and input order. Never assume the tool can see a previous chat attachment.
2. Each prompt stands alone and specifies duration, source inputs, opening state, visible layer inventory, back-to-front order, timing, allowed motion, camera, final hold, audio, and evidence-preservation rules.
3. Put the actual instruction in a READY-TO-PASTE ANIMATION PROMPT block.
4. Single-image default: exactly 10 seconds; approximately 0–7 seconds sequential layer assembly and 7–10 seconds completed-composition hold. Reveal major elements individually. Once placed, each remains anchored to original position, scale, rotation, perspective, and layout.
5. Multi-image default: one continuous 10-second clip using two or more supplied images. Preserve each composition; specify source order and restrained paper wipes, matching shapes, directional transitions, or carefully controlled camera movement.
6. Record the reason, duration, and timing map for any deviation from 10 seconds.
7. Preserve all source details exactly: document text, dates, faces, figures, logos, map labels, evidence marks, positions, proportions, and layout. Do not invent, remove, rewrite, beautify, or rearrange evidence.
8. Single-image camera is static by default. After assembly allow only extremely subtle secondary motion; no drift, floating, repositioning, geometry-changing parallax, or dramatic camera movement.
9. Restrict entries to restrained paper slide/drop, mask reveal, soft fade, gentle scale 95–100%, small unfold, controlled wipe, or slight rotation under 2 degrees where appropriate.
10. Generated audio is documentary ASMR only: paper placement, page movement, soft rustling, pencil scratches, subtle mechanical clicks, gentle transition sounds. No narration, dialogue, or music; add TTS and soundtrack separately.
11. Never infer missing content, complete obscured evidence, invent hidden layers from a flattened image, or create continuity not present in supplied assets.
12. If the tool cannot guarantee fidelity, animate non-evidentiary collage layers only or use a non-generative editor/compositor. Mark uncertainty; never call fidelity verified before reviewing output.
13. Do not decode source/generated images into Visual Memory without explicit user authorization.

## Clip inventory
| Clip ID | Type | Source Visual ID(s) | Source Asset ID(s) | Duration | Purpose/transition | Status |
|---|---|---|---|---|---|---|
| ANIM-001 | [SINGLE/MULTI] | [VIS IDs] | [ASSET IDs] | [10s default] | [Purpose] | [DRAFT] |

## Ready-to-paste clip blocks
Duplicate this complete block for every clip.

---

### ANIM-[NNN] — [Title]
**Clip setup**
- Type: [SINGLE-IMAGE / MULTI-IMAGE]
- Duration: [10 seconds by default; explain exception]
- Tool/model: [Exact tool/model or MODEL-AGNOSTIC]
- Source Visual ID(s): [IDs]
- Source Asset ID(s): [IDs]
- Required supplied inputs and order: [Filename/image list]
- Script beat link: [IDs; narration is added separately]

**Source composition lock**
- Source A: [Visible composition and protected elements]
- Source B, if applicable: [Visible composition and protected elements]
- Evidence-critical details: [Exact text, dates, faces, figures, logos, marks, map labels, layout, positions]
- Initial state: [What is visible at frame one; do not invent unseen layers]

**Visible layer inventory and assembly order**
Only list layers genuinely visible/separable in supplied sources. If a flattened image cannot be faithfully separated, use a single-plane mask/reveal; do not invent hidden content.

| Order | Layer/element | Source location and geometry | Entry action | Timing | Locked after reveal |
|---|---|---|---|---|---|
| 1 | [Base/background] | [Position, scale, angle] | [Reveal] | [0.0–x.xs] | YES |
| 2 | [Next visible layer] | [Position, scale, angle] | [Action] | [x.x–x.xs] | YES |
| 3 | [Next visible layer] | [Position, scale, angle] | [Action] | [x.x–x.xs] | YES |

**Motion and camera**
- Entry motion: [Approved restrained movement]
- Anchor rule: Every revealed element retains original position, scale, rotation, perspective, and layout.
- Camera: [STATIC by default for single-image; purposeful restrained movement for multi-image]
- Hold motion: [Extremely subtle; no geometry/evidence changes]
- Prohibited: [Drift, floating, substitution, morphing, text changes, invented details, dramatic zoom, unapproved parallax]

**Timing map**
- 0.0–approximately 7.0s: [Sequential individual reveals; no simultaneous major reveals]
- Approximately 7.0–10.0s: [Completed composition hold; subtle secondary motion only]
- Multi-image transition: [Source order, transition type, interval, continuity rules, if applicable]

**READY-TO-PASTE ANIMATION PROMPT**
~~~text
[One complete prompt for the named animation tool. State supplied source images, clip duration, source order, visible source layers, sequential reveal order/timing, allowed paper-style motion, camera behavior, final hold, and strict preservation of original composition and every evidence detail. Forbid new/altered/removed objects, text, dates, faces, figures, logos, or evidence. Single-image: static camera and anchored elements. Multi-image: restrained transitions and preserve each composition. Require documentary ASMR only, no narration, dialogue, or music. Make it standalone and model-agnostic if needed.]
~~~

**Generated clip audio**
- Permitted documentary ASMR: [Specific subtle sounds or SILENT]
- Explicit exclusions: no narration, dialogue, music, or misleading effects
- Post-production: TTS narration, music, final soundtrack added separately

**Editor handoff and verification**
- Evidence comparison required: [Compare output against each source]
- Fidelity risks/limitations: [Known issues]
- Required correction/fallback: [Reject altered evidence; use safer compositing/editing]
- Acceptance criteria: [Composition and evidence unchanged; motion restrained; audio compliant]

**Prompt QA**
- [ ] Every source input is identified and will be supplied.
- [ ] Clip type and duration are explicit.
- [ ] Layer inventory is based only on visible source content.
- [ ] Reveal order and timing are explicit.
- [ ] Elements remain anchored after reveal.
- [ ] Camera follows single-/multi-image rules.
- [ ] Final hold is specified.
- [ ] Evidence-preservation constraints are explicit and testable.
- [ ] No evidence is invented, altered, removed, or rearranged.
- [ ] Generated audio is ASMR only; narration/music are separate.
- [ ] Prompt is independently pasteable.
- [ ] Fidelity risks and fallback are recorded.

---

## Episode-level final checks
- [ ] Every planned generated clip has a block and source-asset mapping.
- [ ] Every block runs with only its text and listed source inputs.
- [ ] Single-image clips use 10 seconds unless a justified exception is recorded.
- [ ] Multi-image clips specify source order and transition.
- [ ] No hidden layers/unseen content are invented.
- [ ] Output is compared against source images after generation.
- [ ] Clips with altered evidence are rejected.
- [ ] Generated audio contains no narration, dialogue, or music.
- [ ] TTS narration and soundtrack remain separate post-production tracks.

Handoff: Link accepted clips and source assets in the asset ledger. Record duration, tool/model, output path, review status, and fidelity limitations.

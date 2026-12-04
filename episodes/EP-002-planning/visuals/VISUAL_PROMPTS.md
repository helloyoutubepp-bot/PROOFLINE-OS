# VISUAL PROMPTS — EP-002

**Status:** NOT STARTED — CASE SELECTED, NOT GREENLIT; NO STORYBOARD AUTHORIZED

# VISUAL PROMPTS — Episode Template

Copy into the episode's visuals/VISUAL_PROMPTS.md. Every block must be independently executable and ready to paste; do not leave essential instructions only in the storyboard or another file.

## Document control
- Episode / ID: [EPISODE]
- Script version: [VERSION / DATE]
- Status: [DRAFT / REVIEWED / APPROVED]
- Image tool/model: [EXACT TOOL/MODEL or NOT SPECIFIED]
- Canvas: 16:9 landscape by default

## Mandatory rules
1. Create a block for every storyboard Visual ID. Default coverage is one visual per narration sentence. Explain merges, splits, intentional holds, and exceptions in the coverage map.
2. Each prompt stands alone. Include subject, action/state, setting, framing, composition, hierarchy, depth planes, materials, lighting, palette, typography/text, aspect ratio, and constraints. Never rely on “same as above,” prior prompts, hidden chat context, or another file.
3. Put the actual prompt in a READY-TO-PASTE IMAGE PROMPT block.
4. Include a separate negative prompt where supported; otherwise integrate exclusions into the main prompt and say so.
5. Specify exact on-image wording, spelling, capitalization, punctuation, and placement. If reliable text rendering is uncertain, request a text-free plate/reserved area and specify exact post-production overlay text. Never approximate factual text.
6. Identify source images/documents/evidence by Asset ID and provenance. Never recreate authentic evidence as if genuine.
7. Classify each visual: AUTHENTIC SOURCE ASSET, GENERATED ILLUSTRATION, RECONSTRUCTION, DIAGRAM, or MIXED. Specify disclosure/source-label wording and placement.
8. Cite the exact Visual Memory IMG ID when a stored decode informed the design, or NEW for an original direction. Uploading an image does not authorize persistent decoding.
9. Apply Proofline's editorial VOX-style paper-collage identity, adapted to the story. Use paper stock, halftone, cutouts, grain, layers, and signal colors purposefully.
10. Use handwritten annotations only when they clarify the beat. Follow `workflow/HANDWRITTEN_ANNOTATIONS.md`; specify each mark's purpose, target, type, placement, material, exact wording, editorial/source distinction, and protected evidence areas. Keep overlays non-destructive where fidelity requires it.
10. Never invent names, dates, numbers, document text, logos, seals, evidence details, or source marks. Flag missing factual inputs.

## Narration-to-visual coverage map
| Visual ID | Script section/sentence ID | Exact narration excerpt | Asset ID(s) | Visual Memory Ref | Classification | Status |
|---|---|---|---|---|---|---|
| VIS-001 | [ID] | [Exact excerpt] | [IDs/NONE] | [IMG ID/NEW] | [TYPE] | [DRAFT] |

## Visual prompt blocks
Duplicate this complete block for every Visual ID.

---

### VIS-[NNN] — [Title]
**Narration link**
- Script section/sentence ID: [ID]
- Exact narration excerpt: “[Exact approved-script words]”
- Beat coverage: [One sentence / merged / split / intentional hold]
- Sequence/timing: [Position or duration]

**Editorial intent**
- Audience understanding/effect: [Purpose]
- Core visual idea: [One sentence]
- Evidence object/metaphor: [Specific object, record, map, diagram, metaphor]
- Visual Memory reference: [IMG ID or NEW; explain principle adapted]

**Asset integrity and disclosure**
- Asset IDs and provenance: [IDs, source URLs/locations, or NONE]
- Classification: [AUTHENTIC SOURCE ASSET / GENERATED ILLUSTRATION / RECONSTRUCTION / DIAGRAM / MIXED]
- Required source label/disclosure: [Exact wording and placement]
- Protected details: [Text, dates, names, faces, figures, layout, marks that must not change]

**Handwritten annotation specification (if used; otherwise NONE)**
- Purpose and target detail: [Exact beat-specific reason and target]
- Mark types and placement: [Arrow/circle/highlight/underline/note/connector/label; position, direction, scale]
- Material and stroke character: [Fine graphite/ink/translucent marker; line weight and texture]
- Exact handwritten wording: [Exact text or NONE]
- Editorial overlay or authentic source content: [Explicit classification]
- Protected evidence / untouched source plate: [Details]
- Separate overlay/compositing required: [Yes/No and method]

**Composition specification**
- Canvas/aspect ratio: [16:9 default or justified exception]
- Shot/framing/viewpoint: [Wide, medium, close-up, overhead, map view, etc.]
- Primary subject and placement: [Position, scale, orientation]
- Visual hierarchy: [Primary → secondary → tertiary]
- Background plane: [Surface, paper stock, map/newsprint, texture]
- Middle plane: [Objects, cutouts, documents, connectors]
- Foreground plane: [Hero object, labels, pins, tape, shadows]
- Layer order/overlaps: [Back-to-front]
- Typography and exact text: [Exact wording, hierarchy, placement, or NO RENDERED TEXT]
- Palette: [Archival tones and purposeful signal colors]
- Lighting/print treatment: [Documentary lighting, shadows, halftone, grain, fibers, cut edges]
- Negative space/safe areas: [Clear areas]

**READY-TO-PASTE IMAGE PROMPT**
~~~text
[One complete prompt to paste into the named image tool without consulting another file. Include subject, setting, full composition, paper-collage direction, materials, palette, exact text handling, aspect ratio, source-asset treatment, evidence locks, and disclosure treatment. Make it model-agnostic if no tool is specified.]
~~~

**NEGATIVE PROMPT / AVOID**
~~~text
[Beat-specific exclusions: fabricated evidence, altered text/numbers/dates/faces, invented logos/seals, extra objects, illegible typography, clutter, fake records, watermarks, incorrect geography, UI artifacts, etc. If unsupported by the tool, integrate these in the main prompt.]
~~~

**Editor overlay / finishing**
- Exact post-production text and position: [Text or NONE]
- Source label/disclosure: [Exact wording and position]
- Crop/safe-area notes: [Details]
- Evidence verification after generation: [Compare against source]
- Acceptance criteria: [Observable pass conditions]

**Prompt QA**
- [ ] Exact narration excerpt matches approved script.
- [ ] Every material visual element has an editorial purpose.
- [ ] Prompt is complete and independently pasteable.
- [ ] Exact factual text is verified or reserved for post-production.
- [ ] Authentic evidence is supplied unchanged, not fabricated.
- [ ] Classification and disclosure are explicit.
- [ ] Proofline identity is present without decorative clutter.
- [ ] Handwritten annotations, if present, have a clear purpose and do not obscure or misrepresent evidence.
- [ ] Aspect ratio and composition are specified.
- [ ] Negative constraints are beat-specific.
- [ ] Asset IDs and Visual Memory references are accurate.

---

## Episode-level final checks
- [ ] Every narration sentence/beat is mapped or a justified exception is recorded.
- [ ] Every storyboard Visual ID has a corresponding prompt block.
- [ ] No prompt depends on another prompt, hidden chat context, or unprovided reference.
- [ ] Source assets have ledger entries and rights/usage status.
- [ ] Authentic evidence is checked for fidelity.
- [ ] Generated/illustrative/reconstructed content is classified and disclosed.
- [ ] The document is ready to paste without rewriting or searching elsewhere.

Handoff: Record prompt status and tool/model. Link generated outputs to Visual IDs and Asset IDs in the asset ledger. Do not automatically decode generated outputs; the Visual Memory authorization gate still applies.

# Proofline Visual Intelligence Learning System

**Purpose:** turn explicitly authorized still-image references into cumulative, searchable creative knowledge. This extends Visual Memory beyond inspiration into reusable visual techniques, storytelling techniques, composition recipes, and visual quality benchmarks.

**Scope boundary:** this system analyzes still images only. It does not inspect, infer, store, recommend, or evaluate animation, motion, transitions, timing, or camera behavior. The Made by AI Playbook animation system and its existing production workflow remain separate and unchanged.

## 1. Authorization and commands

Persistent intake remains opt-in. An upload, attachment, ordinary image question, evidence review, generated asset, or thumbnail critique is not permission to decode or save.

- `/decode`: decode only the supplied image(s) covered by the request and update the authorized visual memory.
- `/decode batch`: decode every supplied reference individually, then synthesize cross-reference learning from the verified images.
- `/decode & learn`: same authorized batch intake plus the full learning synthesis described below.
- A clear natural-language instruction to decode the supplied reference(s), learn reusable visual/storytelling knowledge, and save it to Proofline Visual Memory is also authorization.

These are Proofline prompt conventions, not claims of native slash-command support in every platform. Never include images from earlier turns or other sources unless the user's authorization clearly covers them.

## 2. Decode each image before comparing the set

For every authorized image:
1. Assign or reuse its IMG ID using the existing SHA-256 duplicate rule.
2. Complete Layer A and Layers B–J in `templates/IMAGE_DECODE.md`.
3. Record all visible elements and exact legible text. Mark unviewable content UNVERIFIED-VISUAL; do not fabricate.
4. Separate direct observations from interpretations about storytelling function or audience effect.
5. Flag whether the image is a visual reference, authentic source/evidence asset, generated illustration, reconstruction, or mixed. A reference image is not factual proof for an episode.
6. Append its individual record and update the intake index in `memory/visual/VISUAL_MEMORY.md`.

Do not skip an authorized image because it appears repetitive. Repetition is itself useful data for later comparison.

## 3. Cross-reference learning

After individual records are complete, compare only images that were actually viewed and marked VERIFIED-VISUAL. Report how many images were supplied, decoded, unviewable, and included in synthesis.

Identify:

- **Recurring patterns:** repeated paper stocks, cutout treatments, typography, palettes, composition structures, annotation devices, hierarchy, or information-design choices. Call something recurring only when multiple independent IMG records support it.
- **Meaningful differences:** alternative ways to solve the same visual problem, and the conditions under which each works.
- **Unique techniques:** valuable one-off methods. Do not mislabel a unique example as a recurring pattern.
- **Contradictions:** references that use opposing approaches. Preserve the alternatives and explain which story contexts may suit each; do not force false consensus.
- **Useful combinations:** compatible techniques that could be combined without copying any reference literally.
- **Storytelling methods:** how the still image appears to reveal, conceal, contextualize, compare, explain, humanize, or summarize information. Label intent and audience-effect claims as interpretations, not facts.
- **Composition recipes:** reusable modular structures distilled from multiple references or a clearly labeled single-source technique.
- **Visual QC benchmarks:** checks that can help assess hierarchy, legibility, composition, paper/print coherence, story relevance, and evidence integrity.

A batch synthesis must not claim a pattern from one reference alone. Single-source ideas may be stored as unique candidate techniques with explicit provenance.

## 4. Four searchable knowledge libraries

Maintain these shelves inside the one canonical file, `memory/visual/VISUAL_MEMORY.md`:

Annotation devices (arrows, circles, highlights, handwritten notes, connectors, underlines, labels) may be learned as techniques with source IMG-ID provenance. Keep reference-derived candidates subordinate to the approved handwritten annotation rules in `workflow/HANDWRITTEN_ANNOTATIONS.md`.

Annotation devices (arrows, circles, highlights, handwritten notes, connectors, underlines, labels) may be learned as techniques with source IMG-ID provenance. Keep reference-derived candidates subordinate to the approved handwritten annotation rules in `workflow/HANDWRITTEN_ANNOTATIONS.md`.

### A. Visual Techniques
Each item has a stable VT ID, name, visual principle, directly observed construction, suitable use cases, limitations, source IMG IDs, and learning status.

### B. Storytelling Techniques
Each item has a stable ST ID, narrative function, information/attention strategy, possible audience effect, suitable beat contexts, limitations, source IMG IDs, and an explicit label that interpretations are not verified creator intent or measured audience response.

### C. Composition Recipes
Each item has a stable CR ID, purpose, back-to-front plane roles, hero/supporting elements, hierarchy, negative-space and text zones, materials/palette guidance, variable slots, suitable beat types, constraints, and source IMG IDs. Recipes are modular starting structures, not fixed layouts or copies.

### D. Visual Quality Benchmarks
Each item has a stable VQ ID, criterion, observable pass/fail indicators, why it matters, source IMG IDs, and status. Keep mandatory Proofline standards separate from candidate benchmarks learned from references.

## 5. Learning status and authority

Every learned item has one status:

- **LEARNED-CANDIDATE:** extracted and traceable; may inform creative options but is not an approved channel rule.
- **USER-APPROVED:** the user explicitly approved this item for the approved Proofline visual standard.
- **REJECTED:** the user rejected it or it was found unsuitable; retain the record and reason so it is not casually reintroduced.

Reference learning never silently changes the Channel Bible, brand identity, factual standards, rights/disclosure requirements, or evidence-preservation rules. A candidate benchmark cannot override mandatory Proofline standards. Approval of the overall learning system does not automatically approve every individual learned technique as a permanent brand rule.

## 6. Composition recipe format

Use this structure for each recipe:

- Recipe ID and name
- Storytelling purpose / suitable narration beat
- Core visual principle
- Background, middle-ground, and foreground roles
- Hero element and supporting elements
- Reading path and hierarchy
- Negative-space and text zones
- Materials, paper stocks, textures, and palette options
- Variable slots that can change with the episode
- Source IMG IDs and technique IDs
- Constraints, risks, and when not to use it
- Learning status

## 7. Using learned knowledge in production

Before storyboard design, image-prompt creation, and visual QA:

1. Read the Visual Memory index and relevant consolidated shelves.
2. Retrieve techniques and storytelling methods suited to the narration's job.
3. Retrieve recipes for useful spatial structures and adapt their variable slots to the case.
4. Explain why a selected technique fits the story; combine or vary principles instead of copying the reference's distinctive composition, text, subject, or protected expression.
5. Cite IMG IDs and VT/ST/CR IDs in visual planning and prompts. Use NEW for an original direction.
6. Evaluate the result against mandatory Proofline standards first. Use reference-derived VQ benchmarks as supplementary checks only, respecting their learning status.
7. Keep authentic evidence exact and clearly distinguished from generated illustrations and reconstructions. Reference aesthetics must never alter what evidence appears to prove.

## 8. Cross-reference learning record

Append each synthesis to the bottom of `memory/visual/VISUAL_MEMORY.md` after its individual image records:

```markdown
## VL-YYYYMMDD-NNN — short-description

- Date:
- Authorization command:
- Supplied / decoded / unviewable / synthesized image counts:
- Included IMG IDs:
- Excluded IMG IDs and reasons:

### Recurring patterns
- Pattern, supporting IMG IDs, confidence, and suitable contexts:

### Differences and alternatives
- Approach A vs. B, source IDs, and when each may work:

### Unique techniques
- Technique, source ID, and why it remains a single-source candidate:

### Contradictions and cautions
- Conflicting observations, source IDs, and unresolved interpretation:

### Storytelling insights
- Narrative function and attention strategy; label interpretation and uncertainty:

### Composition recipes created or updated
- CR IDs and supporting IMG IDs:

### Visual techniques created or updated
- VT IDs and supporting IMG IDs:

### Storytelling techniques created or updated
- ST IDs and supporting IMG IDs:

### Visual quality benchmarks created or updated
- VQ IDs, observable checks, supporting IMG IDs, and candidate status:

### What must not become a rule
- One-off, context-specific, weakly supported, or rejected directions:

### Integrity check
- Confirm no animation/motion/transition/timing/camera analysis was performed.
- Confirm references were adapted as principles, not copied.
- Confirm candidate knowledge did not override approved Proofline standards.
```

## 9. Storage and integrity

- Keep all image records, indexes, consolidated shelves, and synthesis records in `memory/visual/VISUAL_MEMORY.md`. Do not create per-image memory files, side databases, or fingerprint folders.
- Original image binaries remain reference-only and are not committed. Record path and SHA-256 where available.
- Do not merge unverified images into learned visual patterns.
- Preserve append-only record history. Corrections are dated notes, not silent rewrites.
- Annotation observations remain still-image techniques only; do not infer animated drawing-on behavior.
- Annotation observations remain still-image techniques only; do not infer animated drawing-on behavior.
- This protocol never creates animation prompts or changes the existing animation system.

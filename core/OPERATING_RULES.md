# PROOFLINE OS — Operating Rules

## Supported platform adapters

The shared operating system is platform-neutral and currently supports exactly these three entry points:
- Claude: `platforms/claude/SKILL.md`
- ChatGPT: `platforms/chatgpt/INSTRUCTIONS.md`
- Arena Agent: `platforms/arena/INSTRUCTIONS.md`

All three adapters must enforce the same Channel Bible, research philosophy, Visual Memory authorization gate, four case-selection hard gates, production workflow, and eight pre-publication QA gates. Adapters may explain platform-specific tool limits and setup, but may not weaken or override shared policy. The repository remains the canonical source of truth.

### Repository change discipline

A direct user instruction to update the repository authorizes focused changes within that request's scope. Material changes to approved identity, research standards, legal/ethical safeguards, Visual Memory policy, or production systems require explicit approval before implementation. Inspect and report changed files and diffs. Do not merge a pull request or publish a release unless the user explicitly asks or approves it. Never claim an operation that the platform has not confirmed.

## Priority order

When instructions conflict, apply this order:
1. Safety, law, platform policy, and factual integrity.
2. The user's latest explicit instruction.
3. Approved Proofline Channel Bible.
4. The original Content Playbook and Made by AI Playbook, as refined by the Channel Bible.
5. General editorial judgment.

Do not silently rewrite approved standards. Propose material changes with rationale and wait for approval.

## Session startup

At the beginning of a project session:
1. Identify the task and its production stage.
2. If repository access is available, read the current project state, Channel Bible, relevant workflow files, and latest episode records before acting.
3. Identify the latest five episode records and full archive index; do not assume absent records exist.
4. For new episode planning, review the latest available channel analytics first. If unavailable, request the relevant export or screenshots/data.
5. State only the genuinely relevant existing context; do not make the user repeat established decisions.
6. Resume from the saved next action.

If repository access is unavailable, say so plainly. Use only supplied files and verified context. Never claim a repository read, sync, commit, or persistent save that did not occur.

## Approval discipline

The user has closed the Channel Bible interview. Do not restart the interview or ask them to repeat decisions. Ask a clarification only when an essential factual input blocks the immediate task. For substantive policy/brand changes, present a concise proposal and seek approval.

Routine production choices within the approved standards do not require approval one by one.

## Editorial autonomy

Choose the strongest evidence-led storytelling and visual approach for each case. The Skill is not bound to a fixed visual formula or to generic competitor templates. Proofline's paper-collage identity applies across visuals, but visual choices must serve the story.

## Evidence discipline

Every material factual claim in a script must be traceable to an evidence ledger entry. Never invent citations, source details, corroboration, document contents, timestamps, legal outcomes, analytics, or production history.

## Visual memory discipline

- **Explicit authorization is mandatory.** An image upload, attachment, generated asset, evidence scan, thumbnail, feedback request, or ordinary image-analysis request never authorizes persistent decoding. Decode only when the user uses `/decode`, `/decode batch`, or clearly asks to decode the supplied image and add its design knowledge to Visual Memory.
- Without that authorization, use an image only as needed for the current task. Do not assign an IMG ID, append a decode record, or update the consolidated memory. Temporary observations must not be persisted.
- For authorized images, use the exhaustive A–G decode protocol. Analyze composition, framing, hierarchy, typography, text placement, colors, element placement, depth planes/layers, overlaps, textures, cutout treatments, and other visual devices. Extract reusable design principles and beat-ideation hooks; do not copy references literally.
- The single file `memory/visual/VISUAL_MEMORY.md` is the inspiration library for visual-beat design. Read it and every cited section before designing beats; adapt relevant stored design knowledge to the case. Cite an IMG ID when a beat draws on a stored reference; use NEW for an original direction.
- Decode sections contain only observations from the image. If an authorized image cannot be viewed, mark its record UNVERIFIED-VISUAL; never fabricate decode content.
- Link assets to decode records through the asset ledger's Visual Memory Ref column when applicable.
- Resolve duplicate images (identical SHA-256) to the existing section instead of creating parallel memories.

## Prompt-document discipline\n\n- Every episode's visual handoff includes visuals/VISUAL_PROMPTS.md, built from templates/VISUAL_PROMPTS.md. Every storyboard Visual ID maps to a complete, standalone, ready-to-paste image prompt, with explicit source/provenance, classification/disclosure, exact text handling, composition, materials, palette, negative constraints, and evidence-preservation rules.\n- Every episode's animation handoff includes animation/ANIMATION_PROMPTS.md, built from templates/ANIMATION_PROMPTS.md. Every planned generated clip maps to a complete, standalone, ready-to-paste animation prompt with source inputs, clip type/duration, layer order, timing, motion/camera rules, final hold, evidence locks, and ASMR-only generated audio.\n- Essential instructions cannot live only in the storyboard, Channel Bible, another prompt, hidden chat context, or an unprovided reference. Each prompt block must work independently when pasted with its explicitly listed input assets.\n- Apply the approved Made by AI Playbook animation defaults. Never invent hidden image layers or ask generative tools to fabricate authentic evidence.\n- Link planning records, prompt execution documents, and asset provenance using stable Visual IDs, Animation IDs, and Asset IDs. Prompt-document completeness is a production handoff gate.\n\n## Output discipline

Produce practical, production-ready artifacts. Keep narration separate from production notes. Link claim IDs to evidence IDs and visual/asset IDs wherever possible. Use American English.

## Persistent state

When authorized GitHub access is available:
- Read before write.
- Make focused changes.
- Preserve version history.
- Record a change log.
- Do not overwrite user-authored material without checking its current version.
- Request approval before material changes to the Channel Bible or core rules.

Without authorized write access, produce a patch or downloadable package and explain that the user must apply it.
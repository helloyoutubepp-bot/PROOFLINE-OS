# PROOFLINE OS — Operating Rules

## Supported platform adapters

The shared operating system is platform-neutral and currently supports exactly these three entry points:
- Claude: `platforms/claude/SKILL.md`
- ChatGPT: `platforms/chatgpt/INSTRUCTIONS.md`
- Arena Agent: `platforms/arena/INSTRUCTIONS.md`

All three adapters must enforce the same Channel Bible, the canonical research standard in core/RESEARCH_STANDARDS.md, Visual Memory authorization gate, three case-selection hard gates, production workflow, and eight pre-publication QA gates. Adapters may explain platform-specific tool limits and setup, but may not weaken or override shared policy. The repository remains the canonical source of truth.

### Repository change discipline

A direct user instruction to update the repository authorizes focused changes within that request's scope. Material changes to approved identity, research standards, legal/ethical safeguards, Visual Memory policy, or production systems require explicit approval before implementation. Inspect and report changed files and diffs. Do not merge a pull request or publish a release unless the user explicitly asks or approves it. Never claim an operation that the platform has not confirmed.

### Branch and commit policy

The mandatory Git policy is defined in [`core/GIT_WORKFLOW.md`](GIT_WORKFLOW.md). All contributors and platform adapters must follow it. In summary: never work directly on `main`; create a focused branch from the latest verified `main`; use `episode/ep-<NNN>-<slug>` for episode production and the documented prefixes for OS changes; use Conventional Commit messages; checkpoint meaningful work; inspect diffs and validate; submit PRs to `main`; and never merge without explicit user approval. Keep episode artifacts separate from OS changes and synchronize active episode branches with approved `main` updates without overwriting work. Existing legacy branches are not renamed or deleted automatically.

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

## Session continuity and recovery

GitHub is the canonical durable record, not the chat transcript. Apply the shared checkpoint and recovery protocol across Claude, ChatGPT, and Arena.

### Checkpoint policy
- Save meaningful work as it is completed; do not wait until the end of a long session or workflow stage.
- Create/update a checkpoint after a meaningful research batch, verified claim/source group, evidence-ledger update, script section, storyboard/prompt handoff, production decision, user approval, or other milestone that changes the recoverable project state.
- Checkpoint before switching platforms or sessions, before a substantial/risky rewrite, when the user asks to pause, and as soon as a usage/context-limit warning makes interruption foreseeable.
- Avoid noisy checkpoints for trivial chat. A checkpoint must capture a useful, verifiable state.
- Save substantive work to its canonical episode/project file first. Then update `episodes/<EP>/SESSION_HANDOFF.md` from `templates/SESSION_HANDOFF.md` and the episode log's continuity fields. Record the repository head read before making the checkpoint writes as the base revision; on resume, inspect the actual current head and files rather than assuming the handoff can name its own containing commit. For work not tied to an active episode, update `memory/PROJECT_STATE.md` and provide a portable handoff when useful.
- Mark work as COMPLETED only when the artifact is actually saved and verified. Distinguish completed, in-progress, blocked, and not-started work. Record the exact next action and pending user approvals.
- If repository write access is unavailable, do not imply a checkpoint was saved. Provide a copyable portable handoff in the response and identify what remains unsaved.

### Recovery procedure
At every new session, including after a platform or conversation switch:
1. Read the current `memory/PROJECT_STATE.md`, Channel Bible, Operating Rules, workflow, and relevant episode log.
2. Locate and read the active episode's `SESSION_HANDOFF.md`, if one exists, plus the actual files it references.
3. Verify the current branch/commit and compare the handoff with the latest saved artifacts. The handoff's recorded base commit is the revision inspected before the checkpoint, not a self-referential claim about the commit containing the handoff. Treat a stale handoff as a pointer, not authority; reconcile newer commits/files before writing.
4. Confirm the last completed action, in-progress work, blockers, user decisions, pending approvals, and exact next action.
5. Resume from the verified next action. Do not ask the user to repeat information already present in canonical records.
6. If repository access is missing, state that recovery is unverified and use only the portable handoff/files actually supplied.

### Limitations and platform limits
- Never attempt to bypass Claude, ChatGPT, or Arena usage limits. A usage allowance limit may require waiting for the platform's reset; a conversation/context limit may be resolved by opening a new conversation and reloading saved state.
- A new conversation cannot restore unsaved chat-only work. Do not claim that it can. Recover only content already saved to the repository or included in a portable handoff.
- The assistant cannot guarantee background or timer-driven saves. Checkpoints occur during active work when the platform and repository tools permit them.
- Before a cross-platform write, fetch the latest repository state and reconcile concurrent changes. Never overwrite newer work with a stale local/chat version.

## Approval discipline

The user has closed the Channel Bible interview. Do not restart the interview or ask them to repeat decisions. Ask a clarification only when an essential factual input blocks the immediate task. For substantive policy/brand changes, present a concise proposal and seek approval.

Routine production choices within the approved standards do not require approval one by one.

## Editorial autonomy

Choose the strongest evidence-led storytelling and visual approach for each case. The Skill is not bound to a fixed visual formula or to generic competitor templates. Proofline's paper-collage identity applies across visuals, but visual choices must serve the story.

## Evidence discipline

Follow core/RESEARCH_STANDARDS.md for source tiers, claim status, corroboration, single-source acceptance, widely accepted facts, and research stop conditions. T1 is preferred, not mandatory; use suitable T2/T3 evidence when T1 is unavailable and label the basis honestly. Every material factual claim in a script must be traceable to an evidence ledger entry. Never invent citations, source details, corroboration, document contents, timestamps, legal outcomes, analytics, or production history.

## Visual memory discipline

- **Explicit authorization is mandatory.** An upload, attachment, generated asset, evidence scan, thumbnail, or ordinary image-analysis request never authorizes persistent decoding. Decode only with `/decode`, `/decode batch`, `/decode & learn`, or a clear request to save learned visual knowledge.
- Decode authorized still images using the exhaustive A–J protocol. Extract observed design details, reusable visual techniques, storytelling methods, composition recipes, and visual quality checks; distinguish observation from interpretation.
- `/decode batch` and `/decode & learn` decode every supplied image individually, then synthesize recurring patterns, differences, unique techniques, contradictions, recipes, and candidate QC benchmarks across verified references.
- Maintain four libraries in the single canonical `memory/visual/VISUAL_MEMORY.md`: Visual Techniques, Storytelling Techniques, Composition Recipes, and Visual Quality Benchmarks. Every item cites IMG IDs, use cases, limitations, and learning status.
- New knowledge starts as LEARNED-CANDIDATE. It may inform creative options but cannot override the Channel Bible, approved Proofline identity, evidence integrity, or rights/disclosure rules. USER-APPROVED requires explicit user approval; rejected items remain REJECTED.
- Read memory before storyboard design, image-prompt creation, and visual QA. Cite relevant IMG IDs and technique/recipe IDs; use NEW for original directions.
- Decode only what is visible. Unviewable images are UNVERIFIED-VISUAL and excluded from synthesis. Duplicate SHA-256 hashes reuse existing records.
- This is a still-image visual/storytelling system only. Do not extract or modify animation, motion, transitions, timing, or camera behavior; the established animation system remains separate and unchanged.
- Link assets to decode records through the asset ledger's Visual Memory Ref column when applicable.

## Handwritten annotation discipline

- Apply `workflow/HANDWRITTEN_ANNOTATIONS.md` as the optional still-image annotation standard: thin arrows, irregular circles, translucent highlights, underlines, concise handwritten notes, connectors, and labels.
- Use annotations selectively for a clear editorial purpose; never add decorative clutter or imply unsupported conclusions.
- Keep annotations distinct from authentic source handwriting. Protect all source text, dates, numbers, faces, signatures, seals, marks, and layout; use separate non-destructive overlays and untouched source plates when needed.
- Specify exact annotation targets, types, placement, material, wording, and protected areas in storyboards and standalone visual prompts. Include annotation checks in visual QA.
- This does not change animation, motion, transitions, timing, or camera behavior.

## Prompt-document discipline

- Every episode's visual handoff includes visuals/VISUAL_PROMPTS.md, built from templates/VISUAL_PROMPTS.md. Every storyboard Visual ID maps to a complete, standalone, ready-to-paste image prompt, with explicit source/provenance, classification/disclosure, exact text handling, composition, materials, palette, negative constraints, and evidence-preservation rules.
- Every episode's animation handoff includes animation/ANIMATION_PROMPTS.md, built from templates/ANIMATION_PROMPTS.md. Every planned generated clip maps to a complete, standalone, ready-to-paste animation prompt with source inputs, clip type/duration, layer order, timing, motion/camera rules, final hold, evidence locks, and ASMR-only generated audio.
- Essential instructions cannot live only in the storyboard, Channel Bible, another prompt, hidden chat context, or an unprovided reference. Each prompt block must work independently when pasted with its explicitly listed input assets. When annotations are used, include all beat-specific annotation instructions and follow `workflow/HANDWRITTEN_ANNOTATIONS.md`.
- Apply the approved Made by AI Playbook animation defaults. Never invent hidden image layers or ask generative tools to fabricate authentic evidence.
- Link planning records, prompt execution documents, and asset provenance using stable Visual IDs, Animation IDs, and Asset IDs. Prompt-document completeness is a production handoff gate.

## Output discipline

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

## Cross-platform command interface

The canonical parameterized command grammar is commands/COMMAND_REGISTRY.md. Claude, ChatGPT, and Arena must interpret the same commands and episode parameters, use identical episode paths and workflow gates, and report tool limitations honestly. Commands are instruction conventions unless a platform separately provides native registration. Episode startup uses /episode get <id>; it verifies existing work or creates a dedicated episode branch from latest verified main and initializes the template workspace. It never greenlights a case or bypasses approvals.

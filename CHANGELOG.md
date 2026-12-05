# Changelog

## 0.5.0 — 2026-12-05
- Replaced the mandatory two-independent-sources-per-claim gate with a claim-by-claim evidence sufficiency standard; T1 is preferred, not mandatory.
- Added canonical T1/T2/T3 source tiers, a bounded WIDELY ACCEPTED FACT label, separate claim/corroboration statuses, single-source acceptance with attribution, and research stop conditions in core/RESEARCH_STANDARDS.md.
- Updated the Channel Bible, workflow, evidence-ledger template, all three platform adapters, README, validator, and behavioral scenarios to use the same policy.
- Removed fixed version literals from validation in favor of reading the current release version from the changelog.

## 0.4.0 — 2026-12-04
- Added a canonical parameterized command registry shared by Claude, ChatGPT, and Arena; episode commands accept dynamic IDs rather than hardcoded per-episode shortcuts.
- Defined /episode get <id> startup behavior: normalize ID, inspect existing work, create a dedicated branch from latest verified main, initialize the episode template, and record a truthful not-greenlit state.
- Added common command families, side-effect classes, approval boundaries, capability-aware fallbacks, and a consistent operational response contract.
- Synchronized all three platform adapters, Operating Rules, episode workspace guidance, README, tests, project state, and static validation. Commands are shared prompt conventions; native slash-command registration is not assumed.

## 0.3.9 — 2026-12-04
- Established `core/GIT_WORKFLOW.md` as the canonical cross-platform Git policy: protected-by-process `main`, focused OS branches, dedicated episode branches, Conventional Commits, milestone checkpoints, PR requirements, and non-destructive synchronization of active episode branches.
- Synchronized Operating Rules, README, episode workspace guidance, and Claude, ChatGPT, and Arena adapters with the same branch/commit requirements.
- Added behavioral scenarios S21–S23 and static validator checks for branch isolation, cross-branch synchronization, commit-message format, and PR/approval discipline.
- Existing branches were preserved; no branch was renamed or deleted. GitHub branch-protection settings were not changed or represented as enforced.

## 0.3.8 — 2026-12-04
- Added a platform-neutral Session Continuity & Recovery Protocol with meaningful-milestone checkpoints, verified recovery, and explicit safeguards for unsaved work and platform limits.
- Added `templates/SESSION_HANDOFF.md` and episode-log continuity fields to record completed/saved work, in-progress work, decisions, blockers, latest verified commit, and the exact next action.
- Integrated checkpoint and recovery instructions into the shared operating rules, end-to-end workflow, and Claude, ChatGPT, and Arena adapters; corrected Claude startup reading to include current project state.
- Added behavioral acceptance scenarios S16–S20 for Claude usage allowance interruption, ChatGPT context limits, unexpected termination, cross-platform switching, and repository unavailability.
- Extended static validation to enforce the handoff template, adapter recovery parity, and S16–S20 coverage. Existing Channel Bible, research philosophy, visual identity, animation system, production stages, and approval gates remain unchanged.

## 0.3.7 — 2026-12-03
- Added an approved optional Handwritten Annotation System for fine arrows, irregular circles, translucent highlights, underlines, concise notes, connectors, and labels within Proofline's existing paper-collage identity.
- Defined selective editorial use, visual materials, exact prompt specifications, non-destructive evidence overlays, source/authorship distinction, and visual QA safeguards.
- Integrated the standard into the Channel Bible, Operating Rules, workflow, visual intelligence, image-decode and visual-prompt templates, Visual Memory, and all three platform adapters.
- Explicitly limited the addition to still-image design and compositing; the established Made by AI Playbook animation system remains unchanged.
- Completed a cross-file alignment audit: removed duplicated annotation instructions, synchronized the S15 scenario and v0.3.7 validation records, and added validator checks against stale scenario coverage.

## 0.3.6 — 2026-12-03
- Expanded opt-in still-image decoding into cumulative visual intelligence: storytelling analysis, reusable visual techniques, modular composition recipes, and reference-derived visual quality benchmarks.
- Added `/decode & learn` and batch cross-reference synthesis with IMG-ID provenance, observation/interpretation separation, and candidate learning statuses.
- Integrated memory retrieval into storyboard planning, image prompting, and visual QA; extended all platform adapters, acceptance scenarios, and static validation.
- Explicitly excluded animation, motion, transitions, timing, and camera behavior. Existing Made by AI Playbook animation rules and production workflow remain unchanged.

## 0.3.5 — 2026-12-03
- Added mandatory episode-level VISUAL_PROMPTS.md and ANIMATION_PROMPTS.md deliverables with reusable standalone prompt templates.
- Defined independently pasteable prompt blocks, narration/visual and clip/source coverage, source provenance, asset classification/disclosure, exact text handling, evidence-preservation constraints, animation timing/motion/audio rules, and fidelity fallbacks.
- Integrated prompt-document handoff and completeness QA into the shared workflow, episode workspace guidance, Channel Bible, and all three platform adapters.
- Added cross-platform behavioral scenarios S11–S12 and extended static validation to check the new templates, workflow requirements, adapter parity, and acceptance tests.

## 0.3.4 — 2026-12-03
- Added `tools/validate_repo.py`, a standard-library static integrity check for required files, Claude Skill metadata, cross-platform policy parity, local Markdown links, episode workspace structure, and the single-file Visual Memory rule.
- Added `tests/SCENARIO_TESTS.md` with ten repeatable behavioral acceptance scenarios for all three adapters and an honest runtime-results log.
- Added README documentation for the validation tooling. Static checks and external platform runtime tests are explicitly distinguished.
- The first CI run caught and prompted correction of an omitted explicit TTS-only narration statement in the Claude adapter; the three adapters now state the same narration requirement.


## 0.3.3 — 2026-12-03
- Added Arena Agent Mode as the third supported platform through `platforms/arena/INSTRUCTIONS.md`.
- Defined repository-first startup, per-session continuity, GitHub diff/approval discipline, capability-aware fallbacks, and the shared Proofline workflow.
- Explicitly carried over the Visual Memory opt-in gate, case-selection hard gates, and all eight pre-publication QA gates; documented `/decode` as a Proofline prompt convention rather than a native Arena slash-command feature.
- Updated the README and project state to reflect three-platform support. The central Channel Bible and production architecture remain unchanged.
- Audited cross-platform consistency and corrected the Operating Rules formatting, synchronized the four case-selection hard gates and eight QA gates across adapters, aligned repository change/approval discipline, and standardized animation and Netflix crime-documentary-inspired thumbnail guidance.


## 0.3.2 — 2026-12-03
- Added the explicit Visual Memory Authorization Gate: image uploads and ordinary image tasks no longer trigger automatic decoding or persistent intake.
- Defined `/decode` and `/decode batch` plus clear natural-language authorization as the routes for persistent image decoding.
- Clarified that authorized A–G decodes extract reusable design knowledge (composition, typography, color, placement, layers, textures, and visual hierarchy) for future documentary beat ideation; references are adapted, not copied.
- Synchronized the authoritative protocol, Channel Bible §19, Operating Rules, workflow, Claude and ChatGPT adapters, Visual Memory header, and README. Existing case-selection and pre-publication QA gates remain unchanged.

## 0.3.1 — 2026-12-03
- Corrected the five stage-alignment audit findings: protocol core rule 2 restored to the exhaustive layer schema (C1); consolidated visual memory gained "Depth plane structures" and "Color plate moves" shelves matching the template's merge categories (C2); decoder tool version stamped @1.2 (C3); workflow step 12 wording aligned to the single-file model (C4); template Layer C restored the animation assembly-order cross-link (C5).

## 0.3.0 — 2026-12-03
- Added the top-level `episodes/` workspace for episode-specific production work: per-episode folders (`research/`, `evidence/`, `scripts/`, `visuals/`, `animation/`, `packaging/`, `publication/` + episode log), `episodes/README.md` with layout, stage-to-folder mapping, and rules, and an `episodes/_TEMPLATE/` skeleton.
- Added additive save-location instructions to every production stage (0–12) in `workflow/END_TO_END_WORKFLOW.md`.
- No existing file or folder was modified, renamed, or redesigned beyond these additive instructions and documentation sync.

## 0.2.2 — 2026-12-03
- Made the visual memory the inspiration and ideation bank for beat design, per the user's direction: beat design mines motifs, depth-plane structures, textures, and color plates for candidate ideas, then selects, adapts, and cites them.
- Restructured the decode schema (`templates/IMAGE_DECODE.md`) for exhaustive observation: Layer B surface & texture; Layer C depth planes (background / middle ground / foreground); Layer D exhaustive element inventory; Layer E color plates (full color breakdown); Layer F composition & typography; Layer G evidence treatment & disclosure; plus beat-mapping and ideation hooks.
- Protocol, workflow step 6, Channel Bible §19, operating rules, Claude/ChatGPT adapters, and README updated for the new schema and the ideation-first use of memory.

## 0.2.1 — 2026-12-03
- Simplified the visual memory to a single file, per the user's direction in a same-day intent interview (written layered analysis; one memory file; works on Arena + Claude + ChatGPT; reference-only image storage).
- `memory/visual/` now holds only `VISUAL_MEMORY.md`: intake index + consolidated sections + appended per-image decode sections. Removed `entries/` and `fingerprints/`.
- `tools/decode_images.py` v1.1: writes nothing; prints Layer A facts (hash, format, dimensions, aspect, optional Pillow palette, hot-red/mustard signal detection) and resolves duplicates by scanning SHA-256 hashes already present in the memory file (`--memory` to override the path).
- `templates/IMAGE_DECODE.md` repurposed as the appended-section format (Layer A + Layers B–G).
- Protocol, Channel Bible §19, operating rules, workflow wording, platform adapters, episode log, and README updated to the single-file model, including the no-code-execution path for plain Claude/ChatGPT chats.

## 0.2.0 — 2026-12-03
- Added the visual memory system at the user's explicit instruction: every image passed to the system is decoded and registered, none is skipped.
- New `workflow/IMAGE_INTAKE_AND_VISUAL_MEMORY.md` — intake procedure, layered memory model (registry → per-image records → consolidated memory → episode linkage), and the rule that visual-beat design reads visual memory first.
- New `templates/IMAGE_DECODE.md` — per-image layered decode record (deterministic Layer A + semantic Layers B–G).
- New `tools/decode_images.py` — stdlib-only deterministic fingerprint decoder (SHA-256, format, dimensions, aspect; optional Pillow palette + hot-red/mustard signal detection; duplicate-hash resolution).
- New `memory/visual/` — consolidated `VISUAL_MEMORY.md`, `entries/`, `fingerprints/`.
- Channel Bible §19 added (additive; no prior approved content changed).
- Operating Rules: new "Visual memory discipline" section.
- Workflow steps 6, 7, and 12 now read/write visual memory; workflow preamble notes intake at any stage.
- Asset Ledger: new Visual Memory Ref (IMG ID) column; Episode Log: visual memory production link.
- Claude Skill and ChatGPT instructions updated with visual memory behaviors.
- Pipeline verified end-to-end on a generated VOX-style paper-collage probe (fingerprint, palette, signal detection, duplicate resolution, graceful degradation without Pillow, error handling).

## 0.1.0 — 2026-12-03
- Created first implementation package for PROOFLINE OS.
- Consolidated approved Channel Bible decisions.
- Added platform entry points for Claude and ChatGPT.
- Added end-to-end workflow, editorial safeguards, evidence and asset ledgers, episode logs, analytics review, publication QA, and corrections templates.
- Established GitHub as the intended persistent source of truth.
# End-to-End Proofline Production Workflow

This is the operating sequence. Adapt the depth to the case; do not force a formula.

Visual Memory intake is opt-in: only images explicitly authorized with `/decode`, `/decode batch`, `/decode & learn`, or a clear natural-language request are decoded. Batch learning builds visual techniques, storytelling methods, composition recipes, and quality benchmarks for visual planning, image prompting, and visual QA. Full protocol: `workflow/VISUAL_INTELLIGENCE_LEARNING.md`. It does not analyze or change animation.

Optional handwritten annotation direction is defined in `workflow/HANDWRITTEN_ANNOTATIONS.md`; use it selectively in still-image storyboards, prompts, and visual QA. It does not alter the animation system.

Episode-specific work is saved under `episodes/EP-<NNN>-<short-slug>/`; `episodes/README.md` defines the layout and the stage-to-folder mapping.

## Session continuity and recovery (applies throughout stages 0–12)

The repository—not the chat transcript—is the durable production record. Follow the mandatory protocol in `core/OPERATING_RULES.md`.

- **Checkpoint at meaningful milestones:** after a substantive research batch, verified claim/source group, ledger update, script section, storyboard or prompt handoff, production decision, user approval, or other work that changes the recoverable state. Also checkpoint before a session/platform switch, a substantial rewrite, a user-requested pause, or a foreseeable usage/context interruption.
- Save the actual work to its canonical episode file first. Then update `episodes/<EP>/SESSION_HANDOFF.md` using `templates/SESSION_HANDOFF.md` and update the episode log's continuity summary. For channel-level work, update `memory/PROJECT_STATE.md`.
- The handoff records verified completed work, in-progress work, decisions/approvals, blockers, the repository base revision inspected before the checkpoint writes, and one exact next action. On resume, verify the actual current repository head and referenced files; do not expect a handoff to contain the commit hash of its own containing commit. Never mark unsaved or partially completed work as complete.
- At a new session, reload the project state and relevant episode files, verify the handoff against the latest repository version, reconcile newer work, and resume the verified next action. This applies when switching between Claude, ChatGPT, and Arena.
- If the repository cannot be read or written, say so; provide a portable, copyable handoff and do not claim it is saved. No platform can recover chat-only work that was never checkpointed, and no assistant should promise background saves.
- Usage-limit recovery must respect each platform's limits. A usage allowance may require waiting for reset; a conversation/context limit may allow a new conversation immediately. Neither case authorizes bypassing the platform limit.

## 0. Project state and analytics review
- Read the latest repository state and episode history.
- Review latest available YouTube analytics before planning a new episode.
- Record observations, hypotheses, and planned tests separately.
- Confirm current status of existing pipeline concepts; do not assume publication.
- Save: episode-scoped status notes to `episodes/<EP>/EPISODE_LOG.md`; channel-level state stays in `memory/PROJECT_STATE.md`.

## 1. Channel and visual intelligence
- Reconfirm the approved Channel Bible and current visual system.
- Review relevant prior episode lessons and analytics.
- Read `memory/visual/VISUAL_MEMORY.md`; retrieve relevant visual techniques, storytelling methods, composition recipes, and quality benchmarks.
- Keep mandatory Proofline standards separate from LEARNED-CANDIDATE knowledge; do not silently promote candidate learning into policy.
- Identify what should remain consistent and what should be episode-specific.
- Save: no episode artifact; review notes, if useful, appended to `episodes/<EP>/EPISODE_LOG.md`.

## 2. Case development and greenlight
Evaluate:
- Named, showable proof spine.
- Novelty or fresh angle.
- Rights and access to key assets.
- Legal/ethical resolution and naming safeguards.
- Title specificity without unsupported claims.
- Verifiable aftermath.
- Solo production feasibility.

Use the Content Playbook's weighted case score when available. Its stated decision bands are: 21+ greenlight, 17–20 reserve, below 17 reject. Hard gates override score: rights/access for key assets has a defensible plan; resolution supports responsible naming; no unsupported title claim. There is no fixed source-count hard gate. Assess evidence sufficiency claim by claim under core/RESEARCH_STANDARDS.md; single-source claims may be accepted with tier, attribution, and limitations disclosed.
- Save: greenlight decision and rationale to `episodes/<EP>/EPISODE_LOG.md`; create `episodes/EP-<NNN>-<short-slug>/` from `episodes/_TEMPLATE/` at greenlight.

## 3. Investigative research
- Follow core/RESEARCH_STANDARDS.md; prefer T1 primary/direct evidence, but do not make it a prerequisite.
- If T1 is unavailable or impractical, use suitable T2 or T3 sources, or a genuinely widely accepted background fact where appropriate.
- Record source tier, source relationship, publication date, direct link, precise page/time reference, and limitations.
- Distinguish source quality, claim status, and corroboration; a single suitable source may be accepted with clear attribution.
- Seek independent corroboration when claim importance and risk justify it; repeated derivative coverage does not count as independent.
- Distinguish established facts, widely accepted background, allegations, inference, dispute, hypothesis, and unknowns.
- Document the exact remaining gap and stop repeating broad searches when further retrieval is unlikely to change responsible wording.
- Save: research plan and source notes to `episodes/<EP>/research/`.

## 4. Evidence ledger
Create an evidence ledger before script finalization using templates/EVIDENCE_LEDGER.md. Each claim-source row must include:
- Claim ID, exact wording, and claim status.
- Source title/issuer/author/date, direct URL, and T1/T2/T3 tier (or justified WIDELY ACCEPTED FACT basis).
- Relevant page, timestamp, or passage.
- Source independence/relationship and corroboration status; do not require a fixed source count.
- Reliability notes, access limits, counter-evidence, and unresolved issues.
- Safe attributed narration and on-screen wording. A single suitable source is acceptable when its limitations are explicit.
- Save: evidence ledger to `episodes/<EP>/evidence/`.

## 5. Script and fact-check
- Develop a curiosity-driven, evidence-led narrative.
- Use the flexible Proofline structure where it serves the case.
- Link each material claim to the evidence ledger.
- Write natural TTS-ready American English.
- Separate narration from visuals, on-screen text, animation, transitions, and sound cues.
- Fact-check every material claim against the ledger. Correct, qualify, or remove unsupported claims.
- Save: script and fact-check notes to `episodes/<EP>/scripts/`.

## 6. Storyboard and visual plan
- Translate narration into visual beats.
- Default to sentence-level coverage, ensuring no narration beat is omitted.
- Read `memory/visual/VISUAL_MEMORY.md` and every cited section before designing beats; match motifs to the episode's visual vocabulary and vary paper stock beat to beat.
- Ideate beats from memory: retrieve techniques, storytelling methods, composition recipes, motifs, materials, typography, and palette principles suited to the narration; explain why they fit and adapt them rather than copying.
- Use storytelling knowledge to match visual form to narrative function: reveal, context, explanation, contrast, question, or summary.
- Give each beat relevant IMG references and technique/recipe IDs, or NEW for an original direction.
- Select authentic evidence objects, maps, timelines, diagrams, archival visuals, or metaphors based on the story.
- Apply Proofline paper-collage direction.
- Use optional handwritten arrows, circles, highlights, underlines, notes, connectors, or labels only when they clarify the beat; specify exact targets, placement, material, wording, and protected evidence areas. Follow `workflow/HANDWRITTEN_ANNOTATIONS.md`.
- Preserve the distinction between authentic evidence and illustration/reconstruction.
- During visual QA, check story relevance, hierarchy, legibility, composition, material/print coherence, annotation purpose/legibility/density, and evidence integrity against mandatory Channel Bible standards first; use reference-derived benchmarks only as supplementary candidate checks.
- Track all assets in the asset ledger.
- Save: storyboard and visual plan to `episodes/<EP>/visuals/`.

## 7. Image prompts and asset production
For each visual:
- Visual ID and narration link.
- Core idea.
- Editorial purpose.
- Evidence object or metaphor.
- Composition and hierarchy.
- Paper stock, halftone, cutout, texture, and palette direction.
- Exact text to render, if any.
- Authenticity/AI/reconstruction disclosure.
- Negative constraints, including no alteration of evidence.
- Do not automatically decode generated or received assets. Decode and register an asset only if the user explicitly authorizes it under the Visual Memory gate; then record its IMG ID in the asset ledger's Visual Memory Ref column.
- Produce visuals/VISUAL_PROMPTS.md from templates/VISUAL_PROMPTS.md. This mandatory standalone deliverable contains a complete, independently pasteable image prompt for every storyboard Visual ID, plus narration coverage, exact text handling, source provenance, classification/disclosure, evidence locks, beat-specific negative constraints, and per-prompt QA. No prompt may depend on another file, prior prompt, or hidden chat context for essential instructions. Keep the storyboard and asset ledger as separate traceability records.
- Save: storyboard, VISUAL_PROMPTS.md, asset ledger, and authorized decoded IMG references to episodes/<EP>/visuals/.

## 8. Motion and animation
Apply the Made by AI Playbook's 10-second single-image or multi-image system as adapted in the Channel Bible. Preserve all evidence and composition details. Keep generated clip audio to documentary ASMR only; add narration/music separately.
- Produce animation/ANIMATION_PROMPTS.md from templates/ANIMATION_PROMPTS.md. This mandatory standalone deliverable contains a complete, independently pasteable, ready-to-paste prompt for every planned generated clip, identifying supplied source images/assets, clip type and duration, visible layer inventory, back-to-front reveal order, timing, allowed motion, camera behavior, final hold, evidence locks, ASMR-only audio, and fidelity fallback. Do not invent hidden layers from flattened images. Record a reason for any duration exception.
- Save: animation plans and clip records to `episodes/<EP>/animation/`.

## 9. Sound and edit
- Add TTS voiceover.
- Add restrained cinematic music and purposeful silence.
- Add subtle, truthful sound effects.
- Keep evidence audio and narration intelligible.
- Label or disclose recreated/illustrative audio.
- Save: sound and edit plans/records to `episodes/<EP>/animation/` (production-media folder; see `episodes/README.md`).

## 10. Packaging
- Title: follow the existing Content Playbook title guidance.
- Thumbnail: premium crime-documentary key art in Proofline paper-collage identity.
- Ensure title and thumbnail claims are supported by the finished documentary.
- Prepare description, complete source list, chapters, disclosures, pinned comment if useful, and upload checklist.
- Save: title, thumbnail, description, and source list to `episodes/<EP>/packaging/`.

## 11. Mandatory pre-publication QA
No episode proceeds to publication until all gates pass:
1. Factual accuracy: claims, names, dates, figures, legal outcomes.
2. Source integrity: accessible sources, correct attribution and labels.
3. Narrative quality: opening, coherent progression, meaningful payoff, no padding.
4. Visual integrity: evidence preserved; illustrations/reconstructions distinguished.
5. Audio quality: TTS pronunciation, clarity, music, sound effects.
6. Packaging: title and thumbnail accurately represent the episode.
7. Legal and ethical review: privacy, allegations, rights, harmful material.
8. Technical delivery: 16:9 export, resolution, audio levels, captions, description.
Production handoff gate (before generation/editing): narration beats are mapped; VISUAL_PROMPTS.md and ANIMATION_PROMPTS.md exist where applicable; prompts are standalone and paste-ready; source assets, evidence-preservation and disclosure constraints are explicit; animation timing/audio rules are met. Missing or incomplete prompt documents block production handoff.
- Save: the QA record to `episodes/<EP>/publication/`.

## 12. Publish, archive, and learn
- Publish only after QA passes.
- Archive final script, evidence ledger, asset ledger, source list, thumbnail/title, export details, and publication URL.
- Log corrections and post-publication developments.
- Capture analytics at meaningful intervals.
- Compare outcomes to the hypothesis without claiming causality.
- If the user authorized any image decodes for this episode, confirm those records are saved, consolidated sections are updated, and the intake index is current. Do not create decodes merely to complete an archive checklist. Finalize the episode vocabulary row using only verified, authorized visual-memory references.
- Record lessons and next tests.
- Update project state and next action.
- Save: publication record and archive pointers to `episodes/<EP>/publication/`; update `episodes/<EP>/EPISODE_LOG.md`.
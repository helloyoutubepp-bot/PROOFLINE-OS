# PROOFLINE — Episodes Workspace

Top-level home for **episode-specific production work**. Channel-level standards (Channel Bible, operating rules, workflow, templates, visual memory) stay where they are; everything produced *for one episode* lives in that episode's folder here.

**One folder per episode:** `episodes/EP-<NNN>-<short-slug>/` — created at greenlight (workflow stage 2), named after the episode ID from its log.

## Per-episode layout

```text
episodes/EP-<NNN>-<short-slug>/
├── EPISODE_LOG.md        ← from templates/EPISODE_LOG.md; the episode's spine
├── SESSION_HANDOFF.md    ← current verified checkpoint and exact next action
├── research/             ← research plan, primary/secondary source notes, open questions
├── evidence/             ← EVIDENCE_LEDGER.md, source metadata, claim-to-source references
├── scripts/              ← TTS-ready narration, fact-check notes, revision history
├── visuals/              ← storyboard, visual plan, VISUAL_PROMPTS.md, ASSET_LEDGER.md,
│                           decoded IMG references (see memory/visual/VISUAL_MEMORY.md)
├── animation/            ← ANIMATION_PROMPTS.md, animation plans and clip records; sound and edit plans/records
│                           live here too (stage 9) until a dedicated sound folder is approved
├── packaging/            ← titles, thumbnail, description, source list, upload checklist
└── publication/          ← PUBLICATION_QA record, publication record, URL, archive pointers,
                            corrections/analytics links
```

## Where each workflow stage saves its work

| Workflow stage | Saved to |
|---|---|
| 0 — Project state & analytics review | `EPISODE_LOG.md` (status); channel-level state stays in `memory/PROJECT_STATE.md` |
| 1 — Channel & visual intelligence | No episode artifact; review notes appended to `EPISODE_LOG.md` if useful |
| 2 — Case development & greenlight | `EPISODE_LOG.md` (greenlight section) |
| 3 — Investigative research | `research/` |
| 4 — Evidence ledger | `evidence/` |
| 5 — Script & fact-check | `scripts/` |
| 6 — Storyboard & visual plan | `visuals/` |
| 7 — Image prompts & asset production | `visuals/VISUAL_PROMPTS.md`, storyboard, asset ledger |
| 8 — Motion & animation | `animation/ANIMATION_PROMPTS.md`, animation plans and clip records |
| 9 — Sound & edit | `animation/` (production-media folder) |
| 10 — Packaging | `packaging/` |
| 11 — Pre-publication QA | `publication/` |
| 12 — Publish, archive & learn | `publication/` + `EPISODE_LOG.md` update |

## Starting an episode

1. At greenlight, create `episodes/EP-<NNN>-<short-slug>/` (copy the `episodes/_TEMPLATE/` skeleton).
2. Copy the needed templates into the folder: `EPISODE_LOG.md`, `SESSION_HANDOFF.md` (from `templates/SESSION_HANDOFF.md`), `EVIDENCE_LEDGER.md`, `ASSET_LEDGER.md`, `VISUAL_PROMPTS.md` (into visuals/), `ANIMATION_PROMPTS.md` (into animation/), and later `PUBLICATION_QA.md` / `ANALYTICS_REVIEW.md`. Fill, don't pre-fill with invented data.
3. Record the folder path in `memory/PROJECT_STATE.md` and in the episode log's production links.

## Session continuity

Update `SESSION_HANDOFF.md` after meaningful production milestones and before a planned session/platform switch or pause. Keep it aligned with actual saved files and the latest verified repository commit. Git history preserves prior handoff versions; never mark unsaved work complete. On resume, verify the handoff against newer episode files before continuing.

## Branch and commit policy

Each episode is produced on its own branch from the latest verified `main`: `episode/ep-<NNN>-<slug>` (for example, `episode/ep-002-case-slug`). Keep every episode artifact inside its matching `episodes/EP-<NNN>-<slug>/` folder. Do not mix OS implementation changes into an episode branch; make those on a separate OS branch and merge them through a PR to `main`. When an approved OS update lands during production, merge the updated `main` into the active episode branch and resolve conflicts without discarding either side. Use Conventional Commit messages and meaningful milestone checkpoints. Submit the episode branch through a PR; it may remain draft during production. Merge only after repository review and explicit user approval. The episode's publication remains subject to all eight publication QA gates and separate user authorization. See [`core/GIT_WORKFLOW.md`](../core/GIT_WORKFLOW.md) for the complete policy.

## Rules

- **Never fabricate.** Research, evidence, scripts, analytics, and publication records contain only real, sourced, verified content.
- **Images are reference-only.** `visuals/` stores prompts, plans, and decoded IMG references (per `workflow/IMAGE_INTAKE_AND_VISUAL_MEMORY.md`); original image binaries are not committed unless the user explicitly approves.
- **Visual memory is read before beat design** and updated when assets are produced (workflow steps 6–7, 12).
- **Evidence protection:** anything that reads as authentic evidence is flagged and never altered in a way that changes what it appears to prove.
- **Prompt documents are production handoffs.** VISUAL_PROMPTS.md and ANIMATION_PROMPTS.md must contain complete, standalone, ready-to-paste prompts, not notes pointing elsewhere.
- **QA gates publication.** No episode publishes before `publication/` holds a passed QA record.
- **Don't invent new per-episode folders** beyond this layout without user approval; if a stage needs a home that doesn't exist, record it in the episode log and propose the addition.

## Command-driven episode startup

Use the shared command /episode get <id> for any episode number. It normalizes the ID, checks for an existing workspace/branch, and either resumes existing work or initializes a dedicated branch from latest verified main and copies the episode template. If the case is not yet selected, the provisional suffix is planning; this does not imply greenlight. Exact behavior and capability fallbacks are in [commands/COMMAND_REGISTRY.md](../commands/COMMAND_REGISTRY.md).

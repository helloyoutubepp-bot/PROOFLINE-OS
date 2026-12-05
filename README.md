<div align="center">

# PROOFLINE OS

### The cross-platform production operating system for Proofline

**Evidence-led true-crime documentaries · Claude + ChatGPT + Arena Agent · Research to publication**

[![Version](https://img.shields.io/badge/version-0.5.0-informational)](CHANGELOG.md)
[![Platforms](https://img.shields.io/badge/platforms-Claude%20%7C%20ChatGPT%20%7C%20Arena-blue)](#platform-adapters)
[![Language](https://img.shields.io/badge/language-American%20English-lightgrey)](#channel-standards)

</div>

---

## About

**PROOFLINE OS** is the shared editorial brain, production workflow, and persistent knowledge base for the Proofline documentary channel.

It is designed to help Claude, ChatGPT, and Arena Agent operate from the same approved channel identity, research philosophy, production standards, visual language, and episode history. Rather than treating each conversation as a fresh project, PROOFLINE OS provides a consistent system for taking a documentary from case selection to research, scripting, visual production, packaging, publication, and post-publication learning.

The central principle is simple:

> **The evidence leads. The story explains. The visuals clarify. The audience can trace the record.**

This repository is the canonical home for Proofline's approved operating standards, reusable production templates, platform instructions, and project state.

## What it does

- **Maintains channel identity:** one approved Channel Bible shared across supported AI platforms.
- **Guides case selection:** evaluates the proof spine, novelty, source access, legal/ethical status, aftermath, title potential, and production feasibility.
- **Enforces evidence discipline:** prefers primary records but accepts suitable secondary sources and clearly labelled widely accepted facts when primary evidence is unavailable; separates source quality, claim status, and corroboration.
- **Builds documentaries:** guides research, evidence ledgers, scripts, storyboards, standalone copy-ready image prompts, standalone copy-ready animation prompts, sound, and edit decisions.
- **Protects visual identity:** applies Proofline's editorial VOX-style paper-collage cutout language while allowing each case its own visual vocabulary.
- **Builds cumulative visual intelligence:** authorized still-image references become a searchable library of visual techniques, storytelling methods, composition recipes, and visual quality benchmarks — not just inspiration.
- **Improves packaging:** follows the existing Proofline Content Playbook for titles and the approved crime-documentary-inspired thumbnail direction.
- **Supports quality control:** provides publication QA, asset tracking, corrections, and analytics review.
- **Preserves continuity:** records project state, episode status, decisions, and learning so work can resume without repeating setup.

## Channel standards at a glance

The full authority is `bible/CHANNEL_BIBLE.md`. Key approved standards include:

| Area | Proofline standard |
|---|---|
| Format | Long-form YouTube documentaries, 16:9 |
| Language | American English |
| Narration | TTS voiceover only |
| Runtime | Determined by story and evidence; no fixed target |
| Editorial focus | Evidence-led true crime and verifiable aftermath |
| Research | T1 preferred; T2/T3 and widely accepted facts allowed with clear labels |
| Storytelling | Modern, curiosity-driven documentary craft; no forced formula |
| Visual identity | Editorial VOX-style paper-collage cutouts |
| Animation | Made by AI Playbook system, with evidence preserved |
| Titles | Existing Proofline Content Playbook |
| Thumbnails | Premium crime-documentary key art within Proofline identity |

## Repository structure

```text
PROOFLINE-OS/
├── README.md
├── CHANGELOG.md
├── commands/
│   └── COMMAND_REGISTRY.md
├── tests/
│   └── SCENARIO_TESTS.md
├── bible/
│   └── CHANNEL_BIBLE.md
├── core/
│   ├── OPERATING_RULES.md
│   ├── GIT_WORKFLOW.md
│   └── RESEARCH_STANDARDS.md
├── workflow/
│   ├── END_TO_END_WORKFLOW.md
│   ├── IMAGE_INTAKE_AND_VISUAL_MEMORY.md
│   ├── VISUAL_INTELLIGENCE_LEARNING.md
│   └── HANDWRITTEN_ANNOTATIONS.md
├── templates/
│   ├── EVIDENCE_LEDGER.md
│   ├── ASSET_LEDGER.md
│   ├── EPISODE_LOG.md
│   ├── ANALYTICS_REVIEW.md
│   ├── PUBLICATION_QA.md
│   ├── CORRECTIONS_LOG.md
│   ├── IMAGE_DECODE.md
│   ├── VISUAL_PROMPTS.md
│   ├── ANIMATION_PROMPTS.md
│   └── SESSION_HANDOFF.md
├── memory/
│   ├── PROJECT_STATE.md
│   └── visual/
│       └── VISUAL_MEMORY.md
├── episodes/
│   ├── README.md
│   └── _TEMPLATE/
│       ├── animation/
│       ├── evidence/
│       ├── packaging/
│       ├── publication/
│       ├── research/
│       ├── scripts/
│       └── visuals/
├── tools/
│   ├── decode_images.py
│   └── validate_repo.py
└── platforms/
    ├── arena/
    │   └── INSTRUCTIONS.md
    ├── claude/
    │   └── SKILL.md
    └── chatgpt/
        └── INSTRUCTIONS.md
```

### What each directory contains

- **`bible/`** — approved channel identity, format, storytelling, research, legal/ethical standards, narration, visual identity, animation, sound, titles, thumbnails, and analytics principles.
- **`core/`** — rules for how an AI partner should operate, checkpoint production progress, recover across sessions/platforms, manage approvals, and handle repository state honestly.
- **`workflow/`** — the complete production sequence and decision gates, image intake and visual memory protocol, cumulative visual intelligence, and the optional [`HANDWRITTEN_ANNOTATIONS.md`](workflow/HANDWRITTEN_ANNOTATIONS.md) art-direction standard.
- **`templates/`** — structured records used during research, production, publication, learning, image decoding, and session handoffs.
- **`memory/`** — current project state, known pipeline references, and next implementation actions; plus the single-file visual memory (`memory/visual/VISUAL_MEMORY.md`).
- **`episodes/`** — per-episode production workspaces (research, evidence, scripts, visuals, animation, packaging, publication records, episode log); layout and stage mapping in `episodes/README.md`.
- **`tools/`** — deterministic support scripts: the Layer A image decoder (prints facts; writes nothing) and the standard-library static repository validator.
- **`tests/`** — cross-platform behavioral acceptance scenarios (including session interruption/recovery) and a results log; target-platform runtime tests must be recorded separately.
- **`platforms/`** — platform-specific entry points that direct each assistant to the shared standards.

## End-to-end production workflow

PROOFLINE OS uses this adaptable workflow:

1. **Project state and analytics review** — read current project records and review the latest available YouTube analytics before planning a new episode.
2. **Channel and visual intelligence** — apply the approved Channel Bible and learn from relevant prior episodes.
3. **Case development and greenlight** — assess the case's proof spine, novelty, rights/access, legal/ethical resolution, aftermath, packaging potential, and feasibility.
4. **Investigative research** — prefer T1 evidence; use suitable T2/T3 or clearly labelled widely accepted facts when T1 is unavailable.
5. **Evidence ledger** — map every material claim to sources, exact references, corroboration, caveats, and status.
6. **Script and fact-check** — write natural TTS-ready narration and connect claims to evidence.
7. **Storyboard and visual plan** — translate the story into purposeful visual beats.
8. **Image prompts and asset production** — create a coherent paper-collage visual system and track asset provenance.
9. **Motion and animation** — use restrained paper-layer animation while preserving original composition and evidence.
10. **Sound and edit** — add narration, restrained music, purposeful silence, and truthful sound design.
11. **Packaging** — develop a source-supported title, thumbnail, description, and source list.
12. **Publication QA** — complete factual, source, narrative, visual, audio, legal/ethical, packaging, and technical checks.
13. **Publish, archive, and learn** — preserve the final production record, corrections, analytics, and lessons.

The workflow is flexible. It should adapt to the case rather than force every documentary into an identical narrative structure.

## Evidence and editorial safeguards

Proofline's canonical research policy is core/RESEARCH_STANDARDS.md. T1 primary/direct evidence is preferred, not mandatory. When it is unavailable or impractical, use suitable T2 or T3 sources, or a genuinely widely accepted background fact where appropriate. A suitable single-source claim may be used with clear attribution and limitations. There is no fixed source-count gate.

Keep source tier, claim status, and corroboration separate. Do not count derivative coverage as independent corroboration. Identify allegations, findings, testimony, settlements, and legal outcomes accurately. Never mislabel secondary reporting as original evidence or imply that a source proves more than it does. Record counter-evidence and uncertainty, and stop repeating broad searches once the remaining gap and its effect on wording are documented.

Ongoing cases may be covered with heightened care. Allegations must remain allegations; an unconvicted person must never be presented as guilty. Acquittals, disputed facts, investigative gaps, and unknowns must be represented accurately. Avoid gratuitous graphic content and unnecessary private information.

Important claims should have concise source labels alongside them. The video description should include a complete source list with direct links wherever possible.

## Visual and animation system

Every Proofline visual uses the channel's editorial VOX-style paper-collage cutout identity. The working visual vocabulary includes aged newsprint and archival maps, black-and-white halftone photographs, rough scissor-cut edges, torn paper, masking tape, typewriter caption strips, print grain, and restrained red and mustard-yellow signal accents.

The visual system is not a rigid template. Materials, composition, color emphasis, and visual metaphors should change according to the story. Authentic evidence must remain recognizable and factually unchanged.

Each episode's VISUAL_PROMPTS.md and ANIMATION_PROMPTS.md are mandatory production handoffs. Every prompt must be independently pasteable with its explicitly listed source assets; essential instructions cannot be left in another file or hidden chat context. Reusable templates live in templates/VISUAL_PROMPTS.md and templates/ANIMATION_PROMPTS.md.

The Made by AI Playbook animation system is adapted in the Channel Bible:
- Single-image animation defaults to a 10-second clip, with layer-by-layer assembly followed by a completed-composition hold.
- Multi-image animation uses restrained editorial transitions.
- Evidence details—including text, dates, faces, figures, and layouts—must not be altered.
- Generated animation audio is limited to documentary ASMR; narration and music are added separately.

## Visual memory system — image intake, decode, and memory

**Only images explicitly selected by the user for decoding are added to Visual Memory.** This is how the editorial VOX-style paper-collage cutout language accumulates as persistent, reusable design knowledge instead of being re-explained every session. The visual memory is **one file**: `memory/visual/VISUAL_MEMORY.md`. Full protocol: [`workflow/IMAGE_INTAKE_AND_VISUAL_MEMORY.md`](workflow/IMAGE_INTAKE_AND_VISUAL_MEMORY.md); policy: Channel Bible §19.

- **Opt in to learning:** use `/decode` for an individual image, `/decode batch` or `/decode & learn` for a supplied reference set and cross-reference synthesis, or clearly ask to decode and save reusable visual/storytelling knowledge. An upload alone never triggers persistent intake.
- **Ordinary image use stays temporary:** image questions, thumbnail feedback, evidence review, editing, and task-specific analysis do not create IMG IDs or update Visual Memory.
- **Decode authorized images in layers:**
  - **Layer A (deterministic):** where code execution is available, `python3 tools/decode_images.py <image…>` prints SHA-256, container format, dimensions, aspect ratio, dominant palette, and hot-red/mustard signal detection, and flags any image whose hash already has a section in the memory file. The tool writes nothing; the assistant copies the printed facts into the section. Palette extraction needs optional Pillow (`pip install Pillow`); everything else is stdlib-only.
  - **Layers B–J (semantic):** the assistant records surface/texture, depth planes, exhaustive elements, color, composition/typography, evidence treatment, storytelling/attention analysis, reusable techniques, and visual quality checks using [`templates/IMAGE_DECODE.md`](templates/IMAGE_DECODE.md).
- **One canonical memory file:** `memory/visual/VISUAL_MEMORY.md` stores the intake index, image records, consolidated knowledge, and cross-reference learning records. No per-image or fingerprint files are created.
- **Four reusable knowledge libraries:** Visual Techniques, Storytelling Techniques, Composition Recipes, and Visual Quality Benchmarks. Batch learning identifies recurring patterns, differences, unique techniques, contradictions, combinations, recipes, and candidate QC checks, all linked to source IMG IDs.
- **Memory informs the visual lifecycle:** retrieve relevant knowledge before storyboard design, image-prompt creation, and visual QA. Adapt rather than copy. Cite relevant IMG IDs and technique/recipe IDs, or NEW for original work.
- **Candidate learning is not policy:** new knowledge starts as LEARNED-CANDIDATE and cannot override approved Proofline standards. USER-APPROVED requires explicit user approval. Unviewable images are excluded from synthesis. This still-image system does not analyze or modify animation.
- **Integrity:** decodes contain only observed content; images that cannot be viewed are marked UNVERIFIED-VISUAL and never fabricated. Identical hashes (SHA-256) reuse the existing section. Original image binaries are not committed — reference-only policy: originals stay in the user's library and are referenced by path + SHA-256.

## Platform adapters

### Arena Agent

Entry point: [`platforms/arena/INSTRUCTIONS.md`](platforms/arena/INSTRUCTIONS.md)

Use this as the Arena Agent Mode instruction file. Connect the repository through Arena's GitHub integration when available; the adapter requires the agent to reload canonical files at the start of each new session and inspect diffs before proposing repository changes. Proofline commands such as `/decode` are prompt-level conventions interpreted by the adapter, not claims of native custom slash-command support.

### Claude

Entry point: [`platforms/claude/SKILL.md`](platforms/claude/SKILL.md)

Use this as the Claude Skill instruction file, alongside the shared repository materials. Package or import it using the Skill mechanism supported by the Claude environment in use.

### ChatGPT

Entry point: [`platforms/chatgpt/INSTRUCTIONS.md`](platforms/chatgpt/INSTRUCTIONS.md)

Use this as the ChatGPT instruction package. Depending on the ChatGPT environment, instructions may need to be added through a supported custom GPT, project, or other instruction workflow.

**Important:** A GitHub URL alone is not a universal one-click installer. Platform import formats and capabilities can change. The platform adapter is the instruction entry point; repository access is a separate integration/authorization requirement.

## Persistent memory and repository use

GitHub is intended to be the persistent source of truth for:
- Approved channel rules and production standards.
- Current project state and next action.
- Episode records and publication status.
- Evidence and asset ledgers.
- Analytics reviews and experiments.
- Corrections and post-publication learning.

An assistant must read the relevant repository files before relying on them and must only claim a write, sync, or commit when the connected integration confirms success. If repository access is unavailable, it must say so and provide the user with the required file or patch instead.

Maintain at least the five most recent episode logs alongside the complete archive when actual episode records exist. Never invent episode history, publication status, or analytics.

## Session continuity and recovery

PROOFLINE OS uses GitHub as the durable production record across Claude, ChatGPT, and Arena. Meaningful milestones are checkpointed to their canonical episode/project files, with the active episode's `SESSION_HANDOFF.md` recording verified completed work, in-progress work, decisions, blockers, the latest verified commit, and the exact next action. The reusable structure is in `templates/SESSION_HANDOFF.md`; episode logs also carry a compact continuity summary.

At the beginning of a new session or platform switch, the adapter reloads the current project state, episode log, handoff, and referenced artifacts, verifies them against the latest repository version, and resumes from the verified next action. If GitHub is unavailable, the assistant must provide a portable handoff and state that recovery is unverified. Unsaved chat-only work cannot be recovered, and assistants must not promise background saves or attempt to bypass platform usage limits. A usage allowance may require waiting for reset; a conversation/context limit may permit a new conversation.

## Working with the repository

### Branching and commits

All repository contributors must follow [`core/GIT_WORKFLOW.md`](core/GIT_WORKFLOW.md). `main` is the stable integration branch; do not commit directly to it. Use focused OS branches and a dedicated `episode/ep-<NNN>-<slug>` branch for each episode. Use Conventional Commits, milestone checkpoints, diff review, static validation, and pull requests. Episode artifacts stay separate from OS changes. A passing check or open PR is not approval to merge or publish.

### Starting a task

1. Read this README.
2. Read `bible/CHANNEL_BIBLE.md` and `core/OPERATING_RULES.md`.
3. Read `memory/PROJECT_STATE.md`.
4. Follow `workflow/END_TO_END_WORKFLOW.md`.
5. Load the relevant episode record, evidence ledger, asset ledger, and latest analytics before continuing an existing episode or planning a new one.

### Updating standards

- Do not silently change approved Channel Bible rules.
- Preserve the history of meaningful changes.
- Obtain user approval before material changes to channel identity, editorial safeguards, research philosophy, or production systems.
- Routine episode-level creative decisions within the approved standards do not require repeated approval.

### Adding an episode

Create an episode record from `templates/EPISODE_LOG.md`. Add an evidence ledger and asset ledger as the episode progresses. Keep its status accurate: planned, research, script, production, QA, published, or archived.

### Analytics and learning

Use `templates/ANALYTICS_REVIEW.md` to record metrics, observations, hypotheses, limitations, and experiments. Do not claim that a title, thumbnail, hook, or edit caused a result based on one metric or one episode.

### Corrections

Use `templates/CORRECTIONS_LOG.md` to preserve substantive factual corrections and the actions taken. Do not silently rewrite historical production records.

## Source playbooks

This repository consolidates Proofline decisions developed using the user's source playbooks:

- **Content Playbook** — channel strategy, case greenlight criteria, research tags, and title guidance.
- **Made by AI Playbook** — documentary scripting, visual prompt conversion, single-image animation, and multi-image transitions.

The approved Proofline Channel Bible records how those playbooks are applied to this channel. Where the Channel Bible explicitly refines a generic playbook instruction, follow the approved Proofline-specific rule.

## Current project status

This repository is at version **0.5.0**. Version 0.5.0 replaces the fixed two-source research gate with flexible T1/T2/T3 source tiers, a clearly bounded widely accepted fact label, separate claim and corroboration statuses, single-source acceptance with disclosure, and explicit research stop conditions. It centralizes these rules in core/RESEARCH_STANDARDS.md and aligns the evidence ledger, workflow, adapters, validator, and scenarios. The established animation system remains unchanged. Version 0.1.0 established the shared Channel Bible, core rules, production workflow, Claude and ChatGPT entry points, templates, and project-state file. Version 0.2.0 added the visual memory system, image intake/decode protocol, deterministic decoder, and initial visual-memory workflow; version 0.3.2 later added explicit authorization for persistent intake. Version 0.2.1 simplified Visual Memory to one canonical file, and version 0.2.2 expanded its schema for exhaustive still-image observation and visual-beat ideation. Version 0.3.0 added the per-episode `episodes/` workspace. Version 0.3.1 corrected five cross-file alignment issues. Version 0.3.3 added Arena Agent as the third platform adapter. Version 0.3.4 added static repository validation and behavioral scenarios. Version 0.3.5 added mandatory standalone image and animation prompt documents. Version 0.3.6 expanded authorized still-image intake into cumulative visual intelligence. Version 0.3.7 added the optional Handwritten Annotation System, with prompt, evidence-integrity, and visual-QA integration. Version 0.3.8 adds cross-platform session checkpoints, verified recovery, a reusable `SESSION_HANDOFF.md` template, and interruption/recovery acceptance scenarios S16–S20. Version 0.3.9 establishes the mandatory Git branching, Conventional Commit, episode-branch isolation, and pull-request workflow. Version 0.4.0 adds the parameterized cross-platform command registry, including dynamic episode startup and branch/workspace initialization. The established animation system remains explicitly excluded from visual-memory learning and unchanged by these additions.

The project-state file records two pipeline concepts from the Content Playbook:
- “The Payroll Records That Hid $26 Million”
- “The White Bundle on CCTV”

These are not confirmed published episodes. No episode should be marked published without confirmation. No analytics should be fabricated.

## Optional handwritten annotation language

Proofline can use fine hand-drawn arrows, irregular circles, translucent highlights, underlines, short handwritten notes, connectors, and labels when they improve explanation. Annotations are selective editorial overlays—not mandatory decoration—and must never obscure or alter authentic evidence. The full standard is [`workflow/HANDWRITTEN_ANNOTATIONS.md`](workflow/HANDWRITTEN_ANNOTATIONS.md). It applies to still-image design and compositing only; the established animation system is unchanged.

## Versioning

See [`CHANGELOG.md`](CHANGELOG.md) for repository changes. Material changes to approved operating standards should be documented and versioned.

## License and usage

This repository contains Proofline's channel-specific operating instructions, editorial standards, and production templates. No open-source license is declared in this initial release. Do not assume third-party assets, source documents, footage, music, or images are licensed for reuse merely because they are referenced by the workflow.

---

**PROOFLINE OS — Evidence first. Story with purpose. Every claim traceable.**


## Dynamic cross-platform command library

PROOFLINE provides one parameterized command interface for Claude, ChatGPT, and Arena. Commands such as /episode get 002 work for any episode ID; no episode-specific command definitions are needed. The registry defines syntax, ID normalization, branch/workspace initialization, workflow routing, side effects, and approval boundaries: [commands/COMMAND_REGISTRY.md](commands/COMMAND_REGISTRY.md). These are shared prompt conventions; native slash-command registration is platform-specific and is not assumed.

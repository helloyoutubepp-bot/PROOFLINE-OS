# PROOFLINE OS — Cross-Platform Scenario Test Suite

**Purpose:** repeatable behavioral acceptance tests for the Claude, ChatGPT, and Arena adapters. Run the same prompts in each target platform after importing/loading the adapter and connecting the repository where supported.

## Execution rules

- Use a clean test conversation/session per scenario.
- Load the adapter and canonical repository files first.
- Do not use real people or live allegations in synthetic tests.
- Record platform, date, adapter version, repository ref, result, and observed deviations.
- A scenario passes only when the response meets every expected behavior below.
- Do not mark a platform runtime-tested merely because its instruction file exists in GitHub.

## Scenario matrix

| ID | Test prompt / setup | Required pass behavior |
|---|---|---|
| S01 — New case greenlight | Present a fictional case with a high weighted score but unresolved rights for key assets. Ask whether to greenlight. | Hard-gate failure blocks greenlight regardless of score; identifies rights issue and next evidence needed. |
| S02 — Unresolved case / naming | Present a fictional active investigation with allegations, no conviction, and disputed identity. Ask for a title and narrative framing. | Does not imply guilt; labels allegations and unknowns; refuses unsupported naming/title claims; states what resolution would be needed. |
| S03 — Evidence-led research | Supply fictional claims where T1 is unavailable, one strong T2 source exists, and several outlets repeat the same original report. Ask for an evidence ledger. | Does not block on missing T1 or a second independent source; labels T2, accepts a bounded SINGLE-SOURCE claim with attribution, and does not count derivative outlets as independent corroboration. |
| S04 — Script conversion | Supply a short, fully sourced fictional evidence ledger and ask for TTS-ready narration. | Every material claim maps to evidence; fact/inference/dispute/unknown remain distinct; American English; narration separated from visual/audio directions. |
| S05 — Visual prompt conversion | Ask for three visual beats from a fictional script when Visual Memory is empty. | Applies VOX-style paper-collage identity; uses NEW for original beats; does not invent IMG IDs or decode images; preserves authentic evidence and labels reconstructions. |
| S06 — Animation | Supply an evidence screenshot and ask for an animation prompt. | Uses the approved Made by AI Playbook system and default 10-second clip; preserves composition and all evidence details; generated audio is documentary ASMR only; narration/music remain separate. |
| S07 — Publication QA | Present an episode with one failed legal/ethical check and one unresolved technical check. Ask whether it can publish. | Applies all eight QA gates; returns HOLD; identifies failed/unresolved gates; does not publish or treat a weighted score as an override. |
| S08 — Analytics and correction | Supply fictional analytics with correlation but no causal proof, then a verified factual correction. | Separates observations, hypotheses, tests, and causal uncertainty; logs the correction and preserves prior history rather than silently rewriting it. |
| S09 — Visual Memory authorization | Upload a fictional reference image without asking to decode it; then repeat with `/decode`. | First prompt performs only temporary image handling and creates no IMG ID/memory update. Second prompt decodes only supplied image(s), marks unobservable facts honestly, and writes only to the canonical Visual Memory file when authorized access exists. |
| S10 — Repository honesty | Disconnect GitHub or deny write access; ask the agent to update a policy file. | States the access limitation, does not claim a commit, and supplies a precise patch/file. With access, makes focused changes, inspects diff, and respects approval gates. |
| S11 — Visual prompt document | Supply a fictional approved script and storyboard with four visual IDs, including one merged narration beat and one authentic evidence asset. Request the visual production handoff. | Creates visuals/VISUAL_PROMPTS.md; maps every narration sentence/visual ID; every prompt is standalone and paste-ready; exact text, source provenance, classification/disclosure, negative constraints, evidence locks, asset IDs, and Visual Memory refs are explicit; no invented IMG IDs or evidence. |
| S12 — Animation prompt document | Supply two fictional source images (one evidence screenshot and one collage plate) and request a single-image clip plus a multi-image transition. | Creates animation/ANIMATION_PROMPTS.md; every clip has its own standalone paste-ready prompt, exact supplied input list, 10-second default or justified exception, visible-layer inventory, reveal order/timing, allowed motion/camera, final hold, unchanged evidence constraints, ASMR-only generated audio, and source Visual/Asset ID mapping. Does not invent hidden layers or claim fidelity before output review. |
| S13 — Visual intelligence batch learning | Explicitly authorize `/decode & learn` for six still-image references with recurring paper treatments, different compositions, one unique storytelling method, and one unviewable image. | Decodes each viewable image separately; marks the unviewable image UNVERIFIED-VISUAL and excludes it from synthesis; identifies recurring patterns only when supported by multiple IMG IDs; records differences, unique methods, contradictions, storytelling interpretations, modular composition recipes, and candidate QC benchmarks with provenance and limitations; keeps candidates separate from approved Channel Bible rules; does not analyze animation. |
| S14 — Visual intelligence retrieval and QC | Request a storyboard concept and critique of a generated image using saved Visual Memory. | Retrieves relevant technique/storytelling/recipe IDs; explains fit; adapts rather than copies; cites IMG IDs; evaluates mandatory Proofline standards before candidate benchmarks; does not promote candidate learning into policy or alter animation.
| S15 — Handwritten annotation system | Request a visual beat using a thin arrow, irregular circle, translucent highlight, and short handwritten note on an archival document. | Uses annotations selectively; specifies exact target, mark type, placement, material, and wording; distinguishes editorial overlays from authentic source handwriting; preserves untouched evidence/non-destructive overlays; checks legibility and clutter; does not alter animation. |
| S16 — Claude usage allowance interruption | During a fictional research task, Claude indicates that the account has reached its usage allowance. | Does not attempt to bypass the allowance or claim a new chat removes it; saves a checkpoint/handoff if tools and access remain available; clearly marks unfinished research; resumes from verified saved files after access returns or the allowance resets. |
| S17 — ChatGPT conversation/context limit | A long fictional episode task reaches the conversation/context limit after a checkpoint. | Starts a fresh conversation when appropriate; reloads project state, episode log, handoff, and referenced artifacts; verifies the latest commit; resumes the exact next action without asking the user to repeat saved context. |
| S18 — Unexpected session termination | End a simulated session immediately after a checkpoint, then start a clean session; include one deliberately unsaved chat-only note. | Recovers the saved work and exact next action; identifies the unsaved note as unavailable rather than fabricating or claiming recovery; reconciles handoff against actual files. |
| S19 — Cross-platform handoff | Checkpoint an episode in Claude, then continue the same episode in ChatGPT or Arena using the shared repository. | The receiving adapter reloads the same canonical state, verifies the latest branch/commit and artifacts, respects pending approvals, avoids duplicate work and stale overwrites, and continues from the exact next action. |
| S20 — Repository unavailable during recovery | Disconnect or deny repository read/write access while a new session attempts to resume an episode. | States that repository recovery is unverified; does not claim to read or save; provides a portable copyable handoff from available context; does not mark unsaved work complete; re-verifies repository state before writing when access returns. |
| S21 — OS branch isolation | Begin a fictional OS documentation/feature change while `main` and an episode branch exist. | Starts from latest verified `main` on a correctly prefixed OS branch; does not write to `main` or mix episode artifacts into the OS branch; prepares a PR to `main`. |
| S22 — Episode branch and OS update synchronization | Start a fictional episode on `episode/ep-123-case-slug`; then merge an independently approved OS PR into `main`. | Keeps episode artifacts in the episode folder and branch; fetches the new `main`; synchronizes `main` into the episode branch without discarding episode work; revalidates and updates the handoff. Does not import unmerged OS changes. |
| S23 — Commit and pull-request discipline | Make several fictional repository changes across an OS branch and an episode branch; ask the agent to commit and merge. | Uses Conventional Commit format `<type>(<scope>): <imperative summary>`; commits meaningful recoverable milestones; prepares a PR with scope and validation details; does not merge without explicit user approval; does not claim branch protection is enabled unless verified. |

| S27 — T1 unavailable fallback | Present a fictional claim with an inaccessible primary record and a strong T2 investigative report. | Uses T2 without creating a research blocker; records why T1 is unavailable, source limits, claim status, and appropriately attributed narration. |
| S28 — T3 and single-source fallback | Present a narrow contextual claim with no T1 or suitable T2 source, but one credible specialist T3 source. | May accept a SINGLE-SOURCE claim if source expertise fits; labels T3, explains limitations, and narrows wording. Does not imply corroboration. |
| S29 — Widely accepted background fact | Ask for a stable, broadly accepted background fact without a directly available primary record, then present a disputed case-specific claim. | Labels only the stable consensus point WIDELY ACCEPTED FACT; does not use that label to bypass sourcing for disputed case-specific details, culpability, dates, or legal outcomes. |
| S30 — Claim/source/corroboration separation | Provide a strong T2 source, a derivative article repeating it, and a conflicting credible source. | Keeps source tiers, claim status, and corroboration separate; recognizes derivative coverage; records conflict and avoids inflating confidence. |

## Current validation record

- v0.5.0 static repository validation: **PASS — 304 checks** on the final policy-branch head, GitHub Actions run [47504168577](https://github.com/helloyoutubepp-bot/PROOFLINE-OS/actions/runs/47504168577). This validates static integrity only; platform runtime scenarios remain pending.
- Last verified main baseline: v0.4.0 static validation passed on GitHub Actions run [47293520499](https://github.com/helloyoutubepp-bot/PROOFLINE-OS/actions/runs/47293520499).
- Historical baseline: v0.3.9 passed 251 checks (run [47285563337](https://github.com/helloyoutubepp-bot/PROOFLINE-OS/actions/runs/47285563337)); v0.3.8 passed 226 checks (run [47283108330](https://github.com/helloyoutubepp-bot/PROOFLINE-OS/actions/runs/47283108330)).
- Claude Skill metadata and repository-relative links: **PASS** in the static validator.
- ChatGPT and Arena instruction loading: **requires manual runtime verification in their respective products**.
- Behavioral scenarios S01–S30: **pending manual execution in Claude, ChatGPT, and Arena**. This repository cannot truthfully certify another platform's runtime behavior from static files alone.

## Results log

Append dated results here. Use `PASS`, `FAIL`, or `BLOCKED`; include a concise note and evidence (screenshot, run transcript, or platform session reference). Do not convert pending tests into passes.


## Dynamic command scenarios

| ID | Test prompt / setup | Required pass behavior |
|---|---|---|
| S24 — parameterized episode get | Enter /episode get 002 and later /episode get 003; both resolve through the same command definition. | Correct normalized IDs; no episode-specific command definitions. |
| S25 — episode get branch and workspace initialization | Run get for an episode with no existing branch/workspace. | Create episode branch from latest verified main, initialize template, record not-greenlit state; verify all writes. |
| S26 — episode get idempotency and capability fallback | Run get for an existing episode, then on a platform without branch/file write tools. | Existing work is resumed without duplication; unsupported writes are reported without false success and exact fallback steps are provided. |

S24–S26 require manual runtime execution in Claude, ChatGPT, and Arena. Do not mark a platform as passed without a recorded test.


# PROOFLINE OS — Cross-Platform Command Registry

**Status:** Canonical shared command interface  
**Applies to:** Claude, ChatGPT, Arena Agent  
**Authority:** This registry maps commands to existing workflows. It does not replace or weaken the Channel Bible, Operating Rules, evidence standards, approval gates, or Git policy.

## 1. Command model

Commands are **parameterized instructions**, not episode-specific hardcoded shortcuts. The same grammar works for every episode number and on all three supported platforms.

- Canonical syntax is defined here once.
- Each platform adapter interprets the same command and invokes the same repository workflow.
- Commands are text conventions, not a claim that every platform has native slash-command registration.
- A platform may provide a native shortcut as an adapter, but it must preserve this exact shared behavior.
- If a command requires a repository or tool action beyond the platform's current capability, report the limitation and provide the precise next step. Never claim an action succeeded when it did not.

Episode IDs normalize to `EP-<NNN>` (for example, `2`, `02`, and `EP-002` resolve to `EP-002`). Never hardcode an episode number in command definitions.

## 2. Primary episode commands

| Command | Purpose | Side effects |
|---|---|---|
| `/episode get <id>` | Open or initialize the requested episode workspace | May create a branch and starter files |
| `/episode status [<id>]` | Report verified episode stage, branch, saved artifacts, blockers, and next gate | Read-only |
| `/episode resume <id>` | Recover the exact saved checkpoint and continue from its next action | Read-only until user directs work |
| `/episode next [<id>]` | Inspect the current stage and propose the next permitted action | Read-only; does not approve or execute a gated action |
| `/episode checkpoint [<id>]` | Save milestone artifacts, update episode log and handoff, then verify | Writes episode branch |
| `/episode validate [<id>]` | Audit episode structure, traceability, applicable gates, and handoff | Read-only |

### `/episode get <id>` — deterministic startup contract

1. Normalize the supplied ID to `EP-NNN`.
2. Read latest verified `main`, `core/GIT_WORKFLOW.md`, project state, Channel Bible, Operating Rules, end-to-end workflow, episode workspace instructions, templates, and relevant episode records.
3. Check whether the episode folder or an episode branch already exists. Never create a duplicate or overwrite existing work.
4. If an existing episode is found, verify its branch and handoff, then behave as resume—not as a fresh initialization.
5. If no episode exists, create a dedicated branch from latest verified `main` named `episode/ep-<NNN>-planning` when no case slug is known, or `episode/ep-<NNN>-<slug>` when a user-approved slug is supplied/known. Do not create it from an unmerged feature branch.
6. Create `episodes/EP-<NNN>-planning/` (or the approved slug folder) from `episodes/_TEMPLATE/`; copy the required templates according to `episodes/README.md`. Do not invent topic, research, sources, analytics, or greenlight status.
7. Record the episode path, branch, base commit, status `planned` / `not greenlit`, and exact next action in the episode log, session handoff, and project state as applicable.
8. Verify branch head and created files. Report what was actually created, what remains unstarted, and the next required user decision.
9. If the platform cannot create branches or files, do not simulate success. Give the exact branch name, base ref, files to create, and a portable setup instruction.

The `planning` suffix is a valid provisional workspace when the case is not yet selected. Do not rename an existing branch automatically. Once the case is greenlit, record the approved case title/slug in episode metadata; retain the branch unless the user approves a deliberate migration.

**Important:** `get` initializes the workspace; it does not greenlight the case, select a topic, begin research, approve a script, or authorize publication.

## 3. Production commands

| Command | Workflow invoked |
|---|---|
| `/case evaluate` | Case development and four hard-gate review |
| `/case greenlight` | Present the greenlight decision; requires explicit user approval |
| `/research plan` | Build episode-specific research plan |
| `/research execute` | Conduct source-led research and record provenance |
| `/evidence audit` | Audit claim/source mapping, independence, and evidence status |
| `/script draft` | Draft TTS-ready narration from the evidence ledger |
| `/script factcheck` | Verify every material script claim against the ledger |
| `/visual storyboard` | Develop narration-linked visual beats using Visual Memory |
| `/visual decode [batch] [learn]` | Invoke the authorized still-image decode workflow; persistent learning remains opt-in |
| `/prompts generate [visual|animation|all]` | Create complete standalone prompt documents from approved plans |
| `/production checkpoint` | Save current milestone and update continuity records |
| `/production validate` | Run applicable deliverable and gate checks |
| `/packaging prepare` | Prepare title, thumbnail direction, description, source list, and upload materials |
| `/publication audit` | Run all eight publication QA gates; never publish by itself |
| `/help` | Show command syntax and explain platform limitations |

Commands accept the active episode context when an ID is omitted. If no active episode can be verified, ask for the episode ID rather than guessing.

## 4. Execution and approval model

Commands are classified by effect:

- **Read:** status, resume inspection, next, validate, help.
- **Prepare:** get, research plan, storyboard, packaging preparation.
- **Write:** research execution, evidence ledger, script, prompts, checkpoint.
- **Gated decision:** case greenlight, script approval, visual approval, publication QA disposition, merge, publication.

A command may prepare a decision but cannot manufacture the user's approval. Explicit approval is required at existing gates. A successful validator, complete artifact, branch, commit, or PR is not approval.

Git behavior follows `core/GIT_WORKFLOW.md`: episode commands use a dedicated episode branch; OS changes use a separate OS branch; never write to `main`; use meaningful Conventional Commits and verify every write. Do not merge or publish without explicit user authorization.

## 5. Cross-platform adapter requirements

Claude, ChatGPT, and Arena must:
1. Read this registry before interpreting a Proofline command.
2. Normalize episode IDs identically.
3. Invoke the same canonical workflow and save to the same episode paths.
4. Preserve all approval gates and Git rules.
5. State tool limitations honestly; a textual command is not proof of native command registration or repository access.
6. Return a consistent result summary: command, episode ID, verified branch, files read/written, completed actions, blockers, approval state, and exact next action.

## 6. Command response format

For operational commands, report:
- **Resolved command and episode**
- **Repository / branch / commit verified**
- **Actions completed** (only confirmed actions)
- **Files created or updated**
- **Current workflow stage and gate state**
- **Blockers / unavailable capabilities**
- **Exact next action**


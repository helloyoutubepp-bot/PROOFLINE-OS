# PROOFLINE OS — Git Branching & Commit Convention

**Status:** Mandatory repository workflow  
**Canonical base:** `main`  
**Applies to:** Claude, ChatGPT, Arena Agent, and human contributors

This policy governs repository changes only. It does not alter episode editorial gates, evidence standards, approval requirements, or publication decisions.

## 1. Core rules

1. `main` is the stable, reviewable source of truth. Do not use it as an active workspace and do not commit or push directly to it.
2. Every change starts from the latest verified `main` and is made on a focused working branch.
3. Every change intended for `main` is submitted through a pull request (PR).
4. Inspect the complete diff and run the repository validator before requesting review.
5. A commit, successful test, or open PR is not user approval. Do not merge a PR or publish a release without the user's explicit approval.
6. Never force-push, rewrite shared history, or overwrite concurrent work. Do not delete or rename existing branches as part of adopting this convention.
7. If the repository state, branch head, or file version is uncertain, fetch it again before writing.

## 2. Branch naming

Use lowercase kebab-case and one of these prefixes:

| Prefix | Use | Example |
|---|---|---|
| `feature/` | New OS capability or behavior | `feature/session-recovery` |
| `fix/` | Correct an OS defect | `fix/episode-log-links` |
| `docs/` | Documentation or policy alignment | `docs/git-branching-commit-conventions` |
| `refactor/` | Internal restructuring without intended behavior change | `refactor/validator-checks` |
| `test/` | Tests or validation-only changes | `test/session-recovery-cases` |
| `chore/` | Maintenance, tooling, dependency or repository housekeeping | `chore/update-tooling` |
| `episode/` | One episode's production artifacts | `episode/ep-002-case-slug` |
| `release/` | Explicitly approved release preparation | `release/v0.5.0` |

Branch names must describe one coherent task. Keep them short, stable, and specific. Do not include spaces, personal names, dates, or temporary session identifiers.

Existing branches using older prefixes (including `feat/` and `arena/`) are legacy branches. Do not rename, delete, or reinterpret them automatically. Use the canonical prefixes above for new branches.

## 3. OS development workflow

1. Fetch the latest `main` and verify its head.
2. Create one focused branch using the table above.
3. Make the smallest coherent set of changes. Keep unrelated features and episode assets out of the branch.
4. Commit meaningful, reviewable milestones using the commit convention below.
5. Run `python3 tools/validate_repo.py` and any relevant tests. Report unavailable checks honestly.
6. Review the diff for contradictions, broken links, stale version references, accidental deletions, secrets, and unintended files.
7. Open a PR targeting `main`. Include purpose, scope, changed files, validation results, risks, and any approval required.
8. Wait for explicit user approval before merging. After merge, verify the resulting `main` head and update project state/changelog when the change warrants a versioned release.

## 4. Episode production workflow

1. At the episode's authorized start, branch from the latest verified `main` using `episode/ep-<NNN>-<slug>` (for example, `episode/ep-002-case-slug`).
2. Keep all episode-specific research, evidence ledgers, scripts, visual plans, prompts, asset records, handoffs, and publication records inside that episode's `episodes/EP-<NNN>-<slug>/` folder.
3. Do not mix episode artifacts into OS feature/fix branches. Do not change shared OS policy from an episode branch without a separate OS change branch and PR.
4. Commit meaningful production checkpoints as work becomes recoverable. Update the episode log and `SESSION_HANDOFF.md` at the existing continuity milestones.
5. Keep the episode branch and its PR open during production if a reviewable cross-platform record is useful. The PR may remain a draft until the episode artifacts are ready for final repository review.
6. After episode QA and the user's approval of the repository change, merge the episode PR into `main`. Publication remains separately blocked until all eight publication QA gates pass and the user authorizes publication.
7. The episode folder and its records remain in `main` after merge. The branch is a working lane, not the permanent archive.

## 5. Keeping an episode branch aligned with OS updates

When an OS change is merged into `main` while an episode branch is active:

1. Verify the OS PR has actually merged and fetch the new `main` head.
2. Merge the updated `main` into the episode branch (or use another non-destructive, history-preserving method approved for that repository).
3. Resolve conflicts by preserving both the approved OS change and episode work; never choose a side wholesale without inspecting the affected content.
4. Re-run validation and verify the episode handoff against the resulting branch head.
5. Do not copy unmerged OS changes into the episode branch as if they were approved policy.

An episode branch must not silently redefine the Channel Bible or shared operating rules.

## 6. Commit message convention

Use **Conventional Commits**:

```text
<type>(<scope>): <imperative summary>
```

- Use lowercase type and scope; use a concise imperative summary.
- Aim for a summary of 72 characters or fewer.
- Use a scope that identifies the affected area or episode.
- Explain motivation, behavior, and relevant caveats in the body when the subject is not self-evident.
- Add `BREAKING CHANGE: <description>` in the footer when a change is intentionally incompatible.
- Do not use vague messages such as `update`, `changes`, `fix stuff`, or `final`.

Allowed types:

| Type | Meaning |
|---|---|
| `feat` | Add user-visible capability or behavior |
| `fix` | Correct faulty behavior or content |
| `docs` | Documentation-only change |
| `refactor` | Restructure without intended behavior change |
| `test` | Add or change tests |
| `chore` | Maintenance or repository housekeeping |
| `perf` | Performance improvement |
| `build` | Build/dependency tooling |
| `ci` | Continuous-integration configuration |

Examples:

```text
feat(core): add verified session recovery
fix(workflow): correct episode stage mapping
docs(platforms): align startup instructions
test(repo): cover episode branch isolation
chore(tools): update static validator
feat(episode-002): add verified source inventory
docs(episode-002): checkpoint research handoff
```

For episode commits, use an episode scope such as `episode-002` and choose the type that accurately describes the artifact. Do not use `feat` merely because a research or script file is new.

## 7. Checkpoint and history discipline

- Commit coherent, recoverable milestones—not every tiny edit and not one giant end-of-session dump.
- A checkpoint commit must contain the actual saved artifact and any corresponding episode log/handoff update.
- Never mark a handoff item completed until the file is committed and verified on the working branch.
- Preserve meaningful commit history. Do not amend or rebase commits already shared with another agent or contributor.
- Do not commit secrets, credentials, private personal data, unlicensed source media, or original reference-image binaries. Follow the repository's reference-only image policy.
- Commit history records repository changes; it does not replace evidence provenance, approval records, or the episode handoff.

## 8. Pull request standard

Every PR must state:

- **Purpose:** what problem or production milestone it addresses.
- **Scope:** what is and is not changed.
- **Files:** principal files/folders affected.
- **Validation:** commands/checks run and exact outcomes; list checks not run.
- **Alignment:** contradictions checked and any remaining caveats.
- **Approval:** decisions still awaiting the user.
- **Episode PRs:** episode ID, current stage, handoff location, and gate status; do not imply publication approval.

Keep PRs focused. Split unrelated OS changes from episode work. Do not merge merely because CI passes.

## 9. Recovery and cross-platform safety

Before any write from Claude, ChatGPT, or Arena:

- Verify the repository, current branch, latest branch head, and target file version.
- Use the same branch/commit rules; platform choice does not change repository policy.
- Reconcile concurrent commits before updating files.
- Inspect the resulting diff and confirm the commit/PR operation actually succeeded.
- Record the latest verified branch and commit in the episode handoff.
- If branch creation, writes, tests, or PR operations are unavailable, say exactly what could not be completed; never claim synchronization that did not happen.

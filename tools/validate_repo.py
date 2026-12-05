#!/usr/bin/env python3
"""Static integrity checks for PROOFLINE OS. Uses only the Python standard library."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = [
    "README.md", "CHANGELOG.md", "commands/COMMAND_REGISTRY.md", "bible/CHANNEL_BIBLE.md",
    "core/OPERATING_RULES.md", "core/GIT_WORKFLOW.md", "core/RESEARCH_STANDARDS.md", "workflow/END_TO_END_WORKFLOW.md",
    "workflow/IMAGE_INTAKE_AND_VISUAL_MEMORY.md", "workflow/VISUAL_INTELLIGENCE_LEARNING.md", "workflow/HANDWRITTEN_ANNOTATIONS.md",
    "memory/PROJECT_STATE.md", "memory/visual/VISUAL_MEMORY.md",
    "platforms/claude/SKILL.md", "platforms/chatgpt/INSTRUCTIONS.md",
    "platforms/arena/INSTRUCTIONS.md", "templates/IMAGE_DECODE.md",
    "templates/PUBLICATION_QA.md", "templates/VISUAL_PROMPTS.md",
    "templates/ANIMATION_PROMPTS.md", "templates/SESSION_HANDOFF.md", "episodes/README.md",
    "tools/decode_images.py",
]
ADAPTERS = [
    "platforms/claude/SKILL.md",
    "platforms/chatgpt/INSTRUCTIONS.md",
    "platforms/arena/INSTRUCTIONS.md",
]
CASE_GATES = [
    "rights/access for key assets has a defensible plan",
    "resolution supports responsible naming",
    "no unsupported title claim",
]
QA_GATES = [
    "factual accuracy", "source integrity", "narrative quality",
    "visual integrity", "audio quality", "packaging",
    "legal and ethical review", "technical delivery",
]

errors = []
checks = 0

def check(condition, message):
    global checks
    checks += 1
    if not condition:
        errors.append(message)

def read(rel):
    path = ROOT / rel
    return path.read_text(encoding="utf-8") if path.is_file() else ""

for rel in REQUIRED_FILES:
    check((ROOT / rel).is_file(), f"Missing required file: {rel}")

# Claude Skill metadata must be valid, bounded YAML front matter with required fields.
claude = read(ADAPTERS[0])
front = re.match(r"^---\n(.*?)\n---\n", claude, re.S)
check(front is not None, "Claude SKILL.md is missing YAML front matter.")
if front:
    meta = front.group(1)
    check(bool(re.search(r"(?m)^name:\s*[a-z0-9-]+\s*$", meta)),
          "Claude Skill metadata needs a lowercase hyphenated name.")
    check(bool(re.search(r"(?m)^description:\s*\S", meta)),
          "Claude Skill metadata needs a non-empty description.")

# Every adapter must preserve the same non-negotiable policy.
for rel in ADAPTERS:
    content = read(rel).lower()
    for gate in CASE_GATES:
        check(gate in content, f"{rel} missing case-selection gate: {gate}")
    for gate in QA_GATES:
        check(gate in content, f"{rel} missing pre-publication QA gate: {gate}")
    for phrase in [
        "visual memory authorization gate", "research_standards.md",
        "t1", "t2", "t3", "single-source", "american english", "tts",
        "netflix crime-documentary-inspired",
        "made by ai playbook", "core/operating_rules.md",
        "visual_prompts.md", "animation_prompts.md",
        "ready-to-paste", "standalone", "storytelling methods", "composition recipes", "visual quality", "decode & learn", "handwritten annotations",
    ]:
        check(phrase in content, f"{rel} missing shared requirement: {phrase}")
    check("/decode batch" in content and "/decode" in content,
          f"{rel} missing explicit decode command conventions.")
    check("/decode & learn" in content,
          f"{rel} missing cross-reference visual learning command.")
    check("animation" in content and "does not" in content,
          f"{rel} missing animation-learning exclusion.")

# Prompt-document contract must be enforced by the shared workflow and Channel Bible.
workflow = read("workflow/END_TO_END_WORKFLOW.md").lower()
bible = read("bible/CHANNEL_BIBLE.md").lower()
for phrase in ["visual_prompts.md", "animation_prompts.md", "ready-to-paste", "standalone"]:
    check(phrase in workflow, f"Workflow missing prompt-document requirement: {phrase}")
    check(phrase in bible, f"Channel Bible missing prompt-document requirement: {phrase}")
scenarios = read("tests/SCENARIO_TESTS.md").lower()
check("s11 — visual prompt document" in scenarios, "Missing S11 visual prompt document scenario.")
check("s12 — animation prompt document" in scenarios, "Missing S12 animation prompt document scenario.")
check("s13 — visual intelligence batch learning" in scenarios, "Missing S13 visual intelligence batch-learning scenario.")
check("s14 — visual intelligence retrieval and qc" in scenarios, "Missing S14 visual intelligence retrieval/QC scenario.")
check("s15 — handwritten annotation system" in scenarios, "Missing S15 handwritten annotation scenario.")
check("behavioral scenarios s01–s30" in read("memory/PROJECT_STATE.md").lower(), "Project state has stale behavioral scenario coverage.")
check("behavioral scenarios s01–s30" in scenarios, "Scenario validation record has stale scenario coverage.")
for scenario in [
    "s16 — claude usage allowance interruption",
    "s17 — chatgpt conversation/context limit",
    "s18 — unexpected session termination",
    "s19 — cross-platform handoff",
    "s20 — repository unavailable during recovery",
]:
    check(any(line.startswith("| " + scenario) for line in scenarios.splitlines()),
          f"Scenario matrix row missing or outside table: {scenario}")
readme = read("README.md")
changelog = read("CHANGELOG.md")
version_match = re.search(r"(?m)^## (\d+\.\d+\.\d+) —", changelog)
check(version_match is not None, "Changelog has no parseable current version entry.")
if version_match:
    current_version = version_match.group(1)
    check(f"version-{current_version}-informational" in readme, "README version badge does not match current changelog version.")
    check(f"This repository is at version **{current_version}**." in readme, "README current version does not match changelog.")
check(read("CHANGELOG.md").lstrip().startswith("# Changelog"), "Changelog heading must precede release entries.")
check("s01–s14" not in read("memory/PROJECT_STATE.md").lower(), "Project state contains stale S01–S14-only coverage.")
research_standards = read("core/RESEARCH_STANDARDS.md").lower()
for phrase in ["t1 is preferred, not mandatory", "t1", "t2", "t3", "widely accepted fact", "single-source", "derivative coverage only", "research loop"]:
    check(phrase in research_standards, f"Canonical research standards missing: {phrase}")
legacy_gate = "at least two " + "independent sources for each key claim"
for rel in ["bible/CHANNEL_BIBLE.md", "workflow/END_TO_END_WORKFLOW.md", "platforms/claude/SKILL.md", "platforms/chatgpt/INSTRUCTIONS.md", "platforms/arena/INSTRUCTIONS.md", "README.md"]:
    check(legacy_gate not in read(rel).lower(), f"Obsolete two-source hard gate remains in {rel}.")

visual_memory = read("memory/visual/VISUAL_MEMORY.md").lower()
for phrase in ["visual technique library", "storytelling technique library", "composition recipe library", "visual quality benchmarks", "learning status register", "handwritten arrows", "translucent highlights"]:
    check(phrase in visual_memory, f"Visual Memory missing learning shelf: {phrase}")
annotation_protocol = read("workflow/HANDWRITTEN_ANNOTATIONS.md").lower()
for phrase in ["thin arrows", "circles and loops", "highlights", "authentic evidence", "relationship to animation"]:
    check(phrase in annotation_protocol, f"Handwritten annotation protocol missing: {phrase}")
visual_prompts = read("templates/VISUAL_PROMPTS.md").lower()
for phrase in ["handwritten annotation specification", "exact handwritten wording", "protected evidence"]:
    check(phrase in visual_prompts, f"Visual prompt template missing annotation field: {phrase}")
decode_template = read("templates/IMAGE_DECODE.md").lower()
for phrase in ["layer h — storytelling", "layer i — reusable techniques", "layer j — visual quality", "do not analyze animation"]:
    check(phrase in decode_template, f"Image decode template missing: {phrase}")
learning_protocol = read("workflow/VISUAL_INTELLIGENCE_LEARNING.md").lower()
for phrase in ["cross-reference learning", "composition recipes", "visual quality benchmarks", "does not inspect, infer, store"]:
    check(phrase in learning_protocol, f"Visual intelligence protocol missing: {phrase}")

# Session continuity must be available and consistent across all adapters.
for rel in ADAPTERS:
    content = read(rel).lower()
    for phrase in ["checkpoint", "handoff", "usage limits", "exact next action"]:
        check(phrase in content, f"{rel} missing session continuity requirement: {phrase}")
handoff_template = read("templates/SESSION_HANDOFF.md").lower()
for phrase in ["verified work completed", "work in progress", "decisions and approvals", "exact next action", "recovery verification"]:
    check(phrase in handoff_template, f"Session handoff template missing: {phrase}")
episode_log = read("templates/EPISODE_LOG.md").lower()
check("## session continuity" in episode_log, "Episode log template missing session continuity fields.")
workflow_continuity = read("workflow/END_TO_END_WORKFLOW.md").lower()
for phrase in ["session continuity and recovery", "meaningful milestones", "portable, copyable handoff", "exact next action"]:
    check(phrase in workflow_continuity, f"Workflow missing session continuity requirement: {phrase}")
scenarios = read("tests/SCENARIO_TESTS.md").lower()
for scenario in [
    "s16 — claude usage allowance interruption",
    "s17 — chatgpt conversation/context limit",
    "s18 — unexpected session termination",
    "s19 — cross-platform handoff",
    "s20 — repository unavailable during recovery",
]:
    check(scenario in scenarios, f"Missing session continuity scenario: {scenario}")
check("behavioral scenarios s01–s30" in read("memory/PROJECT_STATE.md").lower(),
      "Project state has stale behavioral scenario coverage.")
check("behavioral scenarios s01–s30" in scenarios,
      "Scenario validation record has stale behavioral scenario coverage.")

# Prompt templates must expose explicit copy-ready blocks and evidence safeguards.
visual_template = read("templates/VISUAL_PROMPTS.md").lower()
animation_template = read("templates/ANIMATION_PROMPTS.md").lower()
for phrase in ["ready-to-paste image prompt", "narration-to-visual coverage map", "negative prompt", "evidence", "classification"]:
    check(phrase in visual_template, f"Visual prompt template missing: {phrase}")
for phrase in ["ready-to-paste animation prompt", "clip inventory", "timing map", "source composition lock", "documentary asmr"]:
    check(phrase in animation_template, f"Animation prompt template missing: {phrase}")


# Git workflow must be canonical, referenced, and covered by behavioral scenarios.
git_workflow = read("core/GIT_WORKFLOW.md").lower()
for phrase in [
    "do not commit or push directly to it", "episode/ep-<nnn>-<slug>",
    "conventional commits", "pull request", "explicit approval",
    "merge the updated", "legacy branches",
]:
    check(phrase in git_workflow, f"Git workflow policy missing: {phrase}")
check("core/research_standards.md" in read("core/OPERATING_RULES.md").lower(), "Operating Rules do not reference canonical research standards.")
check("core/research_standards.md" in read("workflow/END_TO_END_WORKFLOW.md").lower(), "Workflow does not reference canonical research standards.")
check("core/research_standards.md" in read("bible/CHANNEL_BIBLE.md").lower(), "Channel Bible does not reference canonical research standards.")
for rel in ADAPTERS:
    check("core/research_standards.md" in read(rel).lower(), f"{rel} does not reference canonical research standards.")
check("core/git_workflow.md" in read("core/OPERATING_RULES.md").lower(),
      "Operating Rules do not reference the canonical Git workflow.")
check("core/git_workflow.md" in read("README.md").lower(),
      "README does not reference the canonical Git workflow.")
check("core/git_workflow.md" in read("episodes/README.md").lower(),
      "Episode workspace does not reference the canonical Git workflow.")
for rel in ADAPTERS:
    check("core/git_workflow.md" in read(rel).lower(),
          f"{rel} does not reference the canonical Git workflow.")
for scenario in [
    "s27 — t1 unavailable fallback",
    "s28 — t3 and single-source fallback",
    "s29 — widely accepted background fact",
    "s30 — claim/source/corroboration separation",
]:
    check(any(line.startswith("| " + scenario) for line in scenarios.splitlines()),
          f"Research fallback scenario missing or outside table: {scenario}")
for scenario in [
    "s21 — os branch isolation",
    "s22 — episode branch and os update synchronization",
    "s23 — commit and pull-request discipline",
]:
    check(any(line.startswith("| " + scenario) for line in scenarios.splitlines()),
          f"Git workflow scenario missing or outside table: {scenario}")
check(version_match is not None and f"version-{version_match.group(1)}-informational" in read("README.md"), "README version badge is stale.")
check(version_match is not None and f"This repository is at version **{version_match.group(1)}**." in read("README.md"), "README current version is stale.")


# Shared dynamic command registry and adapter parity.
command_registry = read("commands/COMMAND_REGISTRY.md").lower()
for phrase in ["/episode get <id>", "parameterized", "latest verified", "not greenlit", "capability", "approval"]:
    check(phrase in command_registry, f"Command registry missing required contract: {phrase}")
for rel in ADAPTERS:
    check("commands/command_registry.md" in read(rel).lower(), f"{rel} does not reference the shared command registry.")
    check("/episode get" in read(rel).lower(), f"{rel} does not expose dynamic episode startup.")
for scenario in [
    "s24 — parameterized episode get",
    "s25 — episode get branch and workspace initialization",
    "s26 — episode get idempotency and capability fallback",
]:
    check(any(line.startswith("| " + scenario) for line in scenarios.splitlines()),
          f"Command scenario missing or outside table: {scenario}")

# Confirm repository-relative Markdown links resolve to existing files or folders.
md_files = [p for p in ROOT.rglob("*.md") if ".git" not in p.parts]
link_pattern = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
for source in md_files:
    text = source.read_text(encoding="utf-8")
    for raw in link_pattern.findall(text):
        target = raw.strip().split()[0].strip("<>")
        if not target or target.startswith(("https://", "http://", "mailto:", "#")):
            continue
        target = target.split("#", 1)[0].split("?", 1)[0]
        if not target:
            continue
        resolved = (source.parent / target).resolve()
        check(resolved.exists(), f"Broken local link in {source.relative_to(ROOT)}: {raw}")

# Required adapter and episode-template structure.
for rel in [
    "platforms/claude/SKILL.md", "platforms/chatgpt/INSTRUCTIONS.md",
    "platforms/arena/INSTRUCTIONS.md",
    "episodes/_TEMPLATE/research", "episodes/_TEMPLATE/evidence",
    "episodes/_TEMPLATE/scripts", "episodes/_TEMPLATE/visuals",
    "episodes/_TEMPLATE/animation", "episodes/_TEMPLATE/packaging",
    "episodes/_TEMPLATE/publication",
]:
    check((ROOT / rel).exists(), f"Missing required adapter/workspace path: {rel}")

# Verify Visual Memory remains a single canonical file, with no legacy side stores.
visual_dir = ROOT / "memory/visual"
check((visual_dir / "VISUAL_MEMORY.md").is_file(),
      "Canonical Visual Memory file is missing.")
check(not (visual_dir / "entries").exists(),
      "Legacy per-image entries directory must not be reintroduced.")
check(not (visual_dir / "fingerprints").exists(),
      "Legacy fingerprint directory must not be reintroduced.")

if errors:
    print(f"FAIL: {len(errors)} of {checks} checks failed")
    for item in errors:
        print(f"- {item}")
    sys.exit(1)
print(f"PASS: {checks} static integrity checks")

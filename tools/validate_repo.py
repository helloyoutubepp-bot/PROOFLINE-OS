#!/usr/bin/env python3
"""Static integrity checks for PROOFLINE OS. Uses only the Python standard library."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = [
    "README.md", "CHANGELOG.md", "bible/CHANNEL_BIBLE.md",
    "core/OPERATING_RULES.md", "workflow/END_TO_END_WORKFLOW.md",
    "workflow/IMAGE_INTAKE_AND_VISUAL_MEMORY.md",
    "memory/PROJECT_STATE.md", "memory/visual/VISUAL_MEMORY.md",
    "platforms/claude/SKILL.md", "platforms/chatgpt/INSTRUCTIONS.md",
    "platforms/arena/INSTRUCTIONS.md", "templates/IMAGE_DECODE.md",
    "templates/PUBLICATION_QA.md", "templates/VISUAL_PROMPTS.md",
    "templates/ANIMATION_PROMPTS.md", "episodes/README.md",
    "tools/decode_images.py",
]
ADAPTERS = [
    "platforms/claude/SKILL.md",
    "platforms/chatgpt/INSTRUCTIONS.md",
    "platforms/arena/INSTRUCTIONS.md",
]
CASE_GATES = [
    "rights cleared for key assets",
    "at least two independent sources for each key claim",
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
front = re.match(r"^---\\n(.*?)\\n---\\n", claude, re.S)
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
        "visual memory authorization gate", "primary sources",
        "independently", "american english", "tts",
        "netflix crime-documentary-inspired",
        "made by ai playbook", "core/operating_rules.md",
        "visual_prompts.md", "animation_prompts.md",
        "ready-to-paste", "standalone",
    ]:
        check(phrase in content, f"{rel} missing shared requirement: {phrase}")
    check("/decode batch" in content and "/decode" in content,
          f"{rel} missing explicit decode command conventions.")

# Prompt-document contract must be enforced by the shared workflow and Channel Bible.
workflow = read("workflow/END_TO_END_WORKFLOW.md").lower()
bible = read("bible/CHANNEL_BIBLE.md").lower()
for phrase in ["visual_prompts.md", "animation_prompts.md", "ready-to-paste", "standalone"]:
    check(phrase in workflow, f"Workflow missing prompt-document requirement: {phrase}")
    check(phrase in bible, f"Channel Bible missing prompt-document requirement: {phrase}")
scenarios = read("tests/SCENARIO_TESTS.md").lower()
check("s11 — visual prompt document" in scenarios, "Missing S11 visual prompt document scenario.")
check("s12 — animation prompt document" in scenarios, "Missing S12 animation prompt document scenario.")

# Prompt templates must expose explicit copy-ready blocks and evidence safeguards.\nvisual_template = read("templates/VISUAL_PROMPTS.md").lower()\nanimation_template = read("templates/ANIMATION_PROMPTS.md").lower()\nfor phrase in ["ready-to-paste image prompt", "narration-to-visual coverage map", "negative prompt", "evidence", "classification"]:\n    check(phrase in visual_template, f"Visual prompt template missing: {phrase}")\nfor phrase in ["ready-to-paste animation prompt", "clip inventory", "timing map", "source composition lock", "documentary asmr"]:\n    check(phrase in animation_template, f"Animation prompt template missing: {phrase}")\n\n# Confirm repository-relative Markdown links resolve to existing files or folders.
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

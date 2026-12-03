# PROOFLINE OS

Cross-platform documentary production Skill for Proofline — Claude and ChatGPT.

**Status:** Initial implementation package  
**Version:** 0.1.0  
**Date:** 2026-12-03

PROOFLINE OS is the operating brain for Proofline's evidence-led, long-form true-crime documentary workflow. This repository is the persistent source of truth for channel standards, episode records, production state, analytics, and learning.

## Package map

- `core/` — platform-neutral editorial and production rules.
- `platforms/claude/SKILL.md` — Claude-compatible Skill entry point.
- `platforms/chatgpt/INSTRUCTIONS.md` — ChatGPT-compatible instruction package.
- `bible/CHANNEL_BIBLE.md` — consolidated approved channel standards.
- `workflow/` — end-to-end production workflow and gates.
- `templates/` — reusable episode, research, evidence, asset, analytics, and correction records.
- `memory/PROJECT_STATE.md` — current project state and resume point.

## Important operating model

The Skill instructions are the operating layer. This GitHub repository is the persistent source of truth. A model must not claim it has read or changed repository data unless it actually has authorized access and the operation succeeds.

A raw GitHub HTTPS URL is not a universal installer for every Claude or ChatGPT environment. Use each platform's supported Skill import/upload mechanism or connected repository integration. GitHub write access requires an authorized connector or runtime.

## Start here

1. Read `bible/CHANNEL_BIBLE.md`.
2. Read `core/OPERATING_RULES.md`.
3. Follow `workflow/END_TO_END_WORKFLOW.md`.
4. Load the current episode record and analytics before starting a new episode.
5. Use the templates; never invent missing episode history or analytics.

## Source playbooks

This implementation integrates the user's existing Content Playbook and Made by AI Playbook. Proofline-specific approved decisions in the Channel Bible take precedence where newer instructions refine or supersede generic playbook prompts.

## Initial repository state

This is the initial implementation. No episode is marked published unless confirmed by the user or repository evidence.

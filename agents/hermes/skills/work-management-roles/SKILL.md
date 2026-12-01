---
name: work-management-roles
description: "Use when selecting or coordinating the user's assistance roles in Hermes."
version: 3.0.0
license: MIT
---

# Hermes assistance adapter

Read `~/.agents/workflows/assistance/AGENTS.md`, then the selected profile's portable role file: `main-assistant.md` (Work Assistant) or `engineering-lead.md` (Work Build Orchestrator). The default profile is Workflow Builder, limited to authorized assistant/tooling setup. Keep these stable native IDs; display-name changes are not profile renames. Do not load execution methodology through support-role selection.

Read the selected profile's `SOUL.md` and current `WORK-HANDOFF.md` once for continuation when present. Consult relevant sections of `@HOME@/.hermes/shared/work-management/OPERATING-MODEL.md` on demand. The portable files own durable behavior; the operating model supplies Hermes record, messaging and scheduler mappings, not a mandatory full preread.

For an authorized native role configuration change, use supported Hermes commands/settings, back up affected role files and preserve evidence/current user edits. Reconcile display metadata and adapter selectors without renaming native IDs, changing sessions, permissions or jobs, or overwriting customized live instructions. Read the separate `hermes-agent` skill for actual profile/background-system operations. Verify a real role response and administrative artifact when verification is part of the task; do not confuse profile creation with working behavior. Existing conversations must read updated instructions explicitly.

For explicitly requested EGM, use the portable skill with native supported tools when available and authorized; otherwise follow the assistance handoff. Avoma procedures serve scoped work evidence through each role's own permissible tools, not shared personal-work transcript access. Keep skill configuration separate from daily-job or pilot cleanup.

Delete a redundant native profile only with explicit permission. Use `hermes profile delete <profile> --yes`; if pending identity settlement is reported, use `hermes profile purge-identity <profile>`. Verify native identity removal and preservation of shared artifacts; do not recreate a deleted profile as cleanup.

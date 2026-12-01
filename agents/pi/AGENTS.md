# Pi execution adapter

Read `~/.agents/workflows/execution/AGENTS.md` as the user's execution workflow. This installation selects the executor role.

Use native file reads for portable instructions; shared skills are configured in `~/.agents/skills`.

When the user explicitly requests Elephant-Goldfish Model (EGM), read `~/.agents/skills/egm/SKILL.md` and run its selected bundled protocol here. The portable entrypoint is `egm`, not the native plugins' `egm-*` names. Preserve the executor role, scope and explicit-only gates even if Pi lists the skill automatically. Use the adapter's fresh, read-only Pi reviewer route; if its prerequisites or a suitable native delegation capability are unavailable, stop at that review gate and report the missing capability. Do not simulate a Goldfish in the current conversation or silently switch runtimes.

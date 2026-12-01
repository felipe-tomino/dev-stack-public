# Hermes assistance runtime adapter

Durable role authority lives in `~/.agents/workflows/assistance/AGENTS.md` and its selected role/procedure files. Hermes profile SOULs explicitly select those roles; this document supplies native context only. Restoring these files does not activate schedules, send messages, provision credentials or change live records.

## Private record mapping

Base: `@HOME@/.hermes/shared/work-management/`.

- Work Assistant (`main-assistant`) administrative evidence/history: `personal/`.
- Source-access matrix and successful incremental checkpoints: `personal/context-sources.md`.
- Dated private brief notes: `personal/briefs/`.
- Selected-meeting drafts: `personal/meeting-prep/`.
- Work Build Orchestrator (`engineering-lead`) engineering/session evidence: `engineering/`.
- Work Build Orchestrator product evidence, including preserved Product Partner artifacts: `product/`.
- Continuation context: the selected profile's current `WORK-HANDOFF.md`; consult preserved legacy product handoffs when relevant.

Read existing private records on demand and preserve their contents/history; restoration does not replace them.

Display roles are not native identity migrations: `default` is Workflow Builder, `main-assistant` is Work Assistant, and `engineering-lead` is Work Build Orchestrator. Preserve profile directories, session identity, jobs, routes and permissions. Workflow Builder may code/build the authorized assistant/tooling setup only; it does not inherit either work role's private records or connector scopes.

Avoma guidance may be enabled for Work Build Orchestrator's scoped customer/product and engineering evidence through its own existing permissible tools. Procedural skill installation does not grant an account or transcript access. If this role lacks an authorized route, use a bounded Work Assistant handoff of project-scoped evidence, not credentials or raw private transcripts. Keep personal-work transcripts and private feedback in their existing Work Assistant audience; do not publish or share them through the default profile or this adapter. Preserve existing default integrations without using them for the work roles' private sources.

## Native assistant messaging

Discover the supported Bot messaging route through the `hermes-agent` skill and current tools; prefer `message_agent` when exposed. Verify actual recipient identity and session access. Do not invent Bot Chat identities or bypass a session gate to obtain a tool. Keep profile-local approvals separate.

Retain the native dispatch/process/session identifier and follow the transport's completion contract from the portable executive-assistance procedure. On timeout, inspect the existing receipt or exact authorized recipient session before considering another send. If an authorized local transcript is needed, open `state.db` with SQLite URI `mode=ro`, discover its schema, find the exact request and inspect only subsequent messages in that same session. Do not treat shared-file reads as messaging or dispatch as a reply.

## Native source-query caveats

For the Slack search connector exposing `keywords` and structural `filters`, put mention tokens in `keywords`, not as standalone `filters`; unsupported mention filters can return unrelated capped bot activity. Constrain dates/channels in supported filters, set `include_context=false` for discovery, then fetch exact relevant threads. Correct suspiciously noisy/narrow queries rather than treating a capped first page as coverage. Do not print or persist wholesale spilled search bodies; process locally or read bounded sections and retain only relevant source-linked summaries.

## Native routine intent

The preserved declaration is `@HOME@/.hermes/shared/work-management/weekday-brief.json`: weekdays at 7 AM in the Mac's actual current local timezone, cron `0 7 * * 1-5`, profile `main-assistant`, delivery `bot-chat:main-assistant`. The portable Work Assistant role owns behavioral intent and the executive-assistance procedure owns brief contents and permissions. Display-name reconciliation does not change that declaration or any native daily job.

Before claiming installation, compare the actual native scheduler's enabled job, timezone, schedule, profile, prompt and delivery to that declaration. A restored file does not prove a job exists. Use the separate `hermes-agent` background-systems reference only for an authorized scheduler operation; never silently create/activate a job. Verify execution and private delivery before promising unattended behavior. The scheduler/backend and Mac must be running/awake for timely execution. Automatic final-response delivery must not be duplicated with a manual message.

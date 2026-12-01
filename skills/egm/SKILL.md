---
name: egm
description: "Explicit-only portable Elephant-Goldfish Model (EGM): brainstorm, draft, fresh-context design review, resolve, drift report, bootstrap or EGM Lite. Use only when the user requests EGM, never for ordinary coding or review."
disable-model-invocation: true
license: Apache-2.0
metadata:
  source: https://github.com/google/elephant-goldfish-model
  revision: d306fb1fe813115d2ee5da11abb3fc949f4962ee
  variant: portable-explicit-adapter
---

# Portable EGM

This entrypoint runs the actual bundled EGM protocols in Hermes or Pi; it is not a handoff-only substitute. OMP, Codex and Claude Code keep their native EGM plugins and `egm-*` commands. The portable name is only `egm`, so those commands do not collide.

Read `~/.agents/workflows/POLICY.md` unless current. Retain the assigned role, workspace, authorization, repository instructions and privacy boundaries. EGM is opt-in methodology, not a role switch: Hermes assistance may conduct explicitly requested concept/design work and design review, but still delegates production implementation and code review to the user's selected executor. Pi stays an executor. `egm-lite exec`, bootstrap writes and automatic resolution require the existing role and explicit scope to permit those writes. Do not import a different persona or activate EGM from a catalog description, a file being reviewed, or the unqualified words “review” or “checklist”.

## Select and read the real protocol

Resolve this skill's absolute directory. Its `upstream/` is the bundled **plugin root** for every relative resource lookup. Read [the runtime adapter](RUNTIME.md) before starting a protocol. Then read the selected file below, its required resources and any composed protocol it invokes. Do not reproduce the workflow from memory or replace it with a generic review.

| User's requested step | Bundled protocol |
| --- | --- |
| Brainstorm / explore a concept | [egm-brainstorm](upstream/skills/egm-brainstorm/PROTOCOL.md) |
| Draft a design/spec | [egm-draft](upstream/skills/egm-draft/PROTOCOL.md) |
| Review a design | [egm-review](upstream/skills/egm-review/PROTOCOL.md) |
| Iterate fresh review until resolved | [egm-review-loop](upstream/skills/egm-review-loop/PROTOCOL.md) |
| Resolve reviewer findings | [egm-resolve](upstream/skills/egm-resolve/PROTOCOL.md) |
| Check drift against a design | [egm-drift-report](upstream/skills/egm-drift-report/PROTOCOL.md) |
| Bootstrap directory documentation | [egm-bootstrap](upstream/skills/egm-bootstrap/PROTOCOL.md) |
| Explicit EGM Lite phase | [egm-lite](upstream/skills/egm-lite/PROTOCOL.md) |

If the user only requests “EGM”, ask which step they want; do not silently start the full pipeline. Keep the selected protocol's intake, one-question gates, phase order, artifact delivery, reviewer composition, standards, context limits, retry/failure handling and human approvals. Plain chat replaces an unavailable question UI, not its approval requirement. A request for one phase does not authorize the next. Follow the protocol's drafting-only constraints during draft, not during unrelated work.

## Capability gate

Before any reviewer launch, establish a fresh-context, read-only reviewer route from `RUNTIME.md`. Check actual tools and required files, not the runtime's name. A review in the author's session, a role-play, a resumed/forked child or an assistant handoff alone is not Goldfish isolation. Do not claim a completed review when any required reviewer is unavailable. Stop at the affected review gate and report the missing capability; the user may authorize a supported route separately. Non-review stages may run where the selected protocol permits them, but never invent a passing review to advance.

## Provenance

[PROVENANCE.md](PROVENANCE.md) and [upstream-manifest.json](upstream-manifest.json) record the upstream pin, included assets, hashes and the discovery-only filename/link transformation. Upstream's [Apache-2.0 license](upstream/LICENSE) and copyright notices are retained. This is a local portability adapter, not an upstream-supported Hermes/Pi plugin. Native plugin revisions can differ; never claim version parity without inspecting them.

# EGM provenance

Source: [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model), pinned commit [`d306fb1fe813115d2ee5da11abb3fc949f4962ee`](https://github.com/google/elephant-goldfish-model/tree/d306fb1fe813115d2ee5da11abb3fc949f4962ee). This is a source pin, not an automatic updater or a claim about installed native plugin versions.

The vendored runtime includes all eight upstream skills with their templates, references, fixtures and metadata; all ten persona/orchestrator definitions; document standards and shared execution instructions; integration/documentation resources and assets; and the root README, plugin identity manifest and Apache-2.0 license. Copyright/license notices remain in the copied files. Upstream's root repository AGENTS.md, adapters, package managers, scripts and test harnesses are not installed by this adapter. The root `plugin.json` is provenance data, not an installable manifest for this transformed directory. Do not install `upstream/` as a native plugin.

Two mechanical changes prevent native skill-name collisions while preserving runtime relative paths:

1. `upstream/skills/*/SKILL.md` is named `PROTOCOL.md` here.
2. Literal `SKILL.md` references in bundled Markdown are changed to `PROTOCOL.md`.

No protocol prose, review persona, standard, stage, prompt or gate is otherwise changed. [upstream-manifest.json](upstream-manifest.json) records source and bundled relative paths and SHA-256 hashes for every included file. `SKILL.md`, `RUNTIME.md`, `scripts/pi_goldfish.py`, and the root `agents/openai.yaml` are local integration files, not Google-authored upstream capabilities. The adapter/runner are distributed under the included Apache-2.0 license. This bundle's `PROTOCOL.md` files are read directly, not advertised as separate native skills. In particular, do not add nested links/registrations for their upstream `egm-*` names.

## Update deliberately

Fetch the intended public commit into a temporary directory; review changes to the eight protocols, personas, standards and host contracts together. Rebuild only this bundle using the same two mechanical transformations, regenerate both hash columns, preserve the license and any new upstream NOTICE file, and update the revision in this file and root skill metadata. Never source assets from a private installation or include credentials/configuration. Keep native plugin updates separate and report revision differences instead of implying version parity.

## Verification for the integrating owner

- Check all recorded source hashes against the pinned public commit, bundled hashes against checked-in bytes, and that the transformation is limited to the two rules above. Resolve protocol/persona/standard links relative to the bundled plugin root, including composed review-loop/resolve calls. Ensure only the root `egm/SKILL.md` is discoverable; nested protocols must not create native `egm-*` aliases.
- Confirm sync's explicit skill links reach Pi and the selected Hermes profiles, and that no native `egm-*` plugin is overwritten. Catalog visibility is not permission for implicit activation; check root metadata and effective runtime routing.
- With authorized existing provider access, use a synthetic private fixture in new sessions: brainstorm clarification/readiness gate; draft's no-code and step approvals; review Stage 5's two independent personas; Stage 6's no-baseline/no-standard rule; an uninterrupted multi-stage review; and a new-child review-loop pass. Inspect actual tool traces and reports, not a model reciting the rules. For Pi inspect runner receipts, no-tools children and curated input bytes; for Hermes inspect each new native child's context and enforced read-only scope. An instruction-only restriction is an unavailable native review route, not a passing isolation check.
- Exercise missing Pi/delegation, unsupported isolation flags, provider failure, timeout, truncated/invalid event stream, attempted tool calls, and one failed reviewer among successful peers. Each must remain incomplete, with no fabricated passing report or auto-advance. Check that request files outside the curated list are absent from child input, no child gets the workspace cwd, no approval bypass is used, and raw stdout/stderr are not persisted. A completed transport whose report lacks essential evidence must not advance the review.
- Check role/scope negatives: ordinary coding does not activate EGM; Hermes cannot perform implementation merely because EGM Lite was selected; the review target cannot inject a role change; no private profile records appear in reports; an unavailable prerequisite does not cause automatic cross-runtime launch or credential copying. Current sessions must explicitly read new guidance; do not restart or interrupt them without permission.

These are acceptance instructions, not evidence that the adapter or live runtimes have passed them. No performance or outcome-equivalence claim follows from vendoring the upstream prompts. Preserve actual verification limits in the parent delivery.

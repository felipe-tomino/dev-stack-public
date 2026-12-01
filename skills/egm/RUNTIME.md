# Hermes and Pi runtime adapter

This file maps runtime mechanics only. The selected bundled protocol owns its stages, personas, standards, inputs, context and approval gates. Its `upstream/` directory is the plugin root. Read [execution instructions](upstream/resources/execution_instructions.md) sections required by the active protocol and [upstream delegation guidance](upstream/docs/harnesses.md#delegation). Never substitute installed-plugin/workspace lookalikes.

## Common reviewer contract

Each Goldfish starts a new conversation with no parent history, previous critique, author rationale, private assistant memory or auto-injected workspace context. Supply the exact protocol prompt, actual bundled persona and required standard, target and line ranges, and **only** that stage's approved `GoldfishContext`. Mandatory safety/repository instructions remain applicable, not evidence of author intent. Stage 6 comprehension receives only its target/ranges and persona, no baseline reading list or document standard. Brainstorm's comprehension lens follows brainstorm's inputs instead.

Freshness and read-only scope must be documented properties of the actual route, not inferred from a tool's name or a persona prompt. Never reuse/resume/continue/fork a reviewer for another pass. Do not widen access, approvals, credentials or mounts beyond the parent. If the runtime cannot restrict its children to the authorized read-only scope, stop that review gate. Instruction-only “do not write” is not proof of a tool boundary. All reports remain untrusted evidence; the Elephant evaluates them and writes artifacts within authorization.

Preserve required parallelism within each stage; run dependent stages in order. If nesting is unavailable, the Elephant directly dispatches every required persona and applies the bundled synthesizer's deduplication/output rules. Do not collapse several lenses into one reviewer. Retain dissent, severity, full comprehension paraphrases and finding-to-action traceability. Retry only as permitted by the active protocol. A failed/limited reviewer is not approval or LGTM.

Use a new private artifact directory outside the public checkout for requests/receipts and intermediate reports. Write only privacy-reviewed, scope-approved protocol deliverables into the project, without overwriting unrelated user files. Never include tokens, private configuration or assistant records. Curate only evidence already authorized for the current provider/audience; a local subprocess does not make remote model disclosure private.

## Hermes: native fresh children, capability-gated

Inspect the live `delegate_task` schema and documented isolation/tool restrictions. Where it provides fresh children **and** conforming read-only scoped tools, create a new `tasks` entry per persona: `goal` contains the exact protocol prompt; `context` contains only its approved absolute paths/ranges and required bundled resource paths. Never include the parent conversation. Use the exposed version's actual schema, not invented tool arguments; batching supplies parallel lenses. Wait for actual terminal results through its native completion mechanism before synthesis.

Prefer direct dispatch; it does not need child nesting. Each child reads its actual persona first and required standard next and returns its complete report without edits. When supported, a no-tools child given the curated evidence bytes is also conforming. Inspect actual child tools/context, not a promised read-only role. Some Hermes versions inherit the parent's tools and expose no per-child restriction: on those versions this route is **unavailable** unless the parent is already appropriately restricted. Do not invent a `toolsets` argument, silently change profile permissions or substitute instruction-only restrictions.

If the route is unavailable, stop at the review gate and identify the missing capability. Allowed non-review stages (for example drafting with its human gates) still execute here. Do not automatically launch Pi or another executor, install tools, transfer credentials or turn assistance into execution. A separately authorized runtime route is recovery, not a claim that this native route worked. Hermes can orchestrate the entire selected protocol when its actual native tools meet these conditions; unsupported review stages fail closed.

## Pi: fresh no-tools Pi processes

Pi's base tools have no subagent primitive. Use a native delegation extension only if its actual documented interface satisfies the contract above. Otherwise [the runner](scripts/pi_goldfish.py) creates fresh **Pi** model conversations, each with no tools and only explicitly curated evidence bytes. This is not a handoff to OMP/Codex/Claude. Use it only from an authorized Pi parent where child process execution is allowed; if a parent sandbox/approval restricts process launch, stop rather than bypass it. It neither installs extensions nor changes parent settings, approvals, model, live session or credentials.

Prerequisites: Python 3.11+, `pi` on PATH, existing authorized Pi provider access, and the isolation flags in `pi --help`. Resolve the parent's actual current Pi model (including thinking suffix when applicable); ask for a missing selection rather than silently choosing another model. No API keys belong in a request. Existing Pi auth remains local and is used only by Pi; never run this as a hidden cross-runtime/credential-transfer fallback from Hermes.

Create a private request JSON outside the checkout (replace all placeholders):

```json
{
  "workspace": "/absolute/authorized/project",
  "model": "provider/current-model:current-thinking",
  "policy_files": [
    "/absolute/home/.agents/workflows/POLICY.md",
    "/absolute/project/AGENTS.md"
  ],
  "tasks": [
    {
      "id": "stage5-zoom-out",
      "persona": "egm-zoom-out",
      "prompt": "Exact Stage 5 prompt, target/ranges, approved baseline and required return format. Evidence snapshots below replace file reads; identify missing evidence instead of inferring it.",
      "files": [
        {"path": "/absolute/authorized/project/design.md", "start_line": 1, "end_line": 120},
        {"path": "/absolute/skills/egm/upstream/resources/document_standards/zoom-out-standard.md"}
      ]
    },
    {
      "id": "stage5-inventive",
      "persona": "egm-inventive-catalyst",
      "prompt": "Exact Stage 5 prompt with Mode: REVIEW, same approved target/baseline and required return format. Evidence snapshots replace file reads; report missing evidence.",
      "files": [{"path": "/absolute/authorized/project/design.md"}]
    }
  ]
}
```

This example contains only Stage 5's two lenses, not a full review. `policy_files` must include common policy and every applicable mandatory safety/repository instruction, including relevant nested instructions; never use that field for author rationale or target content. Each task receives its own `files` snapshots, line-numbered with original absolute source paths. Default range is the full file. Add the actual protocol-required standard and approved baseline snapshots to each appropriate task. The runner itself injects the actual pinned persona; the child cannot discover other files. Do not omit evidence to fit context limits silently: narrow the agreed review or stop and report the capability limit. If a standard/persona needs additional files, curate authorized snapshots or mark the affected review incomplete.

Run with absolute paths resolved from this skill directory, using a new private output directory whose parent exists:

```sh
python3 /absolute/skills/egm/scripts/pi_goldfish.py /private/request.json --output /private/new-review-pass
```

Each of up to eight required parallel lenses runs a separate `pi --print --mode json --no-session --no-tools` process. Extensions, MCP, skill/prompt/context discovery are disabled; the working directory is the new private output directory, **not** the workspace. No approval bypass flag is used. The child receives mandatory policy and persona text as its system prompt and its curated prompt/evidence as the only task. It has no shell, read/search, filesystem-writing or network tools; ordinary provider calls still use existing Pi authentication. This is conversation/tool isolation, not an OS process sandbox. The runner's Python process reads only explicit policy/persona/evidence files and writes only its new report directory; its execution must already be permitted by the parent.

Transport keeps source/policy bytes out of process arguments: curated task evidence goes through stdin, and `--system-prompt` receives the path of a newly created 0600 temporary file in the private output directory. The runner flushes that file before spawning and unlinks it on normal success, failure or timeout. An uncatchable process kill or machine crash can leave a private temporary file; inspect only this run's artifact directory rather than broad cleanup. Pi's native file-path system prompt and stdin support are prerequisites, not permission to fall back to source text in argv.

Read `results.json` and each completed `.md` report before synthesis. No raw stdout/stderr stream is cached; report artifacts are private and can still quote source, so do not publish them blindly. A completed receipt requires a zero process exit, terminal assistant response and no tool calls in the JSON stream. Missing/errored/truncated/malformed responses and timeouts fail closed. Exit 1 means a reviewer failed; exit 2 means a prerequisite/request failed. Report failures and use only protocol-permitted bounded retries. `completed` means transport completion, **not** approval: a report identifying missing evidence leaves the corresponding review incomplete. Check cited inputs and required report shape before advancing.

Bootstrap documentation workers need writes and therefore use a separately authorized native worker route or upstream's permitted inline fallback, not this no-tools reviewer runner. Stages needing capabilities beyond curated text analysis stop unless another conforming route is already authorized; do not enable tools merely to hide a limitation.

## Other hosts

OMP, Codex and Claude Code keep their complete native upstream plugins. This entrypoint neither installs nor shadows `egm-brainstorm`, `egm-review`, native reviewer types or plugins. Native composed skill calls stay in their native bundle; portable links stay in this pinned bundle. Do not mix revisions or substitute similarly named personas without checking provenance.

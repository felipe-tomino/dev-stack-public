# OMP execution adapter

Read `~/.agents/workflows/execution/AGENTS.md` as the user's execution workflow. This installation selects the executor role.

Use native file reads for portable instructions. OMP also supports `skill://<name>` and explicit `/skill:<name>` entry points. Shared skills live in `~/.agents/skills`. Model roles, tools and the installed designer extension are runtime capabilities, not separate workflow authorities.

For browser automation use native Eval `browser` with the configured agent-owned headless browser and follow the shared policy's browser isolation rule. Leave `app` unset: passing the dedicated Chromium executable as `app` selects the spawned-app backend and can open a visible window even when `browser.headless` is true. Do not set `headed: true`, use `/browser visible`, or fall back to a desktop browser, relay, CDP attachment, Tern, or cmux. If the headless path fails, report the blocker. Close only your own automation tabs when done.

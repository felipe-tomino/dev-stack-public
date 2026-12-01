# Optional local PNG/PDF renderer

Based on [Cathryn Lavery's diagram-design](https://github.com/cathrynlavery/diagram-design/tree/8007a1d6b5c758f6c7eeb41e2aa0950e969bc0f9/skills/diagram-design), revision `8007a1d6b5c758f6c7eeb41e2aa0950e969bc0f9`. The only change to the upstream skill is the **Dev-stack installation** paragraph in `SKILL.md`. Added files: original upstream MIT `LICENSE`, `.upstream-revision`, this guide and `renderer-requirements.txt`.

Source archive: `https://codeload.github.com/cathrynlavery/diagram-design/tar.gz/8007a1d6b5c758f6c7eeb41e2aa0950e969bc0f9`.
SHA-256: `f60a89950d518decd8d43c9881a15f61fef0a335012cd25f467957838287d6ce`.
Only `skills/diagram-design/` and the root `LICENSE` are vendored, not an installed/customized skill, user profiles, plugin registrations or MCP configuration.

## Isolated Mac installation

From this checkout, choose an installed Python supported by the pinned Playwright package (Python 3.9–3.14). The render helpers work with Python 3.9; the repository sync command independently requires Python 3.11+. Do not replace system Python or install packages globally. On a Mac with Apple's command-line-tools Python 3.9:

```sh
renderer="$HOME/.local/share/dev-stack/diagram-renderer"
/usr/bin/python3 -m venv "$renderer/venv"
"$renderer/venv/bin/python" -m pip install -r skills/diagram-design/renderer-requirements.txt
PLAYWRIGHT_BROWSERS_PATH="$renderer/browsers" \
  "$renderer/venv/bin/python" -m playwright install chromium --only-shell
```

If that interpreter is unavailable or unsupported, use another supported installed interpreter in the venv command. Python 3.15 is not the supported choice for this pinned environment. The download is a dedicated Chromium **Headless Shell**, not Chrome/Safari, the native OMP browser executable, or the shared Playwright cache. Playwright's default launch in these helpers is headless and creates a temporary, nonpersistent profile. No login, credentials or personal browser session is needed. Set `PLAYWRIGHT_BROWSERS_PATH` per command; do not alter shell startup, system Python, or agent browser configuration.

## Readiness checks (no browser launch)

```sh
renderer="$HOME/.local/share/dev-stack/diagram-renderer"
"$renderer/venv/bin/python" -m pip check
"$renderer/venv/bin/python" -m playwright --version
"$renderer/venv/bin/python" skills/diagram-design/scripts/export_png.py --help
"$renderer/venv/bin/python" skills/diagram-design/scripts/export_pdf.py --help
PLAYWRIGHT_BROWSERS_PATH="$renderer/browsers" \
  "$renderer/venv/bin/python" -m playwright install --list
```

## Rendering and policy boundary

These are upstream CLI commands for an operator or a runtime whose policy permits this isolated local renderer:

```sh
renderer="$HOME/.local/share/dev-stack/diagram-renderer"
PLAYWRIGHT_BROWSERS_PATH="$renderer/browsers" \
  "$renderer/venv/bin/python" skills/diagram-design/scripts/export_png.py /absolute/diagram.html /absolute/diagram.png 2
PLAYWRIGHT_BROWSERS_PATH="$renderer/browsers" \
  "$renderer/venv/bin/python" skills/diagram-design/scripts/export_pdf.py /absolute/diagram.html /absolute/diagram.pdf
```

Use trusted, locally generated input: HTML can execute scripts and make network requests. Upstream templates may fetch Google Fonts; use the upstream system-font guidance for offline/private diagrams. Font fallback warnings mean output typography is not verified.

**An installed renderer does not override agent browser policy.** In this dev-stack workflow browser automation must use native Eval `browser` with its configured agent-owned headless browser; do not invoke the Playwright launch commands above from such an agent, attach to a user browser, or change native browser configuration to bypass that rule. Use the permitted native capture/PDF capabilities where available, or report the missing rendering capability. Package/CLI/download checks alone do not prove PNG/PDF output; actual rendering must be verified through a permitted path.

## Keep project customization out of the public skill

The installed skill links into this public checkout. Named profiles belong under `~/.diagram-design/profiles/`; a project's `.diagram-design` marker can select one without modifying the skill. For onboarding, switching, or any operation that writes the working `references/style-guide.md`, use a private copy outside agent discovery rather than the shared tree. Keep client branding, generated diagrams, caches and the virtual environment outside this public repository.

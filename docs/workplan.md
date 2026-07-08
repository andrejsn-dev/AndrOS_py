# AndrOS Work Plan

This plan tracks the first usable AndrOS release. Work should stay incremental:
each phase should leave the CLI in a runnable state.

## Definition Of Done

- The code path runs locally.
- Relevant behavior has tests when it can be tested without a live desktop.
- The CLI reports clear errors.
- Documentation or example TOML is updated when behavior changes.
- Disabled features do not contribute packages, commands, menus, or config.

## Phase 1: Project Base

- Keep the Python package under `src/andros`.
- Keep tests under `tests`.
- Keep local launchers under `bin`.
- Keep project defaults under `defaults`.
- Keep architecture and planning docs under `docs`.
- Ensure `bin/andros --help` works.

Acceptance:

- `bin/andros --help` exits successfully.
- `python -m andros.cli.main --help` works with `PYTHONPATH=src`.

## Phase 2: Core Utilities

- Implement central path helpers.
- Implement TOML loading and validation helpers.
- Implement file copy and backup helpers.
- Implement external process execution wrappers.
- Implement state flag helpers.
- Define expected error classes.

Acceptance:

- No module builds important paths by string concatenation.
- External commands go through `core.process`.
- State writes only under `~/.local/state/andros`.

## Phase 3: Profile And Features

- Load `defaults/profile.toml`.
- Load `defaults/features/*.toml`.
- Validate unknown enabled features.
- Validate missing dependencies.
- Filter disabled features.

Initial commands:

```bash
andros feature list
andros feature show <feature>
andros profile check
```

Acceptance:

- Unknown feature IDs are reported.
- Missing dependencies are reported.
- Enabled features are listed deterministically.

## Phase 4: Command Registry

- Define a command model.
- Register command routes with feature ownership.
- Add text help and JSON output.
- Detect duplicate routes.

Initial commands:

```bash
andros commands
andros commands --json
```

Acceptance:

- Disabled feature commands are hidden from normal output.
- JSON output is stable enough for tests.
- Duplicate routes fail validation.

## Phase 5: Package Model

- Define `defaults/packages/*.toml`.
- Collect packages from enabled features.
- Add profile-level package overrides.
- Keep package output sorted.

Initial commands:

```bash
andros packages list
andros packages explain
```

Acceptance:

- Disabled features contribute no packages.
- Package origins are explainable.
- Output is reproducible.

## Phase 6: Config Refresh

- Map feature config entries to files under `defaults/config`.
- Render templates from theme values where needed.
- Copy files into user config paths.
- Back up changed user files.
- Add dry-run and diff output.

Initial commands:

```bash
andros config list
andros config refresh <path>
andros config refresh-feature <feature>
```

Acceptance:

- Missing sources produce clear errors.
- Existing user files are backed up before replacement.
- Dry-run shows planned writes.

## Phase 7: Theme System

- Read `defaults/themes/andros/colors.toml`.
- Render files from `defaults/templates/themed`.
- Track the active theme under user state or config.
- Keep `andros` as the built-in default theme.

Initial commands:

```bash
andros theme list
andros theme current
andros theme set andros
andros theme refresh
```

Acceptance:

- The theme list contains `andros`.
- Missing themes produce clear errors.
- Template variables are validated before writing files.

## Phase 8: Hyprland And Desktop Integrations

- Wrap `hyprctl -j` calls.
- Parse monitor and client data as structured JSON.
- Add basic dispatch helpers.
- Keep desktop-specific code isolated under `system/`.

Initial commands:

```bash
andros hyprland monitors
andros hyprland clients
```

Acceptance:

- JSON parsing can be tested with fixture output.
- Missing `hyprctl` is reported cleanly.

## Phase 9: Menus

- Define menu TOML format under `defaults/menus`.
- Filter menu entries by feature.
- Add a picker abstraction under `ui/`.
- Add Walker integration behind that abstraction.

Initial commands:

```bash
andros menu
andros menu capture
andros menu system
```

Acceptance:

- Disabled features do not appear in menus.
- Menu entries are data-driven.

## Phase 10: Capture

- Implement screenshot capture workflow.
- Validate required tools.
- Add notification hooks if available.

Initial command:

```bash
andros capture screenshot
```

Acceptance:

- Missing tools are reported.
- Screenshot output path is configurable.

## Phase 11: Doctor

- Check profile validity.
- Check enabled feature dependencies.
- Check required external commands.
- Check writable config/state/cache locations.
- Add JSON output for issue reports.

Initial commands:

```bash
andros doctor
andros doctor --json
```

Acceptance:

- Output is short and actionable.
- JSON output is deterministic.

## Phase 12: Version 0.1

Version 0.1 should include:

- profile validation
- feature loading
- command registry
- package calculation
- config refresh
- built-in `andros` theme
- basic Hyprland inspection
- screenshot command
- doctor diagnostics

Deferred:

- complex installer
- AUR management
- web apps
- OCR
- screen recording
- VM workflows
- hardware-specific setup

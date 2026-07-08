# AndrOS Architecture

AndrOS is a small desktop configuration manager. It combines a Python CLI with
data-driven defaults for a Hyprland workstation.

## Principles

- Features are the main unit of configuration.
- TOML describes project data; Python implements behavior.
- User state belongs under XDG user directories, not in project defaults.
- Shell is used only where it is the simplest interface to a desktop tool.
- Every command should produce clear errors and be testable where practical.

## Project Layout

```text
.
├── bin/
│   └── andros
├── src/
│   └── andros/
│       ├── cli/
│       ├── core/
│       ├── domains/
│       ├── features/
│       ├── system/
│       └── ui/
├── tests/
├── defaults/
│   ├── profile.toml
│   ├── features/
│   ├── packages/
│   ├── menus/
│   ├── config/
│   ├── themes/
│   │   └── andros/
│   ├── templates/
│   └── applications/
└── docs/
```

## Defaults

`defaults/` contains project defaults, not mutable user state.

- `profile.toml`: project metadata, default applications, enabled features
- `features/*.toml`: feature definitions, packages, commands, config files
- `packages/*.toml`: reusable package groups
- `menus/*.toml`: menu definitions
- `config/`: source config files copied or rendered into user config
- `themes/andros/`: the built-in dark AndrOS theme
- `templates/themed/`: templates rendered from theme color values

User overrides should live under `~/.config/andros`. Runtime state should live
under `~/.local/state/andros`. Cache data should live under `~/.cache/andros`.

## Feature Model

A feature groups related packages, commands, config files, and dependencies.

```toml
[feature]
id = "screenshots"
name = "Screenshots"
packages = ["grim", "slurp", "satty", "wl-clipboard"]
commands = ["capture screenshot"]
configs = []
requires = ["hyprland"]
```

The profile decides which features are enabled:

```toml
[features]
core = true
hyprland = true
theme = true
waybar = true
screenshots = true
```

Disabled features must not contribute packages, commands, menu entries, or
refresh targets.

## CLI

The CLI entry point is `andros`.

Initial command groups:

```bash
andros commands
andros feature list
andros feature show <feature>
andros profile check
andros packages list
andros config refresh <path>
andros theme list
andros theme set andros
andros doctor
```

The Python package entry point is `andros.cli.main:main`.

## Core Modules

- `core.paths`: project, config, state, and cache paths
- `core.config`: TOML loading and validation
- `core.files`: copy, backup, and atomic file operations
- `core.process`: external command execution
- `core.state`: persistent toggles and runtime flags
- `core.errors`: expected error classes

## Domains

Domains hold user-facing behavior:

- `theme`: list, render, and activate themes
- `refresh`: render and install config files
- `menu`: build menus from TOML data
- `capture`: screenshot workflows
- `launch`: launch or focus desktop applications
- `update`: system update workflows
- `toggles`: user-visible on/off state

## System Boundaries

System-specific integrations belong under `system/`.

- `pacman`: official package operations
- `aur`: AUR operations, if enabled
- `systemd`: user service management
- `hyprland`: `hyprctl` wrappers and JSON parsing
- `desktop`: desktop files and XDG integration
- `notifications`: notification sending

## Theme

AndrOS ships one built-in dark theme: `andros`.

The theme is intentionally small:

```text
defaults/themes/andros/
├── colors.toml
├── backgrounds/
├── btop.theme
├── icons.theme
├── neovim.lua
└── vscode.json
```

`colors.toml` is the source of truth for generated themed templates.

## Validation Rules

The project should eventually validate these conditions:

- Every enabled feature has a matching `defaults/features/<id>.toml`.
- Required features are enabled before dependent features.
- Feature IDs are unique.
- Command routes are unique.
- Config sources exist.
- Package lists are reproducibly sorted.
- Disabled features are filtered from packages, menus, and commands.

## Version 0.1 Scope

Version 0.1 should focus on:

- profile loading
- feature loading and validation
- command registry
- package list calculation
- config refresh
- theme rendering
- basic Hyprland integration
- screenshot workflow
- doctor diagnostics

# Omarchy New

Omarchy New is a ground-up, feature-driven rewrite of an Omarchy-style Linux
desktop setup.

The project keeps the end-user idea of simple commands such as `omarchy theme
set`, `omarchy refresh`, and `omarchy feature list`, but it is designed so forks
can customize behavior mostly through TOML files instead of editing scattered
scripts.

## Goals

- Keep a practical Hyprland desktop workflow.
- Make features easy to enable, disable, remove, or replace.
- Keep project defaults, fork defaults, and user overrides separate.
- Use Python for orchestration and structured data handling.
- Keep external system tools such as `pacman`, `hyprctl`, `walker`, and
  `systemctl` as external tools.

## Current Status

This is an initial scaffold. Reusable and user-adjustable assets live under
`customization/`.

Start with:

```bash
app/bin/omarchy --help
pytest
```

## Documentation

- `project/docs/architecture.md`: architecture for the new write
- `project/docs/workplan.md`: implementation work plan
- `project/docs/rewrite-reference.md`: comparison with a gradual Python rewrite

## Layout

- `app/`: Python application code, tests, and local launcher
- `customization/`: profile, features, packages, menus, configs, themes, and assets
- `project/docs/`: architecture notes and implementation plans

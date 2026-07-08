# AndrOS

AndrOS is a feature-driven Linux desktop configuration manager for an Arch Linux
and Hyprland based workstation.

The project keeps desktop setup data in TOML files and uses Python for the
orchestration layer. The goal is a small, inspectable system where defaults,
features, packages, menus, themes, and generated user config are separated.

## Goals

- Provide a practical dark Hyprland desktop profile.
- Keep feature boundaries explicit and easy to validate.
- Keep project defaults and user overrides separate.
- Use structured configuration instead of scattered shell logic.
- Treat external tools such as `pacman`, `hyprctl`, `systemctl`, and `walker`
  as dependencies, not as hidden framework code.

## Current Status

This is an early scaffold. Project defaults live under `defaults/`.

Start with:

```bash
bin/andros --help
pytest
```

## Documentation

- `docs/architecture.md`: project architecture
- `docs/workplan.md`: implementation plan

## Layout

- `bin/`: local launchers
- `src/`: Python application package
- `tests/`: Python tests
- `defaults/`: profile, features, packages, menus, configs, themes, and assets
- `docs/`: architecture and implementation notes

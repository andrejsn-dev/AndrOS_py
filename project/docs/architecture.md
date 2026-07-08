# New Write Architecture

Diese Empfehlung beschreibt keinen schrittweisen Rewrite des bestehenden Codes,
sondern einen Neubau von Grund auf. Das Ziel ist die gleiche Funktionalitaet fuer
Enduser, aber eine deutlich einfachere Struktur fuer Menschen, die das Projekt
forken und an ihre eigenen Beduerfnisse anpassen wollen.

## Ziel

Das neue Projekt soll:

- Omarchy-aehnliche Desktop-Funktionalitaet bereitstellen
- fuer Enduser einfache Befehle behalten
- fuer Forks leicht reduzierbar sein
- Features als Module aktivierbar und deaktivierbar machen
- Daten und Logik klar trennen
- Shell-Scripts nur dort nutzen, wo sie wirklich einfacher sind
- Tests fuer zentrale Workflows enthalten
- ohne tiefes Framework-Wissen wartbar bleiben

Der wichtigste Architekturgedanke:

> Das Projekt ist kein grosser Installer und keine Sammlung zufaelliger Scripts,
> sondern ein kleiner Desktop-Manager mit klaren Features.

## Grundprinzipien

### 1. Features statt Script-Sammlung

Im alten Aufbau gibt es viele einzelne Kommandos. Im Neubau sollte die wichtigste
Einheit ein Feature sein.

Beispiele:

- `theme`
- `packages`
- `hyprland`
- `waybar`
- `menu`
- `browser`
- `terminal`
- `editor`
- `screenshots`
- `updates`
- `notifications`
- `power`
- `hardware`
- `webapps`

Ein Feature enthaelt:

- Beschreibung
- Abhaengigkeiten
- Packages
- Config-Dateien
- Commands
- Menue-Eintraege
- Tests
- optionale User-Einstellungen

Dadurch kann ein Fork ein Feature entfernen, ohne an zehn Stellen suchen zu
muessen.

### 2. Datengetriebene Konfiguration

Viele Dinge sollten nicht in Code versteckt sein, sondern in einfachen
Konfigurationsdateien.

Empfohlen:

- `toml` fuer Projekt- und Feature-Konfiguration
- `json` nur, wenn ein Zielprogramm es erwartet
- `yaml` vermeiden, wenn es nicht noetig ist
- Python-Code nur fuer Logik

Beispiel:

```toml
[feature]
id = "screenshots"
name = "Screenshots"
enabled_by_default = true

packages = [
  "grim",
  "slurp",
  "satty",
  "wl-clipboard",
]

commands = [
  "capture screenshot",
]

menu_entries = [
  "Capture/Screenshot",
]
```

### 3. Stabile Enduser-CLI

Enduser sollten weiterhin einfache Befehle verwenden koennen:

```bash
omarchy theme set catppuccin
omarchy theme list
omarchy update
omarchy capture screenshot
omarchy toggle waybar
omarchy refresh hyprland
```

Direkte Kompatibilitaetsnamen koennen weiterhin angeboten werden:

```bash
omarchy-theme-set catppuccin
omarchy-capture-screenshot
omarchy-toggle-waybar
```

Intern sollten diese Namen aber nur Wrapper sein.

### 4. Einfache Anpassbarkeit fuer Forks

Ein Fork sollte hauptsaechlich diese Dateien aendern muessen:

```text
customization/profile.toml
customization/features/*.toml
customization/packages/*.toml
customization/menus/*.toml
customization/themes/*
customization/config/*
```

Wer zum Beispiel keine Webapps will, deaktiviert ein Feature:

```toml
[features]
webapps = false
voice = false
screenshots = true
theme = true
hyprland = true
```

Das ist einfacher als Scripts, Package-Listen, Menues und Tests manuell zu
bereinigen.

## Empfohlene Projektstruktur

```text
.
├── pyproject.toml
├── README.md
├── app/
│   ├── bin/
│   │   ├── omarchy
│   │   └── compat/
│   │       ├── omarchy-theme-set
│   │       ├── omarchy-capture-screenshot
│   │       └── ...
│   ├── src/
│   │   └── omarchy/
│   │       ├── __init__.py
│   │       ├── cli/
│   │       │   ├── main.py
│   │       │   ├── commands.py
│   │       │   ├── help.py
│   │       │   └── compat.py
│   │       ├── core/
│   │       │   ├── paths.py
│   │       │   ├── process.py
│   │       │   ├── files.py
│   │       │   ├── state.py
│   │       │   ├── config.py
│   │       │   └── errors.py
│   │       ├── features/
│   │       │   ├── loader.py
│   │       │   ├── model.py
│   │       │   ├── installer.py
│   │       │   └── registry.py
│   │       ├── system/
│   │       │   ├── pacman.py
│   │       │   ├── aur.py
│   │       │   ├── systemd.py
│   │       │   ├── hyprland.py
│   │       │   ├── notifications.py
│   │       │   └── desktop.py
│   │       ├── domains/
│   │       │   ├── theme.py
│   │       │   ├── refresh.py
│   │       │   ├── menu.py
│   │       │   ├── launch.py
│   │       │   ├── update.py
│   │       │   ├── capture.py
│   │       │   └── toggles.py
│   │       └── ui/
│   │           ├── picker.py
│   │           └── terminal.py
│   └── tests/
│       ├── test_cli.py
│       ├── test_features.py
│       ├── test_profile.py
│       ├── test_theme.py
│       ├── test_refresh.py
│       └── test_packages.py
├── customization/
│   ├── profile.toml
│   ├── features/
│   │   ├── core.toml
│   │   ├── hyprland.toml
│   │   ├── waybar.toml
│   │   ├── theme.toml
│   │   ├── screenshots.toml
│   │   ├── webapps.toml
│   │   └── development.toml
│   ├── packages/
│   │   ├── base.toml
│   │   ├── desktop.toml
│   │   ├── development.toml
│   │   └── optional.toml
│   ├── menus/
│   │   ├── main.toml
│   │   ├── capture.toml
│   │   ├── toggle.toml
│   │   └── system.toml
│   ├── config/
│   │   ├── hypr/
│   │   ├── waybar/
│   │   ├── walker/
│   │   └── ...
│   ├── themes/
│   │   ├── catppuccin/
│   │   └── gruvbox/
│   ├── templates/
│   │   ├── themed/
│   │   └── user/
│   └── applications/
└── project/
    └── docs/
        ├── architecture.md
        ├── workplan.md
        └── rewrite-reference.md
```

## Die wichtigsten Bausteine

### `customization/profile.toml`

Dies ist die zentrale Datei fuer Forks.

Beispiel:

```toml
[project]
name = "my-omarchy"
display_name = "My Omarchy"

[defaults]
browser = "chromium"
terminal = "alacritty"
editor = "nvim"
theme = "catppuccin"

[features]
core = true
hyprland = true
waybar = true
theme = true
screenshots = true
screenrecording = false
webapps = false
voice = false
development = true
```

Ein Fork kann dadurch sehr viel anpassen, ohne Python-Code zu beruehren.

### Feature-Dateien

Jedes Feature bekommt eine eigene Datei unter `customization/features/`.

Beispiel `customization/features/screenshots.toml`:

```toml
[feature]
id = "screenshots"
name = "Screenshots"
description = "Screenshot support for Wayland"

requires = [
  "hyprland",
]

packages = [
  "grim",
  "slurp",
  "satty",
  "wl-clipboard",
]

commands = [
  "capture screenshot",
]

menu_entries = [
  "capture.screenshot",
]

configs = []
```

Beispiel `customization/features/waybar.toml`:

```toml
[feature]
id = "waybar"
name = "Waybar"

requires = [
  "hyprland",
]

packages = [
  "waybar",
]

commands = [
  "toggle waybar",
  "restart waybar",
  "refresh waybar",
]

configs = [
  "waybar/config.jsonc",
  "waybar/style.css",
]
```

### Commands

Commands sollten in Python registriert werden, aber ihre Anzeige und Aktivierung
sollten von Features abhaengen.

Beispiel:

```python
Command(
  route=("capture", "screenshot"),
  feature="screenshots",
  summary="Take a screenshot",
  handler=capture.screenshot,
)
```

Wenn `screenshots = false` im Profil steht, erscheint der Befehl nicht im Menue
und kann optional eine klare Meldung ausgeben:

```text
Feature is disabled: screenshots
```

### Menues

Menues sollten Daten sein, nicht lange `case`-Bloecke.

Beispiel `customization/menus/capture.toml`:

```toml
[[entry]]
id = "screenshot"
label = "Screenshot"
icon = "camera"
command = ["omarchy", "capture", "screenshot"]
feature = "screenshots"

[[entry]]
id = "screenrecording"
label = "Screen recording"
icon = "video"
command = ["omarchy", "capture", "screenrecording"]
feature = "screenrecording"
```

Der Menue-Code filtert automatisch deaktivierte Features heraus.

### Packages

Paketlisten sollten nicht in Install-Scripts versteckt sein.

Beispiel:

```toml
[packages]
base = [
  "base-devel",
  "git",
  "curl",
  "jq",
]

desktop = [
  "hyprland",
  "waybar",
  "walker",
]
```

Features koennen eigene Packages ergaenzen. Der Installer berechnet daraus die
tatsaechlich benoetigte Paketliste.

### Config Refresh

Config-Dateien sollten deklarativ bekannt sein.

Ein Feature sagt:

```toml
configs = [
  "hypr/hyprland.lua",
  "hypr/bindings.lua",
]
```

Dann kann der Code automatisch:

- Default-Config installieren
- User-Config sichern
- User-Config aktualisieren
- anzeigen, welche Dateien zu welchem Feature gehoeren

Das macht Forks leichter, weil entfernte Features auch ihre Configs verlieren.

## Empfohlene Kernmodule

### `core.paths`

Eine zentrale Quelle fuer Pfade:

- Projektpfad
- Configpfad
- Statepfad
- Cachepfad
- Theme-Pfad
- Feature-Pfad
- User-Overrides

Keine anderen Module sollten Pfade per String zusammenbauen.

### `core.process`

Ein Wrapper fuer externe Befehle:

- `run()`
- `check()`
- `capture()`
- `sudo()`
- `background()`

Vorteile:

- einheitliche Fehler
- einfachere Tests
- weniger duplizierte `subprocess`-Aufrufe

### `features.loader`

Laedt:

- `customization/profile.toml`
- alle `customization/features/*.toml`
- User-Overrides

Prueft:

- unbekannte Features
- fehlende Abhaengigkeiten
- deaktivierte Pflichtfeatures
- doppelte Command-Routen

### `features.installer`

Berechnet aus aktivierten Features:

- benoetigte Pakete
- benoetigte Configs
- benoetigte Services

Der Installer sollte keine grossen festen Listen enthalten, sondern aus den
Feature-Dateien arbeiten.

### `domains.theme`

Zustaendig fuer:

- Theme-Liste
- aktuelles Theme
- Theme anwenden
- Templates rendern
- Hintergrund setzen
- App-spezifische Theme-Schritte

### `domains.refresh`

Zustaendig fuer:

- Config-Dateien installieren
- Backups erstellen
- Unterschiede anzeigen
- einzelne Features refreshen

### `domains.toggles`

Zustaendig fuer:

- Feature-Flags
- User-Toggles
- State-Dateien
- Status anzeigen

## Installationsmodell

Der Neubau sollte Installation und laufende Verwaltung trennen.

### Installation

```bash
omarchy install
```

Macht:

1. Profil laden
2. aktive Features berechnen
3. Paketliste berechnen
4. Pakete installieren
5. Configs installieren
6. Services aktivieren

### Laufende Verwaltung

```bash
omarchy update
omarchy refresh
omarchy theme set catppuccin
omarchy feature list
omarchy feature enable screenshots
omarchy feature disable webapps
```

Features sollten auch nach der Installation verwaltbar sein.

## Neue Enduser-Kommandos

Neben bekannten Omarchy-Kommandos waeren fuer einen Neubau diese Befehle sehr
hilfreich:

```bash
omarchy feature list
omarchy feature show <feature>
omarchy feature enable <feature>
omarchy feature disable <feature>
omarchy profile check
omarchy profile explain
omarchy doctor
omarchy doctor --json
omarchy config list
omarchy config refresh <path>
omarchy config refresh-feature <feature>
```

Diese Befehle machen das System fuer Forks und User nachvollziehbarer.

## Anpassbarkeit fuer Forks

Ein Fork sollte drei einfache Wege haben, etwas zu aendern.

### 1. Feature deaktivieren

```toml
[features]
screenrecording = false
webapps = false
voice = false
```

### 2. Packages ueberschreiben

```toml
[packages.remove]
base = [
  "spotify",
  "obsidian",
]

[packages.add]
desktop = [
  "libreoffice-fresh",
]
```

### 3. Defaults aendern

```toml
[defaults]
browser = "firefox"
terminal = "ghostty"
editor = "code"
theme = "gruvbox"
```

Diese Anpassungen sollten ohne Python-Code funktionieren.

## User-Overrides

Neben Projektdefaults sollte es User-Overrides geben:

```text
~/.config/omarchy/profile.toml
~/.config/omarchy/features/*.toml
~/.config/omarchy/themes/*
```

Reihenfolge:

1. Projektdefaults
2. Fork-Profil
3. User-Overrides

So koennen Forks eigene Defaults setzen, ohne User-Anpassungen zu zerstoeren.

## Was in Python gehoert

Python ist gut fuer:

- CLI-Routing
- Feature-Aufloesung
- Profilvalidierung
- Paketlisten berechnen
- Config-Dateien kopieren
- Backups
- Theme-Templates
- JSON von `hyprctl` auswerten
- Menueeintraege filtern
- Tests
- Fehlerbehandlung
- Status- und Doctor-Ausgaben

## Was extern bleiben darf

Diese Tools duerfen weiter extern aufgerufen werden:

- `pacman`
- `yay` oder anderer AUR-Helper
- `systemctl`
- `loginctl`
- `hyprctl`
- `walker`
- `grim`
- `slurp`
- `satty`
- `wpctl`
- `brightnessctl`
- `nmcli`

Der Unterschied zum alten Projekt: Externe Tools werden zentral und bewusst
aufgerufen, nicht verstreut in vielen Scripts.

## Was nicht in den Kern gehoert

Der Kern sollte klein bleiben. Diese Dinge sollten Features bleiben:

- Webapps
- AI-Tools
- Voice-Dictation
- Screenrecording
- Transcoding
- Windows-VM
- spezielle Editor-Setups
- spezielle Browser-Setups
- optionale Cloud-Tools

Dadurch bleibt ein Minimal-Fork leicht.

## Empfohlene Feature-Gruppen

### Pflichtfeatures

- `core`
- `hyprland`
- `terminal`
- `menu`
- `theme`
- `refresh`

### Empfohlene Standardfeatures

- `waybar`
- `notifications`
- `screenshots`
- `audio`
- `network`
- `power`
- `updates`

### Optionale Features

- `screenrecording`
- `ocr`
- `transcoding`
- `webapps`
- `development`
- `ai`
- `voice`
- `windows-vm`
- `security-fido2`
- `security-fingerprint`

Diese Trennung hilft Forks, das Projekt gezielt kleiner zu machen.

## Beispiel: Feature-Lebenszyklus

Wenn ein User `screenshots` aktiviert:

1. `customization/profile.toml` setzt `screenshots = true`
2. Feature-Loader liest `customization/features/screenshots.toml`
3. Installer ergaenzt Screenshot-Packages
4. CLI zeigt `omarchy capture screenshot`
5. Menue zeigt Screenshot-Eintrag
6. Tests pruefen, dass der Command registriert ist

Wenn ein Fork `screenshots = false` setzt:

1. Packages werden nicht installiert
2. Menue-Eintrag verschwindet
3. Command ist ausgeblendet oder meldet deaktiviertes Feature
4. Configs und Services werden nicht installiert

Das ist wartbarer als manuelles Loeschen an vielen Stellen.

## Testing-Strategie

Tests sollten nicht erst spaet kommen. Sie sind besonders wichtig, weil das
Projekt viele Systemgrenzen beruehrt.

### Schnelle Tests

Diese Tests laufen ohne echte Systemaenderung:

- Profil laden
- Features aktivieren/deaktivieren
- Paketliste berechnen
- Command-Routen pruefen
- Menue-Eintraege filtern
- Theme-Templates rendern
- Config-Backups simulieren

### Integrations-Tests

Diese Tests duerfen externe Tools mocken:

- `pacman`
- `hyprctl`
- `systemctl`
- `walker`

### Manuelle Systemtests

Diese bleiben fuer echte Desktop-Funktionen noetig:

- Theme anwenden
- Screenshot aufnehmen
- Waybar refreshen
- Hyprland-Toggle pruefen
- Login/Install pruefen

## Empfohlene Migrationsfreie Umsetzung

Da es ein echter Neubau ist, sollte man nicht versuchen, alle alten Dateien
direkt zu uebernehmen. Besser:

1. Minimalen Python-Kern bauen
2. Feature-System bauen
3. Profil laden und validieren
4. CLI bauen
5. Theme und Config-Refresh bauen
6. Hyprland, Waybar und Menu bauen
7. Package-Installation bauen
8. optionale Features einzeln hinzufuegen

Erst wenn der Kern stabil ist, sollten viele optionale Features nachgezogen
werden.

## Minimaler erster Meilenstein

Der erste sinnvolle Meilenstein:

```text
omarchy --help
omarchy feature list
omarchy profile check
omarchy theme list
omarchy theme set <name>
omarchy refresh <config>
omarchy toggle <name>
omarchy capture screenshot
```

Dazu:

- `customization/profile.toml`
- `customization/features/core.toml`
- `customization/features/theme.toml`
- `customization/features/hyprland.toml`
- `customization/features/screenshots.toml`
- einfache Tests

Wenn dieser Meilenstein gut funktioniert, ist die Architektur tragfaehig.

## Technische Empfehlung

Empfohlen:

- Python 3.12 oder neuer
- `argparse` statt grossem CLI-Framework
- `tomllib` fuer TOML lesen
- `pathlib.Path` fuer Pfade
- `dataclasses` fuer einfache Modelle
- `pytest` fuer Tests
- `ruff` fuer Linting und Formatierung
- wenige Dependencies

Nicht empfohlen:

- Plugin-System am Anfang
- Datenbank
- Web-UI
- komplexer Daemon
- eigener Package-Manager
- eigene Template-Sprache, wenn einfache Platzhalter reichen

## Architektur in einem Satz

Das neue Projekt sollte ein kleines, datengetriebenes Python-System sein, bei dem
Features deklarieren, welche Pakete, Configs, Commands und Menue-Eintraege sie
mitbringen, und bei dem Forks hauptsaechlich TOML-Dateien statt Programmcode
aendern muessen.

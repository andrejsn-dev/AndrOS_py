# Python Rewrite Architecture

Diese Empfehlung beschreibt einen einfachen, wartbaren Rewrite dieses Omarchy-Forks
in Python. Das Ziel ist nicht, alles auf einmal neu zu bauen. Das Ziel ist, das
gleiche Ergebnis wie heute zu behalten und die Umsetzung in kleinen Schritten
moeglich zu machen.

## Ausgangslage

Das Projekt besteht aktuell vor allem aus kleinen Shell-Kommandos:

- ca. 248 ausfuehrbare Dateien in `bin/omarchy-*`
- ein zentraler Router in `bin/omarchy`
- ca. 82 Install-Scripts unter `install/`
- viele Daten, Configs, Templates, Themes und Assets unter `config/`, `default/`,
  `themes/` und `applications/`

Die wichtigsten Command-Gruppen sind:

| Gruppe | Anzahl | Bedeutung |
| --- | ---: | --- |
| `theme` | 19 | Themes, Farben, Hintergrundbilder, App-Themes |
| `launch` | 18 | Programme starten oder fokussieren |
| `restart` | 17 | Desktop-Komponenten neu starten |
| `update` | 16 | System- und Omarchy-Updates |
| `refresh` | 16 | Default-Configs nach `~/.config` kopieren |
| `hyprland` | 16 | Fenster, Monitore und Hyprland-Toggles |
| `toggle` | 11 | Feature-Schalter ueber State-Dateien |
| `pkg` | 9 | Pacman- und AUR-Helfer |
| `menu` | 8 | Walker-Menues |

Der Rewrite sollte diese Struktur respektieren. Die CLI ist die wichtigste
oeffentliche Schnittstelle. Befehle wie `omarchy theme set`, `omarchy pkg add`
und direkte Programme wie `omarchy-theme-set` sollten weiter funktionieren.

## Grundentscheidung

Empfohlen wird:

> Python-Kernbibliothek plus kompatible CLI-Schicht plus einfache Wrapper fuer
> alte Command-Namen.

Nicht empfohlen wird:

- ein grosser Python-Monolith
- ein sofortiger Komplett-Rewrite aller Shell-Scripts
- zu viele Frameworks oder Abstraktionen
- eine Architektur, bei der man erst viel Python-Magie verstehen muss

Python sollte die Orchestrierung, Validierung, Fehlerbehandlung, Tests und
strukturierte Datenverarbeitung uebernehmen. Externe Linux-Tools wie `pacman`,
`hyprctl`, `systemctl`, `grim`, `slurp`, `walker`, `wpctl` und `brightnessctl`
duerfen weiter als Programme aufgerufen werden.

## Zielstruktur

```text
.
├── bin/
│   ├── omarchy
│   ├── omarchy-theme-set
│   ├── omarchy-pkg-add
│   └── ...
├── src/
│   └── omarchy/
│       ├── __init__.py
│       ├── cli/
│       │   ├── __init__.py
│       │   ├── main.py
│       │   ├── registry.py
│       │   ├── dispatch.py
│       │   └── help.py
│       ├── core/
│       │   ├── __init__.py
│       │   ├── paths.py
│       │   ├── process.py
│       │   ├── files.py
│       │   ├── output.py
│       │   ├── state.py
│       │   └── errors.py
│       ├── commands/
│       │   ├── __init__.py
│       │   ├── theme.py
│       │   ├── refresh.py
│       │   ├── pkg.py
│       │   ├── launch.py
│       │   ├── hyprland.py
│       │   ├── toggle.py
│       │   ├── restart.py
│       │   ├── system.py
│       │   └── battery.py
│       ├── linux/
│       │   ├── __init__.py
│       │   ├── pacman.py
│       │   ├── aur.py
│       │   ├── hyprctl.py
│       │   ├── systemd.py
│       │   ├── notify.py
│       │   └── desktop.py
│       ├── theme/
│       │   ├── __init__.py
│       │   ├── model.py
│       │   ├── templates.py
│       │   ├── backgrounds.py
│       │   └── apply.py
│       ├── install/
│       │   ├── __init__.py
│       │   ├── runner.py
│       │   └── stages.py
│       └── menu/
│           ├── __init__.py
│           ├── picker.py
│           └── entries.py
├── tests/
│   ├── test_cli.py
│   ├── test_registry.py
│   ├── test_refresh.py
│   ├── test_theme_templates.py
│   └── test_process.py
├── pyproject.toml
├── config/
├── default/
├── themes/
└── install/
```

Die Ordner `config/`, `default/`, `themes/`, `applications/` und grosse Teile
von `install/` bleiben am Anfang unveraendert. Sie sind Daten und muessen nicht
sofort in Python uebersetzt werden.

## Einfache Modulregeln

Damit die Architektur auch fuer weniger erfahrene Programmierer wartbar bleibt:

1. Ein Modul soll eine klare Aufgabe haben.
2. Command-Dateien in `commands/` sollen kurz bleiben.
3. Wiederverwendbare Logik gehoert nach `core/`, `linux/`, `theme/` oder `menu/`.
4. Keine globale Logik beim Import ausfuehren.
5. Jede Command-Funktion bekommt `argv` oder klare Parameter und gibt einen
   Exit-Code zurueck.
6. Externe Programme werden nur ueber `core.process.run()` aufgerufen.
7. Pfade werden nur ueber `core.paths` gebaut.
8. Dateioperationen laufen ueber `pathlib.Path` und Hilfsfunktionen aus
   `core.files`.
9. Komplexe Shell-Pipes werden nicht 1:1 nachgebaut, sondern mit Python geparst,
   wenn JSON oder strukturierte Daten vorhanden sind.
10. Fuer riskante Aktionen zuerst kleine Tests schreiben.

## CLI-Design

Der erste Python-Baustein sollte der Router sein. Er ersetzt `bin/omarchy`, ruft
am Anfang aber weiterhin alte Shell-Kommandos auf.

Der Router braucht vier einfache Teile:

| Datei | Aufgabe |
| --- | --- |
| `cli/main.py` | Einstiegspunkt, Argumente lesen |
| `cli/registry.py` | Liste aller bekannten Kommandos |
| `cli/dispatch.py` | Route aufloesen und Handler starten |
| `cli/help.py` | Help, JSON, Markdown und Checks ausgeben |

Eine Command-Definition sollte einfach aussehen:

```python
Command(
  route=("theme", "set"),
  binary="omarchy-theme-set",
  summary="Apply an Omarchy theme",
  args="<theme-name>",
  examples=("omarchy theme list", "omarchy theme set \"Tokyo Night\""),
  handler=theme.set_theme,
)
```

Fuer alte Shell-Kommandos kann der Handler leer bleiben. Dann startet der Router
einfach das passende Programm aus `bin/`.

```python
Command(
  route=("capture", "screenshot"),
  binary="omarchy-capture-screenshot",
  summary="Take a screenshot",
  args="[smart|region|window|fullscreen]",
  shell_fallback=True,
)
```

So kann jedes Kommando einzeln migriert werden, ohne die restliche CLI zu
brechen.

## Wrapper in `bin/`

Die alten direkten Programmnamen sollten erhalten bleiben. Ein Wrapper darf sehr
klein sein:

```bash
#!/bin/bash
exec omarchy theme set "$@"
```

Das ist fuer Kompatibilitaet wichtig, weil Configs, Keybindings, Waybar,
Walker-Menues und externe Nutzer oft direkte Namen wie `omarchy-theme-set`
aufrufen.

## Zentrale Hilfsfunktionen

### `core.paths`

Dieses Modul kennt alle wichtigen Pfade:

- Omarchy-Installationspfad
- `~/.config/omarchy`
- `~/.local/state/omarchy`
- `~/.local/share/omarchy`
- Default-Config-Pfad
- User-Config-Pfad
- Theme-Pfade

Beispiel:

```python
def omarchy_path() -> Path:
  return Path(os.environ.get("OMARCHY_PATH", Path.home() / ".local/share/omarchy"))
```

### `core.process`

Alle externen Programme laufen ueber dieses Modul. Dadurch sind Tests einfacher
und Fehler einheitlicher.

Aufgaben:

- Befehl starten
- stdout/stderr erfassen
- Exit-Code pruefen
- optional `sudo`
- optional Hintergrundprozess
- klare Fehlermeldungen

### `core.files`

Dieses Modul uebernimmt Dateioperationen:

- Datei kopieren
- Verzeichnis kopieren
- Backup erstellen
- Symlink ersetzen
- Datei atomar schreiben
- Diff fuer ersetzte Configs anzeigen

Das heutige `omarchy-refresh-config` ist ein guter Kandidat fuer dieses Modul.

### `core.state`

Dieses Modul verwaltet Feature-Flags und State-Dateien unter
`~/.local/state/omarchy`.

Das ersetzt einfache Scripts wie `omarchy-state` und Teile von `omarchy-toggle`.

## Command-Gruppen

### `theme`

Diese Gruppe profitiert stark von Python.

Empfohlene Dateien:

| Datei | Aufgabe |
| --- | --- |
| `theme/model.py` | `colors.toml` lesen und validieren |
| `theme/templates.py` | `{{ accent }}`, `{{ accent_rgb }}` usw. ersetzen |
| `theme/backgrounds.py` | Background-Auswahl und Cache |
| `theme/apply.py` | Theme atomar vorbereiten und aktivieren |
| `commands/theme.py` | CLI-Funktionen fuer `theme list`, `theme set`, `theme current` |

Wichtig: `theme set` sollte weiter in zwei Phasen arbeiten:

1. neues Theme in `current/next-theme` vorbereiten
2. erst danach nach `current/theme` verschieben

Das macht Theme-Wechsel robuster.

### `refresh`

Diese Gruppe ist gut als frueher Python-Kandidat geeignet.

Das Muster ist einfach:

1. Quelle unter `config/` finden
2. Ziel unter `~/.config/` bestimmen
3. Zielverzeichnis anlegen
4. vorhandene Datei sichern
5. neue Datei kopieren
6. Backup loeschen, wenn sich nichts geaendert hat
7. sonst Diff anzeigen

Diese Logik sollte einmal in `core.files.refresh_config()` stehen und von allen
Refresh-Kommandos genutzt werden.

### `pkg`

Diese Gruppe sollte nicht zu frueh komplett ersetzt werden, weil sie direkt in
Systempakete eingreift.

Empfohlen:

- `pacman -Q` und `pacman -S` weiter extern aufrufen
- zuerst nur `pkg present`, `pkg missing`, `pkg add`, `pkg drop` kapseln
- AUR spaeter behandeln
- alle Paketbefehle ueber `linux.pacman` und `linux.aur` fuehren

### `hyprland`

Hier sollte Python vor allem JSON parsen.

Statt:

```bash
hyprctl monitors -j | jq ...
```

besser:

```python
monitors = hyprctl_json("monitors")
```

Dann kann Python die Monitorliste direkt auswerten. Das macht Tests leichter und
entfernt viele kleine `jq`-Abhaengigkeiten aus der eigenen Logik.

### `launch`

Diese Gruppe sollte pragmatisch bleiben. Programme starten ist oft nur ein
externer Aufruf.

Empfohlen:

- Fensterlisten ueber `hyprctl clients -j` strukturiert lesen
- Matching in Python machen
- Startbefehle bewusst einfach halten
- kein komplizierter Prozessmanager bauen

### `menu`

`omarchy-menu` ist aktuell sehr gross. Dieses Script sollte nicht als erstes
komplett uebersetzt werden.

Empfohlen:

1. `menu.picker` bauen: eine einfache Funktion, die Optionen an Walker uebergibt.
2. Menue-Eintraege als Datenstruktur ablegen.
3. Ein Untermenue nach dem anderen migrieren.

Beispiel:

```python
MenuEntry(label="Screenshot", command=("omarchy", "capture", "screenshot"))
```

So wird aus vielen `case`-Bloecken nach und nach einfache Datenkonfiguration.

### `install`

Die Installationslogik ist riskant und sollte spaet migriert werden.

Am Anfang reicht:

- `install.sh` bleibt Shell
- Python kann spaeter nur den Runner und das Logging uebernehmen
- die vorhandenen `install/*/all.sh`-Stufen bleiben zunaechst bestehen

Langfristig kann `install/runner.py` die Stufen ausfuehren:

```text
preflight -> packaging -> config -> login -> post-install -> first-run
```

Aber: Installations-Scripts duerfen erst migriert werden, wenn CLI, Package- und
Config-Module stabil sind.

## Migrationsplan

### Phase 1: Python-Projekt anlegen

Ziele:

- `pyproject.toml` anlegen
- `src/omarchy/` anlegen
- `pytest` und `ruff` einrichten
- `core.paths`, `core.process`, `cli.registry` starten

Noch kein Verhalten aendern.

### Phase 2: Router ersetzen

Ziele:

- `bin/omarchy` ruft Python auf
- `omarchy --help` bleibt gleichwertig
- `omarchy commands --json` bleibt stabil
- `omarchy commands --check` bleibt stabil
- alle alten `bin/omarchy-*` werden weiter gefunden

Bestehender Test:

```bash
bash test/omarchy-cli-test.sh
```

Dieser Test muss nach Phase 2 weiter laufen.

### Phase 3: Kleine sichere Kommandos migrieren

Gute erste Kandidaten:

- `omarchy-cmd-present`
- `omarchy-cmd-missing`
- `omarchy-state`
- `omarchy-toggle`
- `omarchy-battery-*`
- `omarchy-font-list`
- `omarchy-font-current`
- `omarchy-theme-list`
- `omarchy-theme-current`

Diese Kommandos sind klein und haben wenig Risiko.

### Phase 4: Config und Theme migrieren

Ziele:

- `refresh-config` nach Python
- `theme list/current/set` nach Python
- Template-Erzeugung nach Python
- `colors.toml` mit `tomllib` lesen

Diese Phase bringt den groessten Wartbarkeitsgewinn.

### Phase 5: Hyprland und Launch migrieren

Ziele:

- `hyprctl ... -j` in Python parsen
- Fenster- und Monitorlogik testen
- `launch-or-focus` nach Python
- einfache Hyprland-Toggles migrieren

### Phase 6: Package- und Update-Kommandos migrieren

Ziele:

- `pkg present/missing/add/drop`
- `update-*`
- bessere Fehlermeldungen
- keine versteckten `pacman`-Aufrufe ausserhalb von `linux.pacman`

Diese Phase braucht besonders vorsichtige Tests, weil sie das System veraendert.

### Phase 7: Menue und Installer

Ziele:

- grosse Menues in Datenstrukturen ueberfuehren
- Install-Runner vereinfachen
- alte Shell-Stufen nur ersetzen, wenn sie dadurch wirklich einfacher werden

Diese Phase kommt zuletzt.

## Was bewusst nicht sofort migriert wird

Diese Teile sollten am Anfang bleiben, wie sie sind:

- Themes und Bilder unter `themes/`
- Config-Dateien unter `config/` und `default/`
- `.desktop` Dateien
- Lua-Konfiguration fuer Hyprland
- QML/Plymouth/SDDM Assets
- Install-Shell-Scripts
- sehr spezielle Media-Workflows wie Transcoding oder Screenrecording

Das reduziert Risiko und haelt den Rewrite ueberschaubar.

## Fehlerbehandlung

Jedes Command sollte eine klare Regel haben:

- `0`: erfolgreich
- `1`: normaler Fehler, z.B. fehlendes Argument
- `2`: falsche CLI-Nutzung
- andere Codes nur, wenn ein externes Programm sie sinnvoll liefert

Fehler sollen knapp und konkret sein:

```text
Theme 'foo' does not exist
Package 'bar' did not install
Config source does not exist: config/hypr/hyprlock.conf
```

## Tests

Empfohlene Tests:

| Testdatei | Inhalt |
| --- | --- |
| `tests/test_cli.py` | Help, Dispatch, Aliases |
| `tests/test_registry.py` | Command-Metadaten, doppelte Routen |
| `tests/test_refresh.py` | Config-Kopien, Backups, Diff-Verhalten |
| `tests/test_theme_templates.py` | Template-Ersetzung, RGB-Werte |
| `tests/test_state.py` | Flags setzen und loeschen |
| `tests/test_process.py` | Externe Befehle mocken |

Der vorhandene Shell-Test sollte erst einmal bleiben. Er ist ein guter
Kompatibilitaetstest fuer die alte CLI.

## Einfache Coding-Regeln fuer den Rewrite

- Eine Funktion sollte meistens unter 40 Zeilen bleiben.
- Eine Datei sollte nur wachsen, solange sie noch leicht zu ueberblicken ist.
- Keine Funktion soll sowohl Argumente parsen, Dateien aendern und externe
  Programme starten. Diese Aufgaben trennen.
- Erst Daten vorbereiten, dann System aendern.
- Bei riskanten Aktionen vorher pruefen, ob Quelle und Ziel existieren.
- Fuer JSON-Ausgaben externer Tools immer Python-JSON-Parsing verwenden.
- Keine `shell=True`, ausser es gibt einen sehr konkreten Grund.
- Wenn `shell=True` noetig ist, muss der Code kommentieren, warum.
- Keine stillen Fehler bei Datei- oder Paketoperationen.
- Neue Python-Kommandos immer mit Tests absichern.

## Beispiel: Ein einfacher Command

```python
from omarchy.core.process import command_exists


def cmd_present(argv: list[str]) -> int:
  if not argv:
    print("Usage: omarchy-cmd-present <command...>")
    return 2

  for name in argv:
    if not command_exists(name):
      return 1

  return 0
```

Das ist bewusst einfach. Solche Kommandos sind gute erste Migrationsziele.

## Beispiel: Refresh-Logik

```python
def refresh_config(relative_path: str) -> int:
  source = paths.default_config_path(relative_path)
  target = paths.user_config_path(relative_path)

  if not source.exists():
    print(f"Config source does not exist: {source}")
    return 1

  files.copy_with_backup(source, target)
  return 0
```

Die eigentliche Backup-Logik liegt in `core.files`. Dadurch bleiben Commands
kurz.

## Abschluss-Empfehlung

Der Rewrite sollte mit dem Router und den kleinen sicheren Kommandos beginnen.
Danach kommen `refresh` und `theme`, weil dort Python den groessten Nutzen bringt.
`pkg`, `update`, `install`, grosse Menues und Spezialworkflows sollten spaeter
kommen.

Die wichtigste Regel ist: Nach jedem Schritt muss das alte Verhalten noch
funktionieren. Der Rewrite ist erfolgreich, wenn man ihn jederzeit unterbrechen
kann und das System trotzdem benutzbar bleibt.

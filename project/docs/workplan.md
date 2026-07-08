# New Write Work Plan

Dieser Arbeitsplan beschreibt die Umsetzung des neuen Omarchy-aehnlichen
Projekts von Grund auf. Ziel ist gleiche Enduser-Funktionalitaet, aber bessere
Wartbarkeit, klare Feature-Grenzen und einfache Anpassbarkeit fuer Forks.

## Arbeitsweise

- Immer in kleinen, testbaren Schritten arbeiten.
- Nach jeder Phase muss ein nutzbarer Zwischenstand existieren.
- Features werden erst als Datenmodell beschrieben, dann technisch umgesetzt.
- Externe Linux-Tools werden zentral ueber Python-Wrapper aufgerufen.
- Keine grossen Refactorings ohne konkretes Ziel.
- Jede neue Funktion bekommt mindestens einen einfachen Test, wenn sie ohne
  echten Desktop getestet werden kann.

## Definition von Fertig

Eine Aufgabe gilt als fertig, wenn:

- der Code laeuft
- relevante Tests vorhanden sind
- `ruff` keine offensichtlichen Probleme meldet
- die CLI eine klare Fehlermeldung ausgibt
- die Dokumentation oder Beispielkonfiguration angepasst wurde
- deaktivierte Features nicht in Menues oder aktiven Paketlisten auftauchen

## Phase 0: Projektentscheidung

Ziel: Rahmen klaeren, bevor Code geschrieben wird.

### Aufgaben

- Projektnamen festlegen.
- Minimalen Funktionsumfang fuer Version 0.1 festlegen.
- Entscheiden, welche Omarchy-Funktionen Pflicht, Standard oder optional sind.
- Entscheiden, ob Kompatibilitaetsbefehle wie `omarchy-theme-set` angeboten
  werden.
- Zielplattform festlegen, z.B. Arch Linux mit Hyprland.

### Ergebnis

- Eine kurze `README.md` mit Ziel, Umfang und Nicht-Zielen.
- Eine Liste der Features fuer Version 0.1.

### Akzeptanzkriterien

- Es ist klar, was in Version 0.1 enthalten ist.
- Es ist klar, was bewusst spaeter kommt.

## Phase 1: Projektgrundlage

Ziel: Python-Projekt sauber anlegen.

### Aufgaben

- `pyproject.toml` erstellen.
- Python-Version festlegen, empfohlen: Python 3.12 oder neuer.
- Paketstruktur unter `app/src/` anlegen.
- Teststruktur unter `app/tests/` anlegen.
- anpassbare Dateien unter `customization/` anlegen.
- Projektdokumentation unter `project/docs/` anlegen.
- `pytest` einrichten.
- `ruff` einrichten.
- Ersten leeren CLI-Einstiegspunkt bauen.

### Zielstruktur

```text
.
├── pyproject.toml
├── README.md
├── app/
│   ├── bin/
│   │   └── omarchy
│   ├── src/
│   │   └── omarchy/
│   │       ├── __init__.py
│   │       ├── cli/
│   │       ├── core/
│   │       ├── features/
│   │       ├── system/
│   │       ├── domains/
│   │       └── ui/
│   └── tests/
├── customization/
│   ├── profile.toml
│   ├── features/
│   ├── packages/
│   ├── menus/
│   ├── config/
│   ├── themes/
│   ├── templates/
│   └── applications/
└── project/
    └── docs/
```

### Ergebnis

- `omarchy --help` startet.
- `pytest` laeuft.
- `ruff` laeuft.

### Akzeptanzkriterien

- `python -m omarchy.cli.main --help` funktioniert.
- `pytest` laeuft ohne Fehler.

## Phase 2: Core-Module

Ziel: Gemeinsame technische Basis schaffen.

### Aufgaben

- `core.paths` bauen.
- `core.process` bauen.
- `core.files` bauen.
- `core.config` bauen.
- `core.state` bauen.
- `core.errors` bauen.

### Module

| Modul | Aufgabe |
| --- | --- |
| `core.paths` | alle Projekt-, Config-, State- und Cache-Pfade |
| `core.process` | externe Programme starten |
| `core.files` | kopieren, sichern, atomar schreiben |
| `core.config` | TOML laden und validieren |
| `core.state` | State-Dateien und Toggles |
| `core.errors` | klare Fehlerklassen |

### Ergebnis

- Zentrale Funktionen fuer Pfade, Prozesse, Dateien und State.

### Akzeptanzkriterien

- Keine anderen Module bauen Pfade per String zusammen.
- Externe Befehle laufen nur ueber `core.process`.
- Tests decken Pfade, Prozess-Mocking und State-Dateien ab.

## Phase 3: Profil und Feature-System

Ziel: Features datengetrieben aktivieren und deaktivieren.

### Aufgaben

- `customization/profile.toml` definieren.
- `customization/features/*.toml` Format definieren.
- `features.model` bauen.
- `features.loader` bauen.
- `features.registry` bauen.
- Abhaengigkeiten zwischen Features pruefen.
- deaktivierte Features filtern.

### Beispiel `customization/profile.toml`

```toml
[project]
name = "omarchy-new"
display_name = "Omarchy New"

[defaults]
browser = "chromium"
terminal = "alacritty"
editor = "nvim"
theme = "catppuccin"

[features]
core = true
hyprland = true
theme = true
waybar = true
screenshots = true
webapps = false
voice = false
```

### Ergebnis

- `omarchy feature list`
- `omarchy feature show <feature>`
- `omarchy profile check`

### Akzeptanzkriterien

- Unbekannte Features werden gemeldet.
- Fehlende Feature-Abhaengigkeiten werden gemeldet.
- Deaktivierte Features werden korrekt gefiltert.

## Phase 4: CLI und Command-Registry

Ziel: Stabile Enduser-CLI bauen.

### Aufgaben

- `cli.commands` bauen.
- Command-Modell definieren.
- Help-Ausgabe bauen.
- Dispatch bauen.
- JSON-Ausgabe fuer Commands bauen.
- Feature-Abhaengigkeit pro Command beruecksichtigen.
- erste Kompatibilitaetswrapper planen.

### Erste Commands

```bash
omarchy --help
omarchy commands
omarchy commands --json
omarchy feature list
omarchy feature show <feature>
omarchy profile check
```

### Ergebnis

- CLI kann Commands anzeigen und ausfuehren.
- Commands koennen an Features gebunden werden.

### Akzeptanzkriterien

- Deaktivierte Feature-Commands erscheinen nicht in der normalen Hilfe.
- `commands --json` ist maschinenlesbar.
- doppelte Routen werden erkannt.

## Phase 5: Package-Modell

Ziel: Pakete aus aktivierten Features berechnen.

### Aufgaben

- `customization/packages/*.toml` definieren.
- Packages aus Features sammeln.
- Package-Overrides aus `customization/profile.toml` unterstuetzen.
- `system.pacman` bauen.
- `system.aur` vorbereiten, aber noch klein halten.

### Erste Commands

```bash
omarchy packages list
omarchy packages explain
omarchy packages install
```

### Ergebnis

- Das Projekt kann zeigen, welche Pakete durch welche Features gebraucht werden.

### Akzeptanzkriterien

- Deaktivierte Features liefern keine Pakete.
- Entfernte Pakete aus Overrides werden nicht installiert.
- Paketliste ist reproduzierbar sortiert.

## Phase 6: Config-Refresh

Ziel: Default-Configs sicher installieren und aktualisieren.

### Aufgaben

- Configs pro Feature deklarieren.
- `domains.refresh` bauen.
- Backup-Logik bauen.
- Diff-Ausgabe bauen.
- Refresh einzelner Dateien bauen.
- Refresh eines kompletten Features bauen.

### Commands

```bash
omarchy config list
omarchy config refresh <path>
omarchy config refresh-feature <feature>
omarchy refresh <path>
```

### Ergebnis

- Configs koennen sicher nach `~/.config` kopiert werden.

### Akzeptanzkriterien

- existierende User-Dateien werden gesichert.
- unveraenderte Backups werden entfernt.
- fehlende Quellen erzeugen klare Fehler.

## Phase 7: Theme-System

Ziel: Themes anwenden und Templates rendern.

### Aufgaben

- `domains.theme` bauen.
- Theme-Liste aus `customization/themes/` lesen.
- aktuelles Theme speichern.
- `colors.toml` mit `tomllib` lesen.
- Template-Rendering bauen.
- RGB-Varianten erzeugen.
- Theme atomar vorbereiten und aktivieren.

### Commands

```bash
omarchy theme list
omarchy theme current
omarchy theme set <theme>
omarchy theme refresh
```

### Ergebnis

- Ein Theme kann angewendet werden.
- Themed Configs werden erzeugt.

### Akzeptanzkriterien

- nicht vorhandene Themes erzeugen klare Fehler.
- Template-Variablen werden korrekt ersetzt.
- Theme-Wechsel laeuft ueber vorbereiteten Zwischenordner.

## Phase 8: Toggles und State

Ziel: Feature- und User-Toggles sauber verwalten.

### Aufgaben

- State-Dateien definieren.
- `domains.toggles` bauen.
- Toggle-Status anzeigen.
- Toggle setzen und loeschen.
- optionale Notification nach Toggle.

### Commands

```bash
omarchy toggle <name>
omarchy toggle list
omarchy state set <name>
omarchy state clear <name>
```

### Ergebnis

- Toggles sind zentral und testbar.

### Akzeptanzkriterien

- Toggle-Dateien landen nur im State-Verzeichnis.
- Status ist reproduzierbar abfragbar.

## Phase 9: Hyprland-Integration

Ziel: Hyprland-Funktionen strukturiert kapseln.

### Aufgaben

- `system.hyprland` bauen.
- `hyprctl -j` zentral parsen.
- Monitorliste lesen.
- Clientliste lesen.
- Dispatch-Funktion bauen.
- einfache Monitor- und Window-Commands bauen.

### Commands

```bash
omarchy hyprland monitors
omarchy hyprland clients
omarchy hyprland monitor scale
omarchy hyprland window close-all
```

### Ergebnis

- Hyprland-Status wird in Python strukturiert verarbeitet.

### Akzeptanzkriterien

- JSON wird ohne `jq` verarbeitet.
- Tests koennen Beispielausgaben von `hyprctl` verwenden.

## Phase 10: Launch und Desktop

Ziel: Apps starten, fokussieren und Default-Programme verwalten.

### Aufgaben

- `domains.launch` bauen.
- Fenster nach Klasse oder Titel suchen.
- vorhandenes Fenster fokussieren.
- sonst Programm starten.
- Defaults fuer Browser, Terminal und Editor lesen.
- Desktop-Dateien optional verwalten.

### Commands

```bash
omarchy launch browser
omarchy launch terminal
omarchy launch editor
omarchy launch or-focus <pattern> <command>
omarchy default browser
omarchy default terminal
omarchy default editor
```

### Ergebnis

- Standard-Apps funktionieren aus Profil und CLI heraus.

### Akzeptanzkriterien

- Startbefehle sind klar im Profil oder Feature definiert.
- kein unnoetiges `shell=True`.

## Phase 11: Menu-System

Ziel: Menues aus Daten statt aus langen Case-Bloecken bauen.

### Aufgaben

- `ui.picker` bauen.
- `customization/menus/*.toml` Format definieren.
- Menue-Eintraege nach Feature filtern.
- Walker-Integration bauen.
- erste Menues migrieren: main, capture, toggle, system.

### Commands

```bash
omarchy menu
omarchy menu capture
omarchy menu toggle
omarchy menu system
```

### Ergebnis

- Menues sind anpassbar, ohne Python-Code zu bearbeiten.

### Akzeptanzkriterien

- deaktivierte Features erscheinen nicht im Menue.
- Menue-Eintraege koennen im TOML geaendert werden.

## Phase 12: Capture und Notifications

Ziel: sichtbare Desktop-Funktionen fuer den Alltag umsetzen.

### Aufgaben

- `domains.capture` bauen.
- Screenshot-Workflow bauen.
- Notification-Wrapper bauen.
- Screenshot-Feature in Menue einhaengen.
- optional Screenrecording spaeter als eigenes Feature.

### Commands

```bash
omarchy capture screenshot
omarchy notification send <title> [body]
```

### Ergebnis

- Screenshot-Funktion ist fuer Enduser nutzbar.

### Akzeptanzkriterien

- Screenshot-Command funktioniert bei aktivem Feature.
- bei fehlenden Tools gibt es klare Fehlermeldungen.

## Phase 13: Update-System

Ziel: Updates nachvollziehbar und modular ausfuehren.

### Aufgaben

- `domains.update` bauen.
- Update-Schritte als Pipeline definieren.
- Pacman- und AUR-Updates trennen.
- Logs schreiben.

### Commands

```bash
omarchy update
omarchy update system
omarchy update aur
omarchy update analyze-logs
```

### Ergebnis

- Update-Prozess ist lesbar und testbar.

### Akzeptanzkriterien

- einzelne Schritte koennen separat ausgefuehrt werden.
- Fehler brechen die Pipeline klar ab.

## Phase 14: Installer

Ziel: aktives Profil installieren.

### Aufgaben

- `omarchy install` bauen.
- aktive Features laden.
- Paketliste berechnen.
- Pakete installieren.
- Configs installieren.
- Services aktivieren.
- Installationslog schreiben.

### Commands

```bash
omarchy install
omarchy install --dry-run
omarchy install --only packages
omarchy install --only configs
```

### Ergebnis

- Ein neues System kann aus dem Profil installiert werden.

### Akzeptanzkriterien

- `--dry-run` zeigt alle geplanten Schritte.
- Installation ist in Logs nachvollziehbar.
- deaktivierte Features werden nicht installiert.

## Phase 15: Kompatibilitaetswrapper

Ziel: bekannte alte Befehlsnamen anbieten.

### Aufgaben

- Liste wichtiger alter Befehle erstellen.
- Wrapper unter `bin/compat/` erzeugen.
- Wrapper testen.
- Dokumentieren, welche Namen kompatibel sind.

### Beispiele

```bash
omarchy-theme-set
omarchy-theme-list
omarchy-refresh-config
omarchy-capture-screenshot
omarchy-toggle-waybar
```

### Ergebnis

- alte Keybindings und User-Gewohnheiten brechen nicht sofort.

### Akzeptanzkriterien

- Wrapper rufen nur neue CLI-Routen auf.
- Wrapper enthalten keine eigene Logik.

## Phase 16: Doctor und Diagnose

Ziel: Usern und Fork-Maintainern Fehlersuche erleichtern.

### Aufgaben

- `omarchy doctor` bauen.
- fehlende Pakete erkennen.
- fehlende externe Tools erkennen.
- Profilprobleme anzeigen.
- aktive Features anzeigen.
- JSON-Ausgabe bauen.

### Commands

```bash
omarchy doctor
omarchy doctor --json
omarchy profile explain
```

### Ergebnis

- Probleme sind ohne Code-Lesen sichtbar.

### Akzeptanzkriterien

- Ausgabe ist kurz, konkret und handlungsorientiert.
- JSON-Ausgabe ist fuer Bugreports nutzbar.

## Phase 17: Dokumentation fuer Forks

Ziel: Anpassung des Projekts einfach machen.

### Aufgaben

- `project/docs/forking.md` schreiben.
- `project/docs/features.md` schreiben.
- `project/docs/profile.md` schreiben.
- Beispielprofile bereitstellen.
- minimale und volle Beispielkonfiguration anbieten.

### Ergebnis

- Ein Fork kann Features entfernen oder Defaults aendern, ohne Code zu lesen.

### Akzeptanzkriterien

- Dokumentation zeigt konkrete Beispiele.
- Feature-Deaktivierung ist beschrieben.
- Package-Overrides sind beschrieben.

## Phase 18: Version 0.1

Ziel: erster brauchbarer Release.

### Muss enthalten

- Profil laden
- Feature-System
- CLI
- Package-Liste berechnen
- Config-Refresh
- Theme-System
- Toggles
- Hyprland-Grundfunktionen
- Launch-Grundfunktionen
- einfache Menues
- Screenshot
- Doctor
- Tests

### Darf spaeter kommen

- Webapps
- Voice
- Screenrecording
- Transcoding
- Windows-VM
- Security-FIDO2
- Fingerprint
- komplexer Installer

### Akzeptanzkriterien

- Ein neuer User kann das System installieren oder zumindest konfigurieren.
- Ein Fork kann Features per `customization/profile.toml` deaktivieren.
- zentrale Commands sind dokumentiert.
- Tests laufen.

## Prioritaeten

### Sehr hoch

1. Core-Module
2. Profil und Feature-System
3. CLI
4. Config-Refresh
5. Theme-System

### Hoch

1. Package-Modell
2. Toggles
3. Hyprland
4. Launch
5. Menues

### Mittel

1. Capture
2. Notifications
3. Update
4. Doctor
5. Kompatibilitaetswrapper

### Niedrig fuer Version 0.1

1. Webapps
2. AI und Voice
3. Screenrecording
4. Transcoding
5. Windows-VM

## Empfohlene Reihenfolge fuer einen Entwickler mit wenig Erfahrung

1. Projektstruktur anlegen.
2. `omarchy --help` bauen.
3. `customization/profile.toml` laden.
4. `customization/features/*.toml` laden.
5. `omarchy feature list` bauen.
6. `omarchy profile check` bauen.
7. Package-Liste aus Features berechnen.
8. Config-Refresh bauen.
9. Theme-Liste bauen.
10. Theme setzen bauen.
11. Toggle-State bauen.
12. einfache Menues bauen.
13. Hyprland-JSON lesen.
14. Launch-or-focus bauen.
15. Screenshot bauen.
16. Doctor bauen.
17. Installer bauen.

## Risiken

### Zu grosse erste Version

Gegenmassnahme: Version 0.1 klein halten und optionale Features spaeter bauen.

### Zu viel Abstraktion

Gegenmassnahme: Datenmodelle einfach halten und nur echte Wiederholung
abstrahieren.

### Systembefehle sind schwer testbar

Gegenmassnahme: alle externen Befehle ueber `core.process` fuehren und in Tests
mocken.

### Forks muessen doch Code aendern

Gegenmassnahme: Profil, Features, Pakete und Menues konsequent als TOML pflegen.

### Installer veraendert zu viel auf einmal

Gegenmassnahme: `--dry-run`, `--only packages`, `--only configs` und klare Logs
von Anfang an einbauen.

## Kurzfassung

Baue zuerst einen kleinen Python-Kern mit Profil, Feature-System und CLI. Danach
kommen Config-Refresh und Themes. Erst wenn diese Basis stabil ist, folgen
Hyprland, Menues, Packages, Updates und Installer. Alles Optionale bleibt ein
Feature, damit Forks das Projekt leicht kleiner machen koennen.

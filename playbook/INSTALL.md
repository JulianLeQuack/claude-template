# Anleitung für Claude: Projekt aus dem Setup-Repo einrichten

Du liest dieses Setup-Repo nur. Du committest nie hinein und pushst nie dorthin. Gearbeitet wird ausschließlich im Ziel-Repo. Das Ziel-Repo ist ein eigenständiges Projekt und enthält am Ende nichts, was nur zum Einrichten gehört.

## Grundidee
`payload/` ist stackunabhängig. Es legt den Prozess fest (Spec → Tests → Implementierung → Verifikation → Review → PR → CI mit Tests, CVE- und Code-Scans), aber keine Sprache und kein Framework. Der Stack kommt an diesen markierten Stellen hinein:

| Stelle | Was du einträgst |
|---|---|
| `Makefile`, Targets `setup` `lint` `format-check` `test` `acceptance` `build` | die Befehle des Stacks |
| `.github/workflows/ci.yml`, Block `TOOLCHAIN`, ggf. `runs-on` | Setup-Actions für den Stack; `macos-latest` nur, wenn der Build macOS braucht (z. B. iOS) |
| `.github/workflows/security.yml`, Block `CODEQL` | CodeQL-Sprache(n), ggf. `build-mode` |
| `.github/dependabot.yml`, Block `ECOSYSTEMS` | ein Eintrag pro Paketmanager |
| `CLAUDE.md` | Projektname, Stack, wie Akzeptanztests laufen |
| `specs/product.md` | Produktbild aus dem Interview |

Alles andere übernimmst du unverändert.

## Phase 1: Klären
1. Ziel-Repo bestimmen: das Projekt-Repo, das nicht claude-template ist. Gibt es mehrere oder keins, frag nach.
2. Ziel-Repo ansehen: leer, oder schon Code? Bestehender Code und Stack haben Vorrang vor jedem Vorschlag.
3. Stell die Fragen aus `playbook/INTAKE.md`. Warte auf die Antworten.
4. Fass zusammen, was du verstanden hast (Produkt, erste Version, Stack, Grenzen), und warte auf "ok".

## Phase 2: Einrichten
1. **Branch**: Ist das Ziel-Repo leer, pushe zuerst genau einen Commit mit einer kurzen `README.md` auf den Default-Branch, damit ein PR eine Basis hat. Alles Weitere kommt auf den Branch `chore/spec-driven-setup`.
2. **Kopieren**: Alle Dateien aus `payload/` in die Wurzel des Ziel-Repos, Pfade beibehalten. Vorhandene Dateien nie überschreiben, sondern zusammenführen und das im PR erwähnen. Nichts aus `playbook/` kopieren, keinen Verweis auf das Setup-Repo anlegen.
3. **Stack eintragen** an den Stellen oben:
   - Jedes Make-Target muss wirklich etwas prüfen. Nie mit `true` oder `exit 0` überbrücken.
   - `acceptance`: die Nutzerszenarien automatisiert, so nah am echten Einsatz wie in einer Linux-VM möglich (Browser-Automatisierung für Web, API-Aufrufe für Services, CLI-Aufrufe für Tools, Robolectric oder Compose-Tests auf der JVM für Android, Widget-Tests für Flutter). Was nicht geht, steht in `CLAUDE.md` unter "Wie Akzeptanztests laufen".
   - Minimales Gerüst, falls das Repo leer ist: gerade genug, dass jedes Make-Target einmal grün läuft (Lint-Konfiguration, ein Test, ein Build). Keine Features.
   - **Lockfiles**: Der OSV-Scanner findet Schwachstellen nur über Lockfiles. Stell sicher, dass der Stack eins erzeugt und es committet wird (z. B. `package-lock.json`, `poetry.lock`, `go.sum`, Gradle Dependency Locking).
   - **CodeQL**: Unterstützt CodeQL die Sprache nicht, entferne den Job `codeql` und nenn das im PR. Das ist keine Abschwächung, sondern nicht verfügbar.
   - Findet `scripts/check_traceability.py` die Tests nicht über die Namenserkennung, stell das Target `traceability` auf `--tests <verzeichnisse>` um.
4. **Produkt-Spec**: `specs/product.md` aus dem Interview füllen. Die erste Version als Feature-Specs in `specs/features/` anlegen, jedes Requirement mit `Status: draft`. `specs/features/example.md` löschen.
5. **Prüfen**: `make setup` und `make check`. Ergebnis ehrlich berichten. `grep -rn "TODO-set-during-setup" .` und `grep -rniE "setup-repo|claude-template|playbook|payload" .` dürfen nichts finden.
6. **PR** `chore: Spec-driven Setup` öffnen, nicht mergen. Beschreibung: Stack mit Begründung, eingetragene Befehle, Ergebnis von `make check`, Annahmen aus dem Interview, was nicht automatisiert prüfbar ist.

## Phase 3: Übergabe
Dein Abschlussbericht an die Projekt-Unterhaltung enthält:
1. Link zum PR und die Bitte an den Nutzer, ihn zu prüfen und zu mergen. **Erst nach dem Merge** kennen neue Threads die Agents und Skills.
2. **Projektanweisungen**: den Text aus `playbook/PROJECT_INSTRUCTIONS.md` mit ausgefüllten Platzhaltern und der Antwort zur Spec-Freigabe. Bitte den Koordinator, ihn als Projektanweisungen zu übernehmen.
3. **Bauplan**: die Feature-Specs aus Phase 2 in sinnvoller Reihenfolge. Jedes Feature wird nach dem Merge ein eigener Thread mit dem Skill `/new-requirement`. Höchstens zwei Threads parallel.
4. **Manuelle Schritte** für den Nutzer: Branch Protection mit den Required Checks `Spec traceability` und `Lint, tests, acceptance, build`, Dependabot alerts und security updates einschalten, und claude-template aus dem Projekt-Context entfernen, damit spätere Threads es nicht mehr laden.

## Grenzen der Cloud-Umgebung
Cloud-Threads laufen auf Ubuntu x86_64 ohne GPU. Vorinstalliert sind unter anderem Python, Node, Java 21 mit Gradle und Maven, Go, Rust, C/C++, Ruby, PHP, Docker, PostgreSQL, Redis und Chrome. Anderes kann ein Setup-Script nachinstallieren, sofern die Quelle in der Netzwerk-Allowlist ist.

| Fall | Lösung |
|---|---|
| iOS / macOS-Apps | Builds und Tests nur in CI mit `runs-on: macos-latest`. In Threads nur Logik-Tests, die unter Linux laufen. |
| Android | Unit- und Compose-Tests auf der JVM (z. B. Robolectric) in Threads und CI. Android-SDK per Setup-Script, falls nötig. Emulator-Tests nur auf dem Rechner des Nutzers (Remote-Control-Thread) oder manuell. |
| Hardware, GPU, Geräte, VPN | Thread auf dem Rechner des Nutzers per Remote Control, oder `Verifikation: manual` |
| Nicht öffentliche Paketquellen | Domain in der Netzwerk-Allowlist des Environments freigeben |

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
| `CLAUDE.md` | Projektname, Stack, wie Akzeptanztests laufen, Coverage-Grenze |
| `specs/product.md` | Produktbild aus dem Interview |
| `specs/constitution.md`, Abschnitt "Projektspezifische Artikel" | nur wenn das Interview harte Vorgaben ergibt (Datenschutz, Kompatibilität, Barrierefreiheit) |

Alles andere übernimmst du unverändert.

## Varianten: voll oder lite
Welche Variante gilt, klärt Frage 11 in `INTAKE.md`. Diese Anleitung beschreibt die volle Variante; für **lite** gelten zusätzlich die Abschnitte "Lite:" in den Phasen unten.

| | voll | lite |
|---|---|---|
| Spec | `specs/` mit REQ-IDs, EARS, Status, Bug-Dateien, ADRs, Verfassung | eine `SPEC.md` mit Stichpunkten |
| Tests | Test zuerst, REQ-ID im Testnamen, Coverage-Grenze, eigenschaftsbasierte Tests, Akzeptanztests | Tests für Logik und Fehlerfälle, Regressionstest bei Bugs; Coverage, Eigenschaftstests und Akzeptanztests optional |
| CI | `Spec check`, `Change scope`, `Lint, tests, acceptance, build` | `Lint, tests, build` |
| Sicherheit | `security.yml`, Dependabot | gleich |
| Agents und Skills | `spec-architect`, `reviewer`, `test-engineer`, `implementer`, `/new-requirement`, `/bugfix` | keine; der Ablauf steht in `CLAUDE.md` |

Lite ist ein Overlay: Aus `payload/` kommen nur `.gitignore`, `.github/dependabot.yml` und `.github/workflows/security.yml`, alles andere aus `payload-lite/`. Wächst ein Lite-Projekt (Login, personenbezogene Daten, mehrere Nutzer, längere Pflege), kann ein Thread später auf voll umstellen.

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
   - `lint`: mit Typprüfung, wo der Stack sie hat, und Warnungen als Fehler.
   - `test`: mit Coverage-Messung und einer Grenze, die für neuen Code realistisch ist (Standard 80 % Zeilen); die Grenze in `CLAUDE.md` eintragen. Eine Bibliothek für eigenschaftsbasierte Tests des Stacks einbinden (z. B. fast-check, Hypothesis, jqwik, Kotest, proptest, gopter) und in `CLAUDE.md` nennen.
   - `setup`: Abhängigkeiten nur aus dem Lockfile, ohne Versionen stillschweigend anzuheben (z. B. `npm ci` statt `npm install`).
   - `acceptance`: die Nutzerszenarien automatisiert, so nah am echten Einsatz wie in einer Linux-VM möglich (Browser-Automatisierung für Web, API-Aufrufe für Services, CLI-Aufrufe für Tools, Robolectric oder Compose-Tests auf der JVM für Android, Widget-Tests für Flutter). Was nicht geht, steht in `CLAUDE.md` unter "Wie Akzeptanztests laufen".
   - Minimales Gerüst, falls das Repo leer ist: gerade genug, dass jedes Make-Target einmal grün läuft (Lint-Konfiguration, ein Test, ein Build). Keine Features.
   - **Lockfiles**: Der OSV-Scanner findet Schwachstellen nur über Lockfiles. Stell sicher, dass der Stack eins erzeugt und es committet wird (z. B. `package-lock.json`, `poetry.lock`, `go.sum`, Gradle Dependency Locking).
   - **CodeQL**: Unterstützt CodeQL die Sprache nicht, entferne den Job `codeql` und nenn das im PR. Das ist keine Abschwächung, sondern nicht verfügbar.
   - Findet `scripts/check_specs.py` die Tests nicht über die Namenserkennung, stell das Target `spec-check` auf `--tests <verzeichnisse>` um.
   - Neue Setup-Actions im Block `TOOLCHAIN` auf den vollständigen Commit-SHA pinnen, mit Versionskommentar (`uses: owner/action@<40-stelliger-SHA> # vX.Y.Z`). SHA über `git ls-remote https://github.com/<owner>/<action> refs/tags/<tag>` ermitteln.
   - **Lite:** Kopiert werden aus `payload/` nur `.gitignore`, `.github/dependabot.yml` und `.github/workflows/security.yml`, danach alle Dateien aus `payload-lite/` (Pfade beibehalten). Nichts aus `payload/specs/`, `payload/scripts/` oder `payload/.claude/`. Make-Targets `setup` `lint` `format-check` `test` `build`; die Regeln oben gelten, aber Coverage-Grenze und Bibliothek für eigenschaftsbasierte Tests nur, wenn der Nutzer sie will. `acceptance` nur auf Wunsch: dann Target anlegen und in `CHECKS` im Makefile aufnehmen. Kein `spec-check`.
4. **Produkt und Specs**: `specs/product.md` aus dem Interview füllen, einschließlich Bauplan. Für jedes Feature der ersten Version `specs/features/<feature>/spec.md` nach `specs/_templates/spec.md` anlegen: Requirements mit EARS-Kriterien inklusive Fehlerfällen, `Status: draft`, Unklares als `[KLÄREN: …]`. Qualitätsanforderungen aus dem Interview als `specs/features/quality/spec.md`. Kein design.md und tasks.md: Das entsteht pro Feature im Skill `/new-requirement`.
   **Lite:** Statt `specs/` nur `SPEC.md` aus dem Interview füllen: Worum es geht, erste Version in Reihenfolge, pro Feature ein paar Stichpunkte mit Fehlerfall, offene Fragen. Qualitätsanforderungen als Stichpunkte unter dem passenden Feature oder einem eigenen Abschnitt.
5. **Prüfen**: `make setup` und `make check`. Ergebnis ehrlich berichten. `grep -rn "TODO-set-during-setup" .` und `grep -rniE "setup-repo|claude-template|playbook|payload" .` dürfen nichts finden.
6. **PR** `chore: spec-driven setup` öffnen (lite: `chore: project setup`), nicht mergen. Beschreibung: Stack mit Begründung, eingetragene Befehle, Ergebnis von `make check`, Annahmen aus dem Interview, was nicht automatisiert prüfbar ist.

## Phase 3: Übergabe
Dein Abschlussbericht an die Projekt-Unterhaltung enthält:
1. Link zum PR und die Bitte an den Nutzer, ihn zu prüfen und zu mergen. **Erst nach dem Merge** kennen neue Threads die Agents und Skills.
2. **Projektanweisungen**: den Text aus `playbook/PROJECT_INSTRUCTIONS.md` mit ausgefüllten Platzhaltern und der Antwort zur Spec-Freigabe. Bitte den Koordinator, ihn als Projektanweisungen zu übernehmen.
3. **Bauplan**: die Feature-Specs aus Phase 2 in der Reihenfolge aus product.md, mit den offenen `[KLÄREN]`-Fragen je Feature. Jedes Feature wird nach dem Merge ein eigener Thread mit dem Skill `/new-requirement`. Höchstens zwei Threads parallel, und nur Features ohne gegenseitige Abhängigkeit.
4. **Manuelle Schritte** für den Nutzer:
   - Branch Protection für den Default-Branch: "Require a pull request", "Require status checks" mit `Spec check`, `Change scope`, `Lint, tests, acceptance, build`, `Secret scan (Gitleaks)` (läuft nur auf `main`) und dem OSV-Job, dazu "Require branches to be up to date".
   - Settings > Actions > General: "Require actions to be pinned to a full-length commit SHA" einschalten.
   - Dependabot alerts und security updates einschalten; bei öffentlichen Repos zusätzlich Secret scanning mit Push protection.
   - claude-template aus dem Projekt-Context entfernen, damit spätere Threads es nicht mehr laden.

**Lite:** Projektanweisungen aus dem Abschnitt "Lite" in `playbook/PROJECT_INSTRUCTIONS.md`. Bauplan sind die Features aus `SPEC.md` mit ihren offenen Fragen; jedes Feature wird ein eigener Thread ohne Skill. Required Checks: `Lint, tests, build`, `Secret scan (Gitleaks)` und der OSV-Job; die übrigen manuellen Schritte wie oben.

## Grenzen der Cloud-Umgebung
Cloud-Threads laufen auf Ubuntu x86_64 ohne GPU. Vorinstalliert sind unter anderem Python, Node, Java 21 mit Gradle und Maven, Go, Rust, C/C++, Ruby, PHP, Docker, PostgreSQL, Redis und Chrome. Anderes kann ein Setup-Script nachinstallieren, sofern die Quelle in der Netzwerk-Allowlist ist.

| Fall | Lösung |
|---|---|
| iOS / macOS-Apps | Builds und Tests nur in CI mit `runs-on: macos-latest`. In Threads nur Logik-Tests, die unter Linux laufen. |
| Android | Unit- und Compose-Tests auf der JVM (z. B. Robolectric) in Threads und CI. Android-SDK per Setup-Script, falls nötig. Emulator-Tests nur auf dem Rechner des Nutzers (Remote-Control-Thread) oder manuell. |
| Hardware, GPU, Geräte, VPN | Thread auf dem Rechner des Nutzers per Remote Control, oder `Verifikation: manual` |
| Nicht öffentliche Paketquellen | Domain in der Netzwerk-Allowlist des Environments freigeben |

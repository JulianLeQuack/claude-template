# Einrichtung: Spec-driven Development mit Claude-Projekten (nur Pro-Abo)

Das Template ist stackunabhängig: Es legt nur den Prozess fest (Spec, Tests, Review, CVE- und Code-Scans). Den Stack trägt Claude beim Einrichten an vier markierten Stellen ein (siehe `INSTALL.md`). Danach laufen Claude und CI nur noch über `make`.

Alles Claude-seitige läuft über dein Pro-Abo auf claude.ai/code. Es gibt keinen API-Key und keine Claude-Aufrufe aus GitHub. GitHub Actions führt nur deterministische Prüfungen aus, bei öffentlichen Repos kostenlos.

## Neues Projekt starten
Siehe `playbook/START_PROMPT.md`. Kurz: leeres Repo anlegen, Projekt mit diesem Repo und claude-template im Context anlegen, ein Satz in die Projekt-Unterhaltung. Claude stellt die Fragen aus `INTAKE.md`, richtet per PR ein und schlägt Projektanweisungen und Bauplan vor.

Für kleine Projekte gibt es die Variante **lite** (siehe `INSTALL.md`, Abschnitt "Varianten"). Diese Anleitung beschreibt die volle Variante; Größen, Agents und Opus-Aufrufe gelten nur dort.

Projects sind eine öffentliche Beta und werden für Pro schrittweise freigeschaltet. Fehlt der Menüpunkt, gibt es eine Warteliste. Bis dahin funktionieren die Skills `/new-requirement` und `/bugfix` auch in normalen Cloud-Sessions.

## Was das Template absichert
| Ebene | Mechanismus | Erzwungen durch |
|---|---|---|
| Grundsätze | `specs/constitution.md` (Test zuerst, Fehlerfälle, Einfachheit, Sicherheit, keine abgeschwächten Prüfungen) | Reviewer-Agent |
| Spec-Qualität | EARS-Kriterien, `[KLÄREN]`-Marker, Status `draft → approved → active`, Prüfliste | `make spec-check` in CI |
| Was vs. Wie | getrennte `spec.md`, `design.md`, `tasks.md` je Feature | Reviewer-Agent (Analyse) |
| Rückverfolgbarkeit | jeder Test nennt REQ- oder BUG-ID; aktive REQs und behobene Bugs ohne Test = Fehler | `make spec-check` in CI |
| Verhalten nur mit Spec | `feat`/`fix` ohne Spec-Änderung wird abgelehnt | `Change scope` in CI |
| Bugs | Ist, Soll, Unverändert; Regressionstests für Soll und Unverändert | `make spec-check` in CI |
| Codequalität | Lint mit Typprüfung, Coverage-Grenze, eigenschaftsbasierte Tests | `make check` in CI |
| Sicherheit | OSV-Scanner, Gitleaks, Dependency Review, CodeQL, Dependabot, SHA-gepinnte Actions, minimale Token-Rechte | `security.yml` |

## GitHub (einmal pro Projekt)
- **Settings > Branches**: Branch Protection für den Default-Branch mit "Require a pull request", "Require branches to be up to date" und als Required Checks `Spec check`, `Change scope`, `Lint, tests, acceptance, build`, `Secret scan (Gitleaks)` (läuft nur auf `main`, im PR übersprungen) und der OSV-Job.
- **Settings > Actions > General**: "Require actions to be pinned to a full-length commit SHA".
- **Settings > Code security**: Dependabot alerts und security updates; bei öffentlichen Repos Secret scanning mit Push protection.
- Private Repos: CodeQL und Dependency Review laufen nur mit GitHub Advanced Security und sind bei privaten Repos deshalb deaktiviert. OSV-Scanner, Gitleaks (bei persönlichen Konten ohne Lizenz) und Dependabot laufen immer.

## Projekteinstellungen in Claude
- Coordinator: **Sonnet**. Er verteilt nur Aufgaben.
- Threads: **Sonnet**, Effort **medium**. Opus kommt gezielt über die Subagents.
- Environment: Das Default-Environment reicht in der Regel aus. Fehlen Tools, `playbook/cloud-setup.sh` als Setup-Script eintragen.

## Arbeiten
- Neue Anforderung oder UAT-Bug mit Screenshot in die Projekt-Unterhaltung schreiben.
- Pull Requests erscheinen im Overview unter **Ready for review**. Threads beheben fehlschlagende CI-Checks selbst (Auto-Fix).

## Aufwand pro Änderung (Pro-Abo)
Jede Änderung bekommt eine Größe; davon hängt ab, wie viele Agents laufen. Spec, `make check` und die CI-Prüfungen gelten immer; Standard ist die kleinste passende Stufe.

| Größe | Typisch | Agents | Opus-Aufrufe |
|---|---|---|---|
| S | Bugfix, Textänderung, zusätzlicher Fehlerfall (bis ca. 5 Dateien) | keine, der Thread arbeitet allein | 0 |
| M | neues Feature im bestehenden Aufbau | keine, der Thread schreibt Spec, Tests und Code selbst | 0 |
| L | Login und Rechte, externe Schnittstelle, Migration bestehender Daten, personenbezogene Daten | `spec-architect` (ein Durchgang), `reviewer` (vor dem PR) | 2 |

Die meisten Change Requests und UAT-Bugs sind S. Mit "als S" oder "als L" in deiner Nachricht überschreibst du die Einschätzung.

## Welche Modelle wofür
| Aufgabe | Modell | Grund |
|---|---|---|
| Thread selbst (alles bei S und M, Tests und Code bei L) | Sonnet, medium | klar abgegrenzt durch Spec und Tests |
| Spec und Design bei L (`spec-architect`) | Opus, high | Fehler in der Spec kosten später am meisten Korrekturschleifen |
| Review vor dem PR bei L (`reviewer`) | Opus, high | liest nur Specs und Diff, wenig Tokens, viel Urteilsvermögen |
| Tests und Implementierung als eigene Agents (`test-engineer`, `implementer`) | Sonnet, medium | nur auf ausdrücklichen Wunsch |
| Koordination | Sonnet | verteilt nur Aufgaben |
| Formatierung, Spec-Regeln, CVEs, Secrets, Abhängigkeiten | kein Modell | GitHub Actions und Dependabot |

## Verbrauch im Blick behalten
- **Project settings > Usage** zeigt den Verbrauch pro Thread.
- Höchstens zwei Threads parallel; bei knappem Kontingent einer.
- Threads, die einen PR beobachten, wachen bei CI-Fehlern wieder auf. Die Regeln begrenzen das auf zwei Korrekturversuche.
- Für neue Arbeit einen frischen Thread statt eines alten, lange inaktiven.

## Was nicht greift
In Cloud-Threads werden `.claude/settings.json`-Hooks und Berechtigungsregeln nicht angewendet. Die Pflicht "Tests vor dem PR" ist deshalb über Anweisungen plus Required Checks in GitHub abgesichert, nicht über Hooks.

## Änderungen am Setup
Verbesserungen machst du hier im Setup-Repo. Bestehende Projekte ziehen sie nicht automatisch nach. Gib einem Thread dort bei Bedarf den Auftrag, eine bestimmte Datei aus `payload/` zu übernehmen.

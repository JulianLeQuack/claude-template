# Einrichtung: Spec-driven Development mit Claude-Projekten (nur Pro-Abo)

Das Template ist stackunabhängig: Es legt nur den Prozess fest (Spec, Tests, Review, CVE- und Code-Scans). Den Stack trägt Claude beim Einrichten an vier markierten Stellen ein (siehe `INSTALL.md`). Danach laufen Claude und CI nur noch über `make`.

Alles Claude-seitige läuft über dein Pro-Abo auf claude.ai/code. Es gibt keinen API-Key und keine Claude-Aufrufe aus GitHub. GitHub Actions führt nur deterministische Prüfungen aus, bei öffentlichen Repos kostenlos.

## Neues Projekt starten
Siehe `playbook/START_PROMPT.md`. Kurz: leeres Repo anlegen, Projekt mit diesem Repo und claude-template im Context anlegen, ein Satz in die Projekt-Unterhaltung. Claude stellt die Fragen aus `INTAKE.md`, richtet per PR ein und schlägt Projektanweisungen und Bauplan vor.

Projects sind eine öffentliche Beta und werden für Pro schrittweise freigeschaltet. Fehlt der Menüpunkt, gibt es eine Warteliste. Bis dahin funktionieren die Skills `/new-requirement` und `/bugfix` auch in normalen Cloud-Sessions.

## GitHub (einmal pro Projekt)
- **Settings > Branches**: Branch Protection für den Default-Branch mit "Require a pull request" und als Required Checks `Spec traceability`, `Lint, tests, acceptance, build` und die OSV-Jobs aus `security.yml`.
- **Settings > Code security**: Dependabot alerts und security updates einschalten.
- Private Repos: CodeQL und Dependency Review laufen nur mit GitHub Advanced Security und sind bei privaten Repos deshalb deaktiviert. OSV-Scanner und Dependabot laufen immer.

## Projekteinstellungen in Claude
- Coordinator: **Sonnet**. Er verteilt nur Aufgaben.
- Threads: **Sonnet**, Effort **medium**. Opus kommt gezielt über die Subagents.
- Environment: Das Default-Environment reicht in der Regel aus. Fehlen Tools, `playbook/cloud-setup.sh` als Setup-Script eintragen.

## Arbeiten
- Neue Anforderung oder UAT-Bug mit Screenshot in die Projekt-Unterhaltung schreiben.
- Pull Requests erscheinen im Overview unter **Ready for review**. Threads beheben fehlschlagende CI-Checks selbst (Auto-Fix).

## Welche Modelle wofür
| Aufgabe | Modell | Grund |
|---|---|---|
| Spec, Design, Testszenarien (`spec-architect`) | Opus, high | Fehler in der Spec kosten später am meisten Korrekturschleifen. |
| Tests schreiben, ausführen, Szenarien durchspielen (`test-engineer`) | Sonnet, medium | Durch die Akzeptanzkriterien klar umrissen |
| Implementierung (`implementer`) | Sonnet, medium | Mit guter Spec und roten Tests klar abgegrenzt. Bei Bedarf Eskalation auf Opus. |
| Review gegen die Spec (`reviewer`) | Opus, high | Liest nur Diff und Spec, wenig Tokens, viel Urteilsvermögen |
| Koordination | Sonnet | Verteilt nur Aufgaben |
| Formatierung, CVEs, Abhängigkeiten | kein Modell | GitHub Actions und Dependabot |

## Was nicht greift
In Cloud-Threads werden `.claude/settings.json`-Hooks und Berechtigungsregeln nicht angewendet. Die Pflicht "Tests vor dem PR" ist deshalb über Anweisungen plus Required Checks in GitHub abgesichert, nicht über Hooks.

## Änderungen am Setup
Verbesserungen machst du hier im Setup-Repo. Bestehende Projekte ziehen sie nicht automatisch nach. Gib einem Thread dort bei Bedarf den Auftrag, eine bestimmte Datei aus `payload/` zu übernehmen.

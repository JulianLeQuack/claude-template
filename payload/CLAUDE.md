# <PROJEKTNAME>

<Ein Absatz: Was das Produkt tut und für wen.>

## Stack
<Beim Einrichten ausfüllen: Sprache, Frameworks, Zielplattform, Testwerkzeuge.>

## Befehle
Alle Befehle laufen über das `Makefile`. Weder Claude noch CI rufen Stack-Befehle direkt auf.
- `make setup`: Abhängigkeiten installieren (immer zuerst)
- `make lint`, `make format-check`: statische Analyse, Formatierung
- `make test`: Unit- und Integrationstests
- `make acceptance`: Akzeptanztests (Nutzerszenarien aus den Specs)
- `make build`: Artefakt bauen
- `make traceability`: jedes aktive Requirement hat einen Test
- `make check`: alles, was vor einem PR grün sein muss

Wie Akzeptanztests in diesem Projekt laufen: <beim Einrichten ausfüllen, z. B. Browser-Automatisierung, Emulator, API-Aufrufe, CLI-Aufrufe>

## Spec-driven Development: die Regeln
1. **Die Spec ist die Quelle der Wahrheit.** Specs liegen in `specs/features/*.md`, das Format steht in `specs/README.md`.
2. **Keine Code-Änderung ohne Anforderung.** Jede Änderung gehört zu mindestens einer Requirement-ID (`REQ-###`). Fehlt eine, wird zuerst die Spec ergänzt.
3. **Lebenszyklus jeder Änderung:** Spec aktualisieren → Tests aus den Akzeptanzkriterien schreiben (rot) → implementieren (grün) → `make check` und Szenarien durchspielen → Review → PR → CI (Tests, CVE- und Code-Scans) → Merge durch den Menschen.
4. **Rückverfolgbarkeit:** Jeder Test nennt seine Requirement-ID im Testnamen, z. B. `REQ-012: …`. `make traceability` muss grün sein.
5. **Bugs:** Bug zuerst mit einem fehlschlagenden Test reproduzieren. Zeigt der Bug eine Lücke in der Spec, die Spec mit anpassen.
6. **Architekturentscheidungen** kommen als kurze Datei nach `specs/decisions/`, vor allem neue Abhängigkeiten.

## Rollen (Subagents in `.claude/agents/`)
- `spec-architect` (Opus): Spec, Akzeptanzkriterien, Testszenarien, Design, Aufgabenschnitt
- `test-engineer` (Sonnet): Tests schreiben und ausführen, Szenarien durchspielen, Bugs reproduzieren
- `implementer` (Sonnet): Code, der die Tests erfüllt
- `reviewer` (Opus, nur lesend): prüft Diff gegen Spec und Tests

Abläufe: Skill `/new-requirement` für neue Anforderungen, Skill `/bugfix` für Fehler.

## Verbote
- Bestehende Tests nicht abschwächen oder löschen, damit etwas grün wird. Das geht nur, wenn sich die Spec ändert, und muss im PR begründet werden.
- Keine Secrets im Repo.
- Keine Make-Targets oder CI-Checks abschwächen, um einen PR grün zu bekommen.
- CVE- und Code-Scans nicht selbst durchführen: Das erledigt GitHub Actions.

## Definition of Done
Spec aktuell, `make check` grün, Testnachweis in der PR-Beschreibung, Review ohne offene Punkte, CI grün.

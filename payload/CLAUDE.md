# <PROJEKTNAME>

<Ein Absatz: Was die Anwendung tut und für wen.>

## Stack
- Laufzeit/Sprache: <z. B. Node 22, TypeScript>
- Frontend: <z. B. Vite + React + Leaflet>
- Tests: Unit-Tests mit <Runner>, E2E-Tests mit Playwright in `tests/e2e`

## Befehle (immer `npm ci` zuerst)
- Dev-Server: `npm run dev` (http://localhost:5173)
- Lint / Format: `npm run lint`, `npm run format:check`
- Unit-Tests: `npm test`
- E2E-Tests: `npm run test:e2e`
- Spec-Abdeckung: `python3 scripts/check_traceability.py`

## Spec-driven Development: die Regeln
1. **Die Spec ist die Quelle der Wahrheit.** Specs liegen in `specs/features/*.md`, das Format steht in `specs/README.md`.
2. **Keine Code-Änderung ohne Anforderung.** Jede Änderung gehört zu mindestens einer Requirement-ID (`REQ-###`). Fehlt eine, wird zuerst die Spec ergänzt.
3. **Reihenfolge:** Spec aktualisieren → Tests aus den Akzeptanzkriterien schreiben (rot) → implementieren (grün) → alle Tests und Szenarien ausführen → Review → PR.
4. **Rückverfolgbarkeit:** Jeder Test nennt seine Requirement-ID im Testnamen, z. B. `test('REQ-012: …')`. `scripts/check_traceability.py` muss grün sein.
5. **Bugs:** Bug zuerst mit einem fehlschlagenden Test reproduzieren. Zeigt der Bug eine Lücke in der Spec, die Spec mit anpassen.
6. **Architekturentscheidungen** kommen als kurze Datei nach `specs/decisions/`, vor allem neue Abhängigkeiten.

## Rollen (Subagents in `.claude/agents/`)
- `spec-architect` (Opus): Spec, Akzeptanzkriterien, Testszenarien, Design, Aufgabenschnitt
- `test-engineer` (Sonnet): Tests schreiben und ausführen, UI im Browser durchspielen, Bugs reproduzieren
- `implementer` (Sonnet): Code, der die Tests erfüllt
- `reviewer` (Opus, nur lesend): prüft Diff gegen Spec und Tests

Abläufe: Skill `/new-requirement` für neue Anforderungen, Skill `/bugfix` für Fehler.

## Verbote
- Bestehende Tests nicht abschwächen oder löschen, damit etwas grün wird. Das geht nur, wenn sich die Spec ändert, und muss im PR begründet werden.
- Keine Secrets im Repo.
- Formatierung und Sicherheits-Scans nicht selbst prüfen: Das erledigt GitHub Actions.

## Definition of Done
Spec aktuell, alle Tests grün (Unit, E2E, Traceability), Testnachweis in der PR-Beschreibung, Review ohne offene Punkte.

# <PROJEKTNAME>

<Ein Absatz: Was das Produkt tut und für wen. Details in specs/product.md.>

## Stack
<Beim Einrichten ausfüllen: Sprache, Frameworks, Zielplattform, Testwerkzeuge inkl. Bibliothek für eigenschaftsbasierte Tests.>

## Befehle
Alle Befehle laufen über das `Makefile`. Weder Claude noch CI rufen Stack-Befehle direkt auf.
- `make setup`: Abhängigkeiten aus dem Lockfile installieren (immer zuerst)
- `make spec-check`: Specs gültig, Tests für jedes aktive Requirement und jeden behobenen Bug
- `make lint`, `make format-check`: statische Analyse, Formatierung
- `make test`: Unit-, Eigenschafts- und Integrationstests mit Coverage-Grenze
- `make acceptance`: Akzeptanztests (Nutzerszenarien aus den Specs)
- `make build`: Artefakt bauen
- `make check`: alles zusammen; muss vor jedem PR grün sein

Wie Akzeptanztests in diesem Projekt laufen: <beim Einrichten ausfüllen>
Coverage-Grenze: <beim Einrichten festlegen, Senkung nur per ADR>

## Grundlage
Lies vor jeder Arbeit an Specs oder Code `specs/constitution.md`. Sie gilt ausnahmslos. Format und Regeln der Specs stehen in `specs/README.md`.

## Lebenszyklus jeder Änderung
1. **Spezifizieren**: `spec.md` (Was/Warum, EARS-Kriterien inkl. Fehlerfällen). Unklares als `[KLÄREN: …]`.
2. **Klären**: offene Fragen mit dem Nutzer klären, bis keine `[KLÄREN` mehr offen sind; Status `approved`.
3. **Entwerfen**: `design.md` (Wie, Verträge, Fehlerbehandlung, Sicherheit, Test-Eigenschaften, Verfassungs-Check) und `tasks.md`.
4. **Analysieren**: Spec, Design und Aufgaben gegeneinander und gegen die Verfassung prüfen, bevor Code entsteht.
5. **Tests zuerst** (rot), dann **implementieren** (grün), Aufgabe für Aufgabe.
6. **Verifizieren**: `make check`, Fehlerfälle und Szenarien durchspielen; Status `active`.
7. **Review** gegen Spec und Verfassung, dann **PR** mit Conventional-Commit-Titel.
8. **CI**: Spec-Check, Change-Scope, Tests, CVE-, Secret- und Code-Scans. Merge nur durch den Menschen.

Abläufe als Skills: `/new-requirement` für neue oder geänderte Anforderungen, `/bugfix` für Fehler.

## Rollen (Subagents in `.claude/agents/`)
- `spec-architect` (Opus): Spec, Klärung, Design, Aufgaben
- `test-engineer` (Sonnet): Tests schreiben und ausführen, Bugs reproduzieren
- `implementer` (Sonnet): Code, der die Tests erfüllt, Aufgabe für Aufgabe
- `reviewer` (Opus, nur lesend): Analyse vor der Umsetzung, Review danach

## Definition of Done
Spec `active` und aktuell, `make check` grün, Testnachweis im PR, Review ohne offene Punkte, CI grün.

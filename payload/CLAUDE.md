# <PROJEKTNAME>

<Ein Absatz: Was das Produkt tut und für wen. Details in specs/product.md.>

## Stack
<Beim Einrichten ausfüllen: Sprache, Frameworks, Zielplattform, Testwerkzeuge inkl. Bibliothek für eigenschaftsbasierte Tests.>

## Befehle
Nur über `make`: `setup`, `spec-check`, `lint`, `format-check`, `test`, `acceptance`, `build`. Vor jedem PR `make check` (alles, Ausgabe nur bei Fehlern).
Akzeptanztests: <beim Einrichten ausfüllen>
Coverage-Grenze: <beim Einrichten festlegen, Senkung nur per ADR>

## Ablauf
Spec → Test (bei Logik und Bugs zuerst rot) → Code → `make check` → PR. Nie mergen.
Größe am Anfang nennen, kleinste passende wählen, Nutzer kann überschreiben:
- **S** Bugfix, kleine Änderung, bis ca. 5 Dateien: allein, ohne Subagents.
- **M** neues Feature im bestehenden Aufbau, nicht-destruktive Migration: allein, `design.md` nur bei Bedarf.
- **L** Auth/Rechte, externe Schnittstelle, Änderung bestehender Daten, personenbezogene Daten, Abhängigkeit mit Architekturwirkung: `spec-architect` einmal, `reviewer` einmal vor dem PR.

`test-engineer`, `implementer` nur auf Wunsch des Nutzers. Abläufe: `/new-requirement`, `/bugfix`.

## Regeln
- Requirements: `### REQ-001: Titel`, `Status: draft|approved|active|deprecated`, Kriterien als `WENN …, DANN SOLL das System …` bzw. `FALLS …` für Fehlerfälle. Tests heißen `REQ-001: …` oder `BUG-3: …`.
- Nicht raten: `[KLÄREN: Frage]`. Einfachste Lösung, nichts Spekulatives. Echte Abhängigkeiten vor Mocks.
- Ein Test pro Kriterium auf der niedrigsten Ebene; Akzeptanztests nur für 3-5 Kernabläufe pro Feature.
- Eingaben validieren, keine Secrets, keine verschluckten Fehler. Tests, Checks, Schwellen nie abschwächen.
- ADR nur für Stack, Abhängigkeit mit Architekturwirkung, projektweite Regeln.
- Selbstprüfung vor dem PR (S, M): Spec aktuell und `active`, Test nennt ID, Fehlerfall getestet, neue Abhängigkeit begründet.
- CI-Fehler: ein Versuch, dann Nutzer fragen.

## Kontext sparen
- Erst grep, dann nur die relevanten Zeilen lesen. Dateien nicht erneut lesen.
- `specs/constitution.md` nur bei L lesen, `specs/README.md` nur beim Anlegen einer neuen Spec-Datei. Fremde Feature-Specs nur bei Abhängigkeit.
- Befehle mit langer Ausgabe in eine Logdatei umleiten und nur Fehler lesen. `git diff --stat` vor `git diff`.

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
Immer, egal wie klein: **Spec aktualisieren → Test zuerst (rot, bei Logik und Bugs) → implementieren (grün) → `make check` → PR → CI** (Spec-Check, Change-Scope, Tests, CVE-Scan; Secret-Scan nur auf `main` und wöchentlich). Merge nur durch den Menschen.

Wie viel Aufwand dazwischen steckt, richtet sich nach der **Änderungsgröße**. Sie wird am Anfang bestimmt und im PR genannt; der Nutzer kann sie überschreiben ("als S", "als L"). **Standard ist die kleinste passende Stufe**; die meisten Änderungen sind S oder M.

| Größe | Wann | Ablauf | Opus |
|---|---|---|---|
| **S** | Bugfix, kleine Verhaltensänderung, neues Kriterium an bestehendem Requirement, UI-Anpassung; bis ca. 5 Produktivdateien, keine neue Laufzeit-Abhängigkeit, keine Daten- oder Sicherheitsrelevanz | Der Thread arbeitet allein: Kriterium in `spec.md` bzw. Bug-Datei, Test, Fix, `make check`, Selbstprüfung, PR | nein |
| **M** | neues Feature oder Requirement im bestehenden Aufbau, auch mit zusätzlicher Tabelle oder Migration, die bestehende Daten nicht verändert | Der Thread schreibt Spec (EARS, Fehlerfälle) und bei Bedarf ein kurzes `design.md` selbst, dann Tests und Code, `make check`, Selbstprüfung, PR. Keine Subagents | nein |
| **L** | Login und Berechtigungen, neue externe Schnittstelle, Migration, die bestehende Daten verändert, neue Laufzeit-Abhängigkeit mit Architekturwirkung, Umgang mit personenbezogenen Daten | `spec-architect` einmal (Spec + Design in einem Durchgang), der Thread schreibt Tests und Code selbst, `reviewer` einmal vor dem PR | 2 Aufrufe |

Im Zweifel die kleinere Stufe; nur bei Sicherheit, Berechtigungen und Datenveränderung die größere. Stellt sich während der Arbeit heraus, dass eine Änderung eine höhere Bedingung trifft, wechseln.

**Selbstprüfung (S, M, vor dem PR):** Spec-Kriterium vorhanden und Status aktuell · Test nennt die ID · Fehlerfall getestet (bei Eingaben oder externen Abhängigkeiten) · keine neue Abhängigkeit ohne Begründung im PR · Eingaben validiert, keine Secrets · keine Tests oder Checks abgeschwächt.

**Testumfang:** Pro Kriterium ein gezielter Test auf der niedrigsten sinnvollen Ebene (Unit/Integration). Akzeptanztests (Playwright) nur für die wenigen Kernabläufe eines Features (Richtwert höchstens 3 bis 5 pro Feature), nicht pro Kriterium. Eigenschaftsbasierte Tests nur für Rechen- und Fristenlogik. Test zuerst (rot) gilt für Bugfixes und Logik; bei reiner UI und Texten dürfen Test und Code zusammen entstehen. Vorhandene Tests werden dafür nicht gelöscht.

**ADRs:** nur für Stack, neue Laufzeit-Abhängigkeit mit Architekturwirkung und Regeln, die alle künftigen Features binden. Feature-Entscheidungen gehören in `design.md`, kleine Abhängigkeiten in die PR-Beschreibung.

Abläufe als Skills: `/new-requirement` für neue oder geänderte Anforderungen, `/bugfix` für Fehler. Beide bestimmen die Größe selbst.

## Rollen (Subagents in `.claude/agents/`)
Nur bei Größe L, nur auf Anforderung des Ablaufs: `spec-architect` (Opus) und `reviewer` (Opus, nur lesend). `test-engineer` und `implementer` (Sonnet) nur, wenn der Nutzer sie ausdrücklich verlangt; sonst macht der Thread das selbst, damit nicht jeder Agent den Kontext neu einlesen muss.

## Sparsam arbeiten (Pro-Abo)
- Höchstens zwei Threads gleichzeitig; kleine Fragen ohne Thread beantworten.
- Nur die Dateien lesen, die die Änderung betrifft. Die Verfassung ist kurz; Specs anderer Features nur bei Abhängigkeiten öffnen.
- Erst gezielt die betroffenen Tests laufen lassen, `make check` einmal am Ende.
- CI-Fehler auf dem eigenen PR: ein Korrekturversuch, dann den Nutzer fragen und den PR nicht weiter beobachten.

## Definition of Done
Spec `active` und aktuell, `make check` grün, Testnachweis im PR, Selbstprüfung (S, M) bzw. Review (L) ohne offene Punkte, CI grün.

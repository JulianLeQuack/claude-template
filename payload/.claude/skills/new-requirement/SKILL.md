---
name: new-requirement
description: Spec-driven workflow for a new or changed requirement - update spec, write failing tests, implement, verify, review, open PR. Use whenever the user describes a new feature, a change request or a change to existing behaviour.
argument-hint: "<Beschreibung der Anforderung>"
---

Anforderung: $ARGUMENTS

Führe diese Schritte der Reihe nach aus und delegiere jeden an den genannten Subagent. Gib jedem Subagent die nötigen Infos mit (REQ-IDs, Dateien), denn er sieht diese Unterhaltung nicht.

1. **Spec** → Subagent `spec-architect`: Spec für die Anforderung aktualisieren. Ergebnis: REQ-IDs, Aufgabenliste, offene Fragen.
   - Gibt es offene Fragen, die das Verhalten ändern: Stell sie dem Nutzer und warte.
   - Schreib die Spec-Änderung als ersten Commit auf den Branch.
   - Wenn die Projektanweisungen eine Spec-Freigabe verlangen: Fass die Spec-Änderung kurz zusammen und warte auf "ok".
2. **Tests (rot)** → Subagent `test-engineer`, Modus A, mit den REQ-IDs. Commit.
3. **Implementierung (grün)** → Subagent `implementer`, mit REQ-IDs und Aufgabenliste. Commit.
   - Meldet er nach zwei Versuchen ein ungelöstes Problem: Starte `implementer` einmal neu mit Modell-Override `opus` (Parameter `model` beim Agent-Aufruf), oder frag den Nutzer.
4. **Verifikation** → Subagent `test-engineer`, Modus C. Ist etwas rot, zurück zu Schritt 3 (höchstens zweimal, danach den Nutzer fragen).
5. **Review** → Subagent `reviewer`. Gibt es Befunde, zurück zu Schritt 3 und danach Schritt 4 wiederholen.
6. **PR öffnen** gegen den Default-Branch, mit dem Inhalt von `.github/pull_request_template.md`: REQ-IDs, Spec-Änderung, Testnachweis-Tabelle aus Schritt 4, Review-Ergebnis.

Danach kümmert sich CI um `make check`, CVE-Scans (OSV-Scanner, Dependency Review) und Code-Scans (CodeQL). Schlägt dort etwas fehl, behebe die Ursache und schwäche keine Checks ab. Eine gemeldete Schwachstelle in einer Abhängigkeit behebst du per Update; ist keins verfügbar, beschreibst du das Risiko im PR und fragst den Nutzer.

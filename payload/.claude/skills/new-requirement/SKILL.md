---
name: new-requirement
description: Spec-driven workflow for a new or changed requirement - specify, clarify, design, analyse, write failing tests, implement task by task, verify, review, open PR. Use whenever the user describes a new feature, a change request or a change to existing behaviour.
argument-hint: "<Beschreibung der Anforderung>"
---

Anforderung: $ARGUMENTS

Führe die Schritte der Reihe nach aus und delegiere jeden an den genannten Subagent. Gib jedem Subagent die nötigen Infos mit (Feature-Ordner, REQ-IDs, Antworten des Nutzers), denn er sieht diese Unterhaltung nicht. Branch: `feat/REQ-<erste-id>-<kurz>`.

1. **Spezifizieren** → `spec-architect`, Modus SPEC. Commit `docs(spec): …`.
2. **Klären**: Gibt es `[KLÄREN]`-Fragen, stell sie dem Nutzer gesammelt mit den vorgeschlagenen Antworten und warte. Dann `spec-architect`, Modus KLÄREN. Wiederholen, bis alle betroffenen Requirements `approved` sind.
   - Verlangen die Projektanweisungen eine Spec-Freigabe: Fass die Spec kurz zusammen und warte auf "ok", bevor du weitermachst.
3. **Entwerfen** → `spec-architect`, Modus DESIGN. Commit.
4. **Analysieren** → `reviewer`, Modus ANALYSE. Bei Befunden zurück zu Schritt 3 (oder 1, wenn die Spec betroffen ist).
5. **Tests (rot)** → `test-engineer`, Modus A. Commit `test(REQ-…): …`.
6. **Implementieren (grün)** → `implementer`. Er committet pro Aufgabe.
   - Meldet er nach zwei Versuchen ein ungelöstes Problem: `implementer` einmal mit Modell-Override `opus` neu starten, oder den Nutzer fragen.
7. **Verifizieren** → `test-engineer`, Modus C. Ist etwas rot, zurück zu Schritt 6 (höchstens zweimal, dann den Nutzer fragen). Danach die Requirements in spec.md auf `active` setzen und die Änderungshistorie ergänzen.
8. **Review** → `reviewer`, Modus REVIEW. Bei Befunden zurück zu 6, dann 7.
9. **PR** gegen den Default-Branch. Titel `feat(REQ-…): …`, Beschreibung nach `.github/pull_request_template.md` mit Testnachweis aus Schritt 7 und Review-Ergebnis.

Danach laufen in CI Spec-Check, Change-Scope, `make check`, CVE-, Secret- und Code-Scans. Schlägt dort etwas fehl, behebe die Ursache und schwäche keine Checks ab. Eine gemeldete Schwachstelle in einer Abhängigkeit behebst du per Update; ist keins verfügbar, beschreibst du das Risiko im PR und fragst den Nutzer. Ein gefundenes Secret: sofort melden, nicht nur aus dem Code entfernen; der Nutzer muss es widerrufen.

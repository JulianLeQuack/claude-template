---
name: new-requirement
description: Spec-driven workflow for a new feature, a change request or a change to existing behaviour.
argument-hint: "<Beschreibung der Anforderung> [als S|M|L]"
---

Anforderung: $ARGUMENTS

Größe und Regeln aus CLAUDE.md. Zur Einordnung nur `specs/product.md` und die Spec des betroffenen Features lesen. Branch `feat/REQ-<id>-<kurz>`.
1. Spec mit Kriterien inkl. Fehlerfall:
   - S, M: selbst. M bei nicht-trivialem Aufbau mit kurzem `design.md`; verlangen die Projektanweisungen eine Freigabe, auf "ok" warten.
   - L: `spec-architect`, Modus KOMPAKT, mit Feature-Ordner, Anforderung und allen bekannten Antworten. Antworten auf `[KLÄREN]` selbst einarbeiten, kein zweiter Aufruf.
2. Offene Fragen gesammelt mit Vorschlag an den Nutzer. Sonst Status `approved`.
3. Tests, dann kleinste Umsetzung. Betroffene Tests, einmal `make check`. Status `active`, Änderungshistorie.
4. S, M: Selbstprüfung. L: `reviewer`, Modus REVIEW, Befunde selbst beheben, kein zweites Review.
5. PR `feat(REQ-…): …` nach Template, mit Größe und Testnachweis. CI-Fehler: ein Versuch, dann fragen. Gefundenes Secret sofort melden.

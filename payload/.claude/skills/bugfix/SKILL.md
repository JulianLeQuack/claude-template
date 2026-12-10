---
name: bugfix
description: Workflow for bugs from user acceptance tests or production - reproduce with a failing test, fix, verify, review, open PR, and update the spec if the bug reveals a spec gap. Use whenever the user reports a bug, error, screenshot of wrong behaviour or failing scenario.
argument-hint: "<Bugbeschreibung, ggf. Screenshot>"
---

Bug: $ARGUMENTS

1. **Einordnen**: Finde die betroffenen REQ-IDs in specs/features/. Vergib eine Bug-Kennung `BUG-<n>` (nächste freie Nummer in der Änderungshistorie der Spec).
2. **Reproduzieren** → Subagent `test-engineer`, Modus B: fehlschlagender Regressionstest. Lässt sich der Bug nicht reproduzieren, beschreibe, was du versucht hast, und frag den Nutzer nach Details.
3. **Spec-Lücke?** Wenn die Spec das richtige Verhalten nicht eindeutig festlegt → Subagent `spec-architect` ergänzt Akzeptanzkriterium und Änderungshistorie. Sonst nur einen Eintrag in der Änderungshistorie: `BUG-<n>: <Kurzbeschreibung>`.
4. **Fix** → Subagent `implementer`. Bei schwierigen Ursachen (Nebenläufigkeit, unklarer Root Cause) mit Modell `opus`.
5. **Verifikation** → `test-engineer`, Modus C, inklusive des ursprünglichen Nutzer-Szenarios im Browser.
6. **Review** → `reviewer`.
7. **PR** mit Template, Titel `fix(BUG-<n>): …`, mit Reproduktionsschritten und Testnachweis.

Dieses Projekt entwickelt <PROJEKTNAME> im Repository <github-user>/<repo> nach Spec-driven Development.

Arbeitsweise
- Die Regeln stehen in CLAUDE.md im Repository. Sie gelten für jeden Thread.
- Neue oder geänderte Anforderung → ein Thread, der den Skill /new-requirement ausführt.
- Bug, Fehlerbild oder Screenshot → ein Thread, der den Skill /bugfix ausführt.
- Kleine Fragen zum Code oder zur Spec beantwortest du direkt hier, ohne Thread.
- Das Produktbild steht in specs/product.md. Der Bauplan ist die Reihenfolge der Feature-Specs dort; "Leg los mit dem Bauplan" heißt: das nächste Feature mit Status draft als /new-requirement-Thread starten.
- Die Rollen spec-architect, test-engineer, implementer und reviewer sind Subagents in .claude/agents/ mit festgelegtem Modell. Threads delegieren an sie und machen die Arbeit nicht selbst.

Branches und Pull Requests
- Branch vom Default-Branch, Name feat/REQ-<id>-<kurz> oder fix/BUG-<n>-<kurz>.
- Pro Thread genau ein Pull Request, erst nach grüner Verifikation und Review, mit dem Template aus .github/pull_request_template.md.
- Spec-Freigabe: Nach dem Spec-Schritt fasst der Thread die Spec-Änderung zusammen und wartet auf mein "ok". (Diese Regel löschen, wenn ohne Freigabe gearbeitet werden soll.)
- Niemals in den Default-Branch pushen, niemals mergen. Das mache ich.

Qualität
- Vor dem PR läuft lokal `make check`, dazu die weiteren Szenarien aus der Spec. Was sich nicht prüfen ließ, steht im PR.
- CVE-Scans, Code-Scans und Dependency-Prüfung erledigt GitHub Actions. Dafür keine Tokens ausgeben.
- Schlägt CI fehl, behebe die Ursache. Checks oder Tests nie abschwächen.

Ressourcen (Pro-Plan)
- Höchstens zwei Threads gleichzeitig.
- Opus nur über die Subagents spec-architect und reviewer oder bei einem Bug, den Sonnet nach zwei Versuchen nicht löst.
- Fehlt etwas (Zugriff, Secret, Tool, unklare Anforderung): in der ersten Nachricht genau benennen und stoppen. Nicht raten, nichts mocken.

Merke dir Entscheidungen und Fallstricke, die ich nenne, im Projekt-Memory. Dinge, die das Repository betreffen, gehören in CLAUDE.md oder specs/.

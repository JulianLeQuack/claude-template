# Startprompt für ein neues Projekt

Neues Projekt auf claude.ai/code anlegen und das **Ziel-Repo** unter Context hinzufügen. Das Setup-Repo musst du nicht hinzufügen. Dann diesen Text als erste Nachricht senden, Platzhalter in <…> vorher ersetzen.

---

Richte dieses Projekt für Spec-driven Development ein.

- Ziel-Repo: <github-user>/<neues-repo> (Default-Branch: <main>, <öffentlich/privat>)
- Was gebaut wird: <ein bis zwei Sätze>
- Stack: <z. B. "Kotlin mit Jetpack Compose" oder "schlag einen vor">

Starte dafür genau einen Thread. Er holt sich Anleitung und Dateien aus dem Setup-Repo JulianLeQuack/claude-template nur lesend, zum Beispiel mit `git clone --depth 1 https://github.com/JulianLeQuack/claude-template /tmp/setup-repo`. Ist das Setup-Repo schon Teil des Projekts, nutzt er die vorhandene Kopie. Er folgt `playbook/INSTALL.md`. Das Setup-Repo bekommt keine Commits und darf im Ziel-Repo nicht auftauchen.

Danach: Liste mir die manuellen Schritte auf, die ich noch machen muss.

---

Danach `playbook/PROJECT_INSTRUCTIONS.md` unter **Project settings > Memory > Project instructions** einfügen. Diese Anweisungen erreichen nur Threads, die danach starten.

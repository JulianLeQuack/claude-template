# Startprompt für ein neues Projekt

Neues Projekt auf claude.ai/code anlegen, nur das **leere Ziel-Repo** unter Context hinzufügen (nicht das Setup-Repo). Dann diesen Text als erste Nachricht senden, Platzhalter in <…> vorher ersetzen.

---

Richte dieses Projekt für Spec-driven Development ein.

- Ziel-Repo: <github-user>/<neues-repo> (Default-Branch: <main>, <öffentlich/privat>)
- Stack: <z. B. Node 22, TypeScript, Vite, React>
- Die Anwendung: <ein bis zwei Sätze>

Starte dafür genau einen Thread. Er holt sich die Anleitung und die Dateien aus dem Setup-Repo <github-user>/<setup-repo> nur lesend, zum Beispiel mit `git clone --depth 1 https://github.com/<github-user>/<setup-repo> /tmp/setup-repo`. Geht das Klonen nicht, soll er das Setup-Repo nur für diesen Thread hinzufügen. Er folgt `playbook/INSTALL.md` und kopiert nur das, was dort steht, ins Ziel-Repo. Das Setup-Repo gehört nicht zum Projekt, bekommt keine Commits und darf im Ziel-Repo nicht auftauchen.

Danach: Liste mir die manuellen Schritte auf, die ich noch machen muss.

---

Danach `playbook/PROJECT_INSTRUCTIONS.md` unter **Project settings > Memory > Project instructions** einfügen. Diese Anweisungen erreichen nur Threads, die danach starten.

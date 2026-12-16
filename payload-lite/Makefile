# Befehlsvertrag des Projekts: Claude, CI und Menschen rufen nur diese Targets auf.
# Beim Einrichten trägt Claude für jedes Target die Befehle des konkreten Stacks ein.
# Ein Target, das noch "todo" aufruft, ist nicht konfiguriert und schlägt absichtlich fehl.
# Optional: Gibt es automatisierte Akzeptanztests, ein Target `acceptance` anlegen und in CHECKS aufnehmen.
.RECIPEPREFIX = >
.PHONY: setup lint format-check test build check

CHECKS = lint format-check test build

todo = echo "Makefile-Target '$@' ist noch nicht konfiguriert (siehe CLAUDE.md, Abschnitt Befehle)" >&2; exit 1

setup:          ## Abhängigkeiten installieren (reproduzierbar, aus dem Lockfile)
> @$(todo)

lint:           ## statische Analyse, mit Typprüfung, wo der Stack sie hat
> @$(todo)

format-check:   ## Formatierung prüfen, ohne zu ändern
> @$(todo)

test:           ## Tests (Coverage optional)
> @$(todo)

build:          ## auslieferbares Artefakt bauen
> @$(todo)

check:          ## alles, was vor einem PR grün sein muss; Ausgabe nur bei Fehlern
> @log=$$(mktemp); for t in $(CHECKS); do \
>   if $(MAKE) --no-print-directory $$t >$$log 2>&1; then echo "ok   $$t"; \
>   else echo "FAIL $$t"; tail -n 60 $$log; rm -f $$log; exit 1; fi; \
> done; rm -f $$log

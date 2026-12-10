# Verfassung des Projekts

Nicht verhandelbare Grundsätze. Jede Spec, jedes Design und jeder PR wird gegen diese Artikel geprüft. Eine Abweichung braucht eine Begründung im Abschnitt "Abweichungen" des Designs. Die Verfassung selbst ändert sich nur per ADR in `specs/decisions/`, mit Begründung und Folgenabschätzung.

## Artikel 1: Die Spec ist die Quelle der Wahrheit
Verhalten, das nicht in einer Spec steht, wird nicht gebaut. Ändert sich Verhalten, ändert sich zuerst die Spec, im selben PR wie der Code.

## Artikel 2: Was und Warum getrennt vom Wie
`spec.md` beschreibt, was Nutzer brauchen und warum, ohne Technik. `design.md` beschreibt, wie. Technische Details in einer Spec sind ein Fehler.

## Artikel 3: Nicht raten
Unklares wird mit `[KLÄREN: konkrete Frage]` markiert und vor der Freigabe geklärt. Keine Annahme ohne Kennzeichnung `Annahme:`.

## Artikel 4: Test zuerst
Keine Implementierung, bevor Tests für die Akzeptanzkriterien existieren und aus dem richtigen Grund fehlschlagen. Reihenfolge: Schnittstellen- und Vertragstests, dann Integration, dann Akzeptanz, dann Unit.

## Artikel 5: Fehlerfälle sind Anforderungen
Jedes Requirement mit Eingaben, Zuständen oder externen Abhängigkeiten hat mindestens ein Kriterium für den Fehlerfall (`FALLS …, DANN SOLL …`): ungültige Eingaben, Grenzwerte, fehlende Verbindung, leere Daten, Nebenläufigkeit.

## Artikel 6: Echt vor Attrappe
Tests laufen gegen echte Abhängigkeiten, wo das in der Umgebung möglich ist (echte Datenbank, echtes Dateisystem). Mocks nur für Dienste, die nicht verfügbar oder nicht deterministisch sind, und dann mit Vertragstest.

## Artikel 7: Einfachheit
Die einfachste Lösung, die die Spec erfüllt. Keine spekulativen Features, keine Abstraktion "für später", Framework-Funktionen direkt nutzen statt sie zu umhüllen. Jede neue Abhängigkeit braucht ein ADR.

## Artikel 8: Sicher als Standard
Eingaben von außen werden validiert. Secrets liegen nie im Repo. Für jedes Feature mit Eingaben, Daten oder Netzwerk enthält `design.md` eine kurze Bedrohungsbetrachtung. Gemeldete Schwachstellen in Abhängigkeiten werden vor neuen Features behoben.

## Artikel 9: Beobachtbar und ehrlich scheitern
Fehler werden behandelt oder mit Kontext weitergegeben, nie stillschweigend verschluckt. Nutzer bekommen verständliche Fehlermeldungen, Entwickler genug Information zur Diagnose.

## Artikel 10: Prüfungen werden nicht abgeschwächt
Tests, Make-Targets, CI-Checks, Scan-Schwellen und Coverage-Grenzen werden nicht gelockert, um etwas grün zu bekommen. Nur per ADR.

## Projektspezifische Artikel
<Beim Einrichten optional ergänzen, z. B. Kompatibilität von Schnittstellen, Versionierung, Datenschutzvorgaben, Barrierefreiheit.>

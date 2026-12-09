> [!WARNING]
> Test-Branch – dient ausschließlich als Nachweis für DD-06.

# Test-Branch: DD-06 – Management and deletion of user-generated content

Dieser Branch dient zur Untersuchung der verschiedenen Optionen der Design Decision [DD-06: Management and deletion of user-generated content](https://github.com/sophialenz46/Yuni/blob/main/docs/design-decisions/dd-06.md).

Die Experimente wurden durchgeführt, ohne den Main-Branch und die ursprüngliche Projektdatenbank zu verändern.

## Vorbereitung der Testumgebung

- Separate SQLite-Datenbank (`yuni_dd06_test.sqlite`) eingerichtet
- Nicht relevante Beispieldaten entfernt
- Zusätzliche Testdaten für Beiträge, Antworten, Gruppenlinks, Nachhilfeangebote und Favoriten ergänzt
- Beispieldaten und deren Beziehungen überprüft

Die Experimente wurden mithilfe der Flask Shell und SQLAlchemy durchgeführt.

## Option 1: Permanent Deletion (Hard Delete)

Das dauerhafte Löschen von Inhalten wurde mit `db.session.delete()` und `db.session.commit()` getestet.

| Test | Ergebnis |
|---|---|
| Beitrag mit vorhandener Antwort löschen | Fehlgeschlagen (IntegrityError) |
| Einzelne Antwort löschen | Erfolgreich |
| WhatsApp-Gruppenlink löschen | Erfolgreich |
| Nachhilfeangebot löschen | Erfolgreich |
| Beitrag ohne Antwort löschen | Erfolgreich |
| Beitrag mit Cascade Delete löschen | Erfolgreich, zugehörige Antwort ebenfalls gelöscht |

Für das Cascade-Delete-Experiment wurde die Beziehung zwischen Beitrag und Antwort um `cascade='all, delete'` erweitert.

## Option 2: Soft Deletion (Soft Delete)

Das Datenmodell wurde um das Boolean-Attribut `geloescht` erweitert. Die Funktionsweise wurde exemplarisch anhand eines Beitrags getestet.

| Test | Ergebnis |
|---|---|
| Beitrag als gelöscht markieren | Erfolgreich |
| Zugehörige Antworten erhalten | Erfolgreich |
| Gelöschten Beitrag herausfiltern | Erfolgreich |
| Gelöschten Beitrag wiederherstellen | Erfolgreich |
| Favoritenbeziehungen überprüfen | Weiterhin vorhanden |

## Option 3: Content-specific Approach

Diese Option basiert auf den Experimenten zu Hard Delete und Soft Delete. Die Kombination der beiden Strategien wurde aus den bisherigen Testergebnissen abgeleitet und nicht separat getestet.

## Quellen

- [Full-Stack Web Development – SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html)
- [SQLAlchemy Documentation – Cascade Delete](https://docs.sqlalchemy.org/en/20/orm/cascades.html#delete)

---

Die Auswertung und der Vergleich der Optionen sowie die endgültige Entscheidung befinden sich in DD-06 auf dem Main-Branch.

Dieser Branch bleibt ausschließlich als Nachweis (Proof) bestehen und wird nicht in `main` übernommen.
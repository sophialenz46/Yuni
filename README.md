> [!WARNING]
> Test-Branch – dient ausschließlich als Nachweis für DD-12.

# Test-Branch: DD-12 – Account deactivation in addition to account deletion

Dieser Branch dient zur Untersuchung der Option „Löschen und Deaktivieren“ der Design Decision [DD-12: Account deactivation in addition to account deletion](https://github.com/sophialenz46/Yuni/blob/main/docs/design-decisions/dd-12.md).

Das Experiment wurde durchgeführt, ohne den Main-Branch zu verändern. Die Option „Nur Löschen“ ist auf dem Main-Branch umgesetzt.

## Umsetzung im Experiment

- Spalte `aktiv` (Boolean) in der Tabelle `Benutzer` ergänzt
- Neue Route `/einstellungen/deaktivieren`: Passwort prüfen, `aktiv = False` setzen, abmelden
- Neuer Kasten „Konto deaktivieren“ auf der Einstellungsseite, „Konto löschen“ bleibt unverändert
- Beim Anmelden wird ein deaktiviertes Konto wieder aktiviert
- Im letzten Schritt werden beim Deaktivieren auch die eigenen Nachhilfeangebote ausgeblendet (`Angebot.aktiv = False`)

## Vorbereitung der Testumgebung

- Datenbank neu erstellt mit `flask init-db` und Beispieldaten geladen über `/insert/sample`
- Mit dem Demo-Konto ein Nachhilfeangebot erstellt (die Beispieldaten enthalten für das Demo-Konto nur Forumsbeiträge, eine Antwort und einen Gruppenlink, aber kein Angebot)
- Ein zweites Konto registriert, um die Seiten aus Sicht einer anderen Person zu prüfen

## Test 1: Deaktivieren und Wieder-Aktivieren

| Test | Ergebnis |
|---|---|
| Konto auf der Einstellungsseite deaktivieren | Erfolgreich, Person wird abgemeldet |
| Mit dem deaktivierten Konto erneut anmelden | Erfolgreich, Konto wird wieder aktiviert („Willkommen zurück“) |


## Test 2: Sichtbarkeit der Inhalte (ohne Ausblenden der Angebote)

Stand bis Commit `3fac203`. Die zweite Person öffnet nach dem Deaktivieren die Seiten.

| Test | Ergebnis |
|---|---|
| Nachhilfeangebote des deaktivierten Kontos in der Nachhilfe-Suche | Weiterhin sichtbar |
| Forumsbeiträge des deaktivierten Kontos | Weiterhin sichtbar |


## Test 3: Angebote beim Deaktivieren mit ausblenden

Stand ab Commit `6ec68e1`.

| Test | Ergebnis |
|---|---|
| Nachhilfeangebote des deaktivierten Kontos in der Nachhilfe-Suche | Ausgeblendet, da die Suche nur Angebote mit `aktiv = True` zeigt |
| Forumsbeiträge des deaktivierten Kontos | Weiterhin sichtbar |
| Nach dem Wieder-Aktivieren durch Anmelden | Angebote bleiben ausgeblendet |

Alle Angebote beim Wieder-Aktivieren automatisch einzublenden wäre nicht korrekt: Auch Angebote, die die Person vorher selbst auf der Profilseite ausgeblendet hatte, würden dann wieder sichtbar, da beide Fälle dieselbe Spalte `aktiv` verwenden.


## Forumsbeiträge, Antworten und Gruppenlinks

Die Nachhilfeangebote dienten als stellvertretender Fall und haben gezeigt, dass das Ausblenden technisch funktioniert. Für Forumsbeiträge, Antworten und Gruppenlinks wurden stattdessen im Code die Stellen ermittelt, die denselben Filter auf den Status der erstellenden Person bräuchten:

- mindestens 5 Abfragen in `community.py` (Forumübersicht, einzelner Beitrag, Antwort schreiben, Gruppenlinks)
- Antwortlisten und Antwortzahlen in den Forum-Templates


## Quellen

- [Full-Stack Web Development – SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html)
- [Dozenten-Repository fswd-app](https://github.com/hwrberlin/fswd-app)

---

Die Auswertung und der Vergleich der Optionen sowie die endgültige Entscheidung befinden sich in DD-12 auf dem Main-Branch.

Dieser Branch bleibt ausschließlich als Nachweis (Proof) bestehen und wird nicht in `main` übernommen.
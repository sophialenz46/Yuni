> [!WARNING]
> Test-Branch – dient ausschließlich als Nachweis für DD-05.

# Test-Branch: DD-05 – Community communication – internal forum or real-time chat

Dieser Branch dient zur Untersuchung der verschiedenen Optionen der Design Decision [DD-05: Community communication – internal forum or real-time chat](https://github.com/sophialenz46/Yuni/blob/main/docs/design-decisions/dd-05.md).

Die Experimente wurden durchgeführt, ohne den Main-Branch und die ursprüngliche Projektdatenbank zu verändern.

## Vorbereitung der Testumgebung

- Separate SQLite-Datenbank (`yuni_dd05_test.sqlite`) eingerichtet
- Nicht relevante Beispieldaten entfernt
- Zweiten Demo-Benutzer ergänzt
- Beispieldaten und deren Beziehungen überprüft

Die Experimente wurden mithilfe von Flask, SQLAlchemy und HTML-Templates durchgeführt.

## Option 1: Internal Forum

Ein Forum-Prototyp wurde mithilfe der bestehenden Datenmodelle und des Templates `test_forum.html` implementiert.

| Test | Ergebnis |
|---|---|
| Vorhandene Beiträge und Antworten anzeigen | Erfolgreich |
| Beiträge erstellen und speichern | Erfolgreich |
| Antworten erstellen und speichern | Erfolgreich |
| Antworten den entsprechenden Beiträgen zuordnen | Erfolgreich |
| Kategorien, Autoren und Zeitstempel anzeigen | Erfolgreich |

## Option 2: Real-time Chat

Das Datenmodell wurde um die Tabelle `Chatnachricht` erweitert und das Template `test_chat.html` erstellt.

Die automatische Aktualisierung der Seite wurde mithilfe von HTML Meta Refresh in einem Intervall von 20 Sekunden implementiert.

```html
<meta http-equiv="refresh" content="20">
```

| Test | Ergebnis |
|---|---|
| Nachrichten erstellen und speichern | Erfolgreich |
| Nachrichten chronologisch anzeigen | Erfolgreich |
| Seite automatisch aktualisieren | Erfolgreich |
| Nachrichten zwischen zwei Browserfenstern austauschen | Erfolgreich |
| Noch nicht abgesendete Nachrichten bei der Aktualisierung beibehalten | Fehlgeschlagen |

Noch nicht abgesendete Nachrichten gingen bei der automatischen Aktualisierung der Seite verloren. Die getestete Implementierung ermöglicht eine annähernde Echtzeitkommunikation, jedoch keine tatsächliche Echtzeitkommunikation.

## Zusätzliche Quelle

- [MDN Web Docs – HTML Meta Refresh](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta)
## Commit-Nachweise

- [DD-05 überarbeiten](https://github.com/sophialenz46/Yuni/commit/5547be2ff51d577fdaba2f0c2bb753d980a24519)
- [Separate Testdatenbank für DD-05 konfigurieren](https://github.com/sophialenz46/Yuni/commit/e57e1017eaba1ad7a7bd8833f43457a9905b3dd6)
- [Nicht relevante Beispieldaten für DD-05 entfernen](https://github.com/sophialenz46/Yuni/commit/e242535da23b564fe1bf8ca5c894a966d2e4156b)
- [Relevante Testdaten für DD-05 ergänzen](https://github.com/sophialenz46/Yuni/commit/2218f95e0feea61234e7f5aeae85625b7892a76a)
- [DD-05: Testforum mit Datenbankanbindung implementieren](https://github.com/sophialenz46/Yuni/commit/213a29b2f0bc7600569da28a56b27df5dfcbad4f)
- [DD-05: Internal Forum testen](https://github.com/sophialenz46/Yuni/commit/b33ac28c0551337be5815e9bd9666287d7fe6d86)
- [Datenmodell für Chatnachrichten ergänzen](https://github.com/sophialenz46/Yuni/commit/351a6bee94f67e41f0d30510a97c416a03e9e65d)
- [Real-time Chat implementieren und testen](https://github.com/sophialenz46/Yuni/commit/41198e4c665295b4d762b50daea1c9a05bb54124)
- [Durchführung und Testergebnisse dokumentieren](https://github.com/sophialenz46/Yuni/commit/09e31da733211a60293b5afdcf0aeda6795a639e)
> [!WARNING]
> Test-Branch – dient ausschließlich als Nachweis für DD-04.

# Test-Branch: DD-04 – Scope of the tutoring functionality – offers only or also requests

Dieser Branch dient zur Untersuchung der Optionen der Design Decision [DD-04: Scope of the tutoring functionality – offers only or also requests](https://github.com/sophialenz46/Yuni/blob/main/docs/design-decisions/dd-04.md).

Die Experimente wurden durchgeführt, ohne den Main-Branch zu verändern.

## Vorbereitung der Testumgebung

- Seiten „Nachhilfe suchen“ und „Nachhilfe anbieten“ als Vorlage kopiert
- Seiten von „Suche“ in „Gesuch“ umbenannt, um eine Verwechslung mit der Suchfunktion zu vermeiden
- Beispiel-Gesuche für den Demo-Benutzer in `beispieldaten.py` ergänzt

Die Experimente wurden mithilfe von Flask, Flask-WTF, SQLAlchemy und HTML-Templates durchgeführt.

+ **Option 1: Tutoring offers only**
+ **Option 2: Tutoring offers and tutoring requests**


## Quellen

- [Full-Stack Web Development – User interfaces with WTForms and Bootstrap](https://hwrberlin.github.io/fswd/user-interfaces.html)
- [Full-Stack Web Development – SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html)

## Commit-Nachweise

- [Kopieren von den HTML-Seiten als Vorlage](https://github.com/sophialenz46/Yuni/commit/6c62ab28120c6a1a5525660639ffb74601fe6154)
- [Neue Seiten zur Navigation hinzufügen](https://github.com/sophialenz46/Yuni/commit/6b691ec434f46ab93c599fda58e9222f8cba8a3c)
- [HTML an neue Seiten anpassen](https://github.com/sophialenz46/Yuni/commit/012b20b0e941b072fe982c91799f19e70c4a40a9)
- [Umbenennung für mehr Klarheit](https://github.com/sophialenz46/Yuni/commit/38544abffcf002e3caf8a49b6d1c39803465efd2)
- [Tabelle Gesuch in DB erstellen](https://github.com/sophialenz46/Yuni/commit/055cd9c53385e2eac244502f0baf73123f5887e5)
- [Neue Routen hinzufügen](https://github.com/sophialenz46/Yuni/commit/66a62a9002dcc9b5fd8f1c604e74caf9429d38f2)
- [HTML anpassen](https://github.com/sophialenz46/Yuni/commit/4a8ca00f87ded82562e6981456efe5d9d3ed3076)
- [Navigation anpassen](https://github.com/sophialenz46/Yuni/commit/78477fbdd845cfe3a9f6216d0df214d002980dfd)
- [Weiterleitung zu „Gesuch erstellen“ bei leerem Suchergebnis](https://github.com/sophialenz46/Yuni/commit/ff91bd817249534fd87b2ab0584c2d51d5b350fa)
- [Fehlerkorrektur](https://github.com/sophialenz46/Yuni/commit/c1533adad40b3f7d113a3e64fc8305dde31acdf0)
- [Beispiel-Gesuche anlegen](https://github.com/sophialenz46/Yuni/commit/8e13c4f849a718b050fa53a90b4d42961c021bcb)
- [Fehler in DB beheben](https://github.com/sophialenz46/Yuni/commit/d4b3405d5bb58168b164a4e33e8d751c34d2e738)
- [Preis → max_preis und doppelte Checkbox entfernen](https://github.com/sophialenz46/Yuni/commit/2dd5b9f2098f7c02e91b730f3aed4945a2059264)

---

Die Auswertung und der Vergleich der Optionen sowie die endgültige Entscheidung befinden sich in DD-04 auf dem Main-Branch.

Dieser Branch bleibt ausschließlich als Nachweis (Proof) bestehen und wird nicht in `main` übernommen.

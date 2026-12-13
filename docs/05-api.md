[← Documentation Home](README.md)

# API

Yuni bietet eine JSON-API für Programme, die die Daten der Plattform nutzen möchten. Alle Endpunkte sind nur für angemeldete Studierende der HWR Berlin nutzbar.

**Spezifikation:** Die vollständige Beschreibung aller Endpunkte, Parameter und Antworten steht in der OpenAPI-Datei [`static/api/openapi.yaml`](../static/api/openapi.yaml). Die laufende App stellt sie unter `/static/api/openapi.yaml` bereit. Lesbar dargestellt wird sie, indem man den Inhalt in den [Swagger Editor](https://editor.swagger.io) einfügt.

## Zweck der Endpunkte

| Endpunkt | Verantwortlich | Wer nutzt ihn maschinell? |
|---|---|---|
| `GET /api/angebote/` | Seynabou Mbaye | Eine mobile Yuni-App oder eine Moodle-Erweiterung, die passende Nachhilfeangebote direkt im Kurs eines Moduls anzeigt. |
| `GET /api/guides/` | Gizem Söylemez | *in progress* |
| `GET /api/forum/` | Sophia Lenz | *in progress* |
| `GET /api/profil` | Amine Özdemir | Eine mobile Yuni-App, die nach dem Login Namen, Benutzernamen, Hochschule und Studiengang der angemeldeten Person im Kopfbereich anzeigt, ohne die HTML-Profilseite zu laden. |

## Gemeinsame Regeln

- **Pfade:** `/api/<ressource>/` für Listen, `/api/<ressource>/<id>` für einzelne Einträge; Ressourcen im Plural und klein geschrieben.
- **Listen:** immer `{"anzahl": …, "eintraege": [ … ]}`, bei leeren Ergebnissen `{"anzahl": 0, "eintraege": []}`.
- **Fehler:** immer `{"title": …, "status": …, "detail": …}`, erzeugt über `api_error()` in [`api.py`](../api.py).
- **Statuscodes:** 200 Erfolg · 400 ungültiger Parameter · 401 nicht angemeldet · 404 nicht gefunden.
- **Anmeldung:** über die Session von Yuni. Geschützte Endpunkte nutzen `@api_login_required` aus [`api.py`](../api.py) und geben Gästen eine 401 als JSON zurück, statt auf die Anmeldeseite weiterzuleiten.
- **Feldnamen:** deutsch und in snake_case wie in der Datenbank (`titel`, `preis`, `erstellt_am`).

## Beispielaufrufe

Die API nutzt die Session von Yuni. Für Aufrufe mit `curl` braucht man deshalb das Session-Cookie: nach dem Login im Browser **F12** → *Anwendung/Speicher* → *Cookies* → Wert von `session` kopieren.

### `GET /api/angebote/`

| Fall | Aufruf | Antwort |
|---|---|---|
| Erfolg | `curl.exe -i -b "session=<wert>" "http://127.0.0.1:5000/api/angebote/?Lernformat=online&Preis=20"` | `200` · `{"anzahl": 1, "eintraege": [{"id": 1, "titel": "…", "preis": 15.0, …}]}` |
| Ungültiger Parameter | `curl.exe -i -b "session=<wert>" "http://127.0.0.1:5000/api/angebote/?Preis=abc"` | `400` · `{"title": "Ungültiger Parameter", "status": 400, "detail": "Der Wert für \"Preis\" ist ungültig."}` |
| Nicht angemeldet | `curl.exe -i "http://127.0.0.1:5000/api/angebote/"` | `401` · `{"title": "Nicht angemeldet", "status": 401, "detail": "Für diesen API-Endpunkt ist eine gültige Anmeldung erforderlich."}` |

### `GET /api/profil`

| Fall | Aufruf | Antwort |
|---|---|---|
| Erfolg | `curl.exe -i -b "session=<wert>" "http://127.0.0.1:5000/api/profil"` | `200` · `{"id": 1, "benutzername": "demo", "vorname": "Max", "nachname": "Mustermann", "email": "demo@stud.hwr-berlin.de", "hochschule": "HWR Berlin", "studiengang": "Wirtschaftsinformatik"}` |
| Nicht angemeldet | `curl.exe -i "http://127.0.0.1:5000/api/profil"` | `401` · `{"title": "Nicht angemeldet", "status": 401, "detail": "Für diesen API-Endpunkt ist eine gültige Anmeldung erforderlich."}` |

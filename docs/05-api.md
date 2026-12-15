[← Documentation Home](README.md)

# API

Yuni provides a JSON API for programs that want to use the platform's data. All endpoints are only accessible to registered students of HWR Berlin.

**Specification:** The complete description of all endpoints, parameters, and responses can be found in the OpenAPI file [`static/api/openapi.yaml`](../static/api/openapi.yaml). The running app serves it at `/static/api/openapi.yaml`. To view it in a readable form, paste its content into the [Swagger Editor](https://editor.swagger.io).

**Language:** Like the rest of Yuni, the API uses German field names, parameters and messages (e.g. `anzahl`, `Preis`, `"Nicht angemeldet"`). They are kept in German below so that the examples match the actual responses.

## Purpose of the endpoints

| Endpoint | Responsible | Who uses it as a machine client? |
|---|---|---|
| `GET /api/angebote/` | Seynabou Mbaye | A mobile Yuni app or a Moodle extension that shows matching tutoring offers directly in the course of a module. |
| `GET /api/guides/` | Gizem Söylemez | A mobile Yuni app or a website of the university that shows the study guides by phase without loading the HTML pages. |
| `GET /api/forum/` | Sophia Lenz | A mobile Yuni app that retrieves forum posts and displays questions and discussions without loading the HTML forum page. |
| `GET /api/gruppenlinks/` | Sophia Lenz | A mobile Yuni app or a university portal that retrieves and displays relevant WhatsApp group invitation links for students. |
| `GET /api/profil` | Amine Özdemir | A mobile Yuni app that shows the name, username, university and study program of the logged-in person in its header after login, without loading the HTML profile page. |

## Shared rules

- **Paths:** `/api/<ressource>/` for lists, `/api/<ressource>/<id>` for single entries; resources in plural and lower case. Exception: `/api/profil` returns the single profile of the logged-in person and therefore has no trailing slash.
- **Lists:** always `{"anzahl": …, "eintraege": [ … ]}`, for empty results `{"anzahl": 0, "eintraege": []}`.
- **Errors:** always `{"title": …, "status": …, "detail": …}`, created with `api_error()` in [`api.py`](../api.py).
- **Status codes:** 200 success · 400 invalid parameter · 401 not logged in · 404 not found.
- **Authentication:** via the Yuni session. Protected endpoints use `@api_login_required` from [`api.py`](../api.py) and return 401 as JSON to guests instead of redirecting them to the login page.
- **Field names:** German and in snake_case, as in the database (`titel`, `preis`, `erstellt_am`).
- **Query parameters:** lower case (`q`, `kategorie`). Exception: `/api/angebote/` uses the same parameter names as the filter form of the search page (`Fachbereich`, `Studiengang`, `Modul`, `Lernformat`, `Preis`), because the HTML search and the API share the filter function `filter_angebote()` and therefore always return the same offers.

## Example requests

The API uses the Yuni session. For requests with `curl`, you therefore need the session cookie: after logging in in the browser, open the developer tools (**F12**, on macOS **Cmd + Option + I**) → *Application/Storage* → *Cookies* → copy the value of `session`.
All requests below were tested on 15.12.2026 with the sample data (`/insert/sample`).

Flask encodes umlauts in JSON as escape sequences (e.g. `Pr\u00fcfungen`). For readability, the responses below show them as normal characters and are shortened with `…`.


### `GET /api/angebote/`

| Case | Request | Response |
|---|---|---|
| Success | `curl.exe -i -b "session=<wert>" "http://127.0.0.1:5000/api/angebote/?Lernformat=online&Preis=20"` | `200` · `{"anzahl": 2, "eintraege": [{"id": 3, "titel": "Mathe-Grundlagen für Wirtschaftsstudiengänge", "lernformat": "both", "preis": 12.5, "modul": null, "fachbereich": "Wirtschaft und Finanzen", "studiengang": "Informatik", "tutor": {"vorname": "Maxeline", "nachname": "Musterline", "email": "maxeline.musterline@stud.hwr-berlin.de"}, …}, {"id": 1, "titel": "Python für Anfänger", "lernformat": "online", "preis": 15.0, "modul": "Programmierung", "fachbereich": "Informatik und Wirtschaftsinformatik",}]}` |
| Invalid parameter | `curl.exe -i -b "session=<wert>" "http://127.0.0.1:5000/api/angebote/?Preis=abc"` | `400` · `{"title": "Ungültiger Parameter", "status": 400, "detail": "Der Wert für \"Preis\" ist ungültig."}` |
| Not logged in | `curl.exe -i "http://127.0.0.1:5000/api/angebote/"` | `401` · `{"title": "Nicht angemeldet", "status": 401, "detail": "Für diesen API-Endpunkt ist eine gültige Anmeldung erforderlich."}` |

### `GET /api/profil`

| Case | Request | Response |
|---|---|---|
| Success | `curl.exe -i -b "session=<wert>" "http://127.0.0.1:5000/api/profil"` | `200` · `{"id": 1, "benutzername": "demo", "vorname": "Max", "nachname": "Mustermann", "email": "demo@stud.hwr-berlin.de", "hochschule": "HWR Berlin", "studiengang": "Wirtschaftsinformatik"}` |
| Not logged in | `curl.exe -i "http://127.0.0.1:5000/api/profil"` | `401` · `{"title": "Nicht angemeldet", "status": 401, "detail": "Für diesen API-Endpunkt ist eine gültige Anmeldung erforderlich."}` |

### `GET /api/forum/`

| Case | Request | Response |
|---|---|---|
| Success | `curl.exe -i -b "session=<wert>" "http://127.0.0.1:5000/api/forum/?q=Pr%C3%BCfungen"` | `200` · `{"anzahl": 1, "eintraege": [{"id": 1, "text": "Wie melde ich mich für Prüfungen an?", "kategorie": "Prüfungen", "benutzername": "demo", "erstellt_am": "2026-12-15T17:45:54.869008", "anzahl_antworten": 1}]}` |
| Invalid parameter | `curl.exe -i -b "session=<wert>" "http://127.0.0.1:5000/api/forum/?kategorie=abc"` | `400` · `{"title": "Ungültiger Parameter", "status": 400, "detail": "Die Kategorie muss eine positive Ganzzahl sein."}` |
| Not logged in | `curl.exe -i "http://127.0.0.1:5000/api/forum/"` | `401` · `{"title": "Nicht angemeldet", "status": 401, "detail": "Für diesen API-Endpunkt ist eine gültige Anmeldung erforderlich."}` |

### `GET /api/gruppenlinks/`

| Case | Request | Response |
|---|---|---|
| Success | `curl.exe -i -b "session=<wert>" "http://127.0.0.1:5000/api/gruppenlinks/?q=Wirtschaftsinformatik"` | `200` · `{"anzahl": 1, "eintraege": [{"id": 1, "name": "Wirtschaftsinformatik - Lerngruppe", "link": "https://chat.whatsapp.com/KCET4XurBas4MDSX8wrISl", "kategorie": "Studium"}]}` |
| Invalid parameter | `curl.exe -i -b "session=<wert>" "http://127.0.0.1:5000/api/gruppenlinks/?kategorie=abc"` | `400` · `{"title": "Ungültiger Parameter", "status": 400, "detail": "Die Kategorie muss eine positive Ganzzahl sein."}` |
| Not logged in | `curl.exe -i "http://127.0.0.1:5000/api/gruppenlinks/"` | `401` · `{"title": "Nicht angemeldet", "status": 401, "detail": "Für diesen API-Endpunkt ist eine gültige Anmeldung erforderlich."}` |

### `GET /api/guides/`

| Case | Request | Response |
|---|---|---|
| Success | `curl.exe -i -b "session=<wert>" "http://127.0.0.1:5000/api/guides/"` | `200` · `{"anzahl": 4, "eintraege": [{"id": 1, "phase": "Studienstart", "titel": "Ersti-Guide", …}]}` |
| Not logged in | `curl.exe -i "http://127.0.0.1:5000/api/guides/"` | `401` · `{"title": "Nicht angemeldet", "status": 401, "detail": "Für diesen API-Endpunkt ist eine gültige Anmeldung erforderlich."}` |

On macOS and Linux, the command is `curl` instead of `curl.exe`.

# Gemeinsame Hilfsfunktionen für alle API-Endpunkte (Seynabou)
# Aufbau nach dem Kurs-Notebook "REST API Design" (fswd-app, Branch api)
from functools import wraps
from konto import aktueller_benutzer


# Einheitliche Fehlerantwort: {"title": ..., "status": ..., "detail": ...}
# Gibt wie im Notebook (Inhalt, Statuscode, Header) zurück.
def api_error(title, status, detail, headers=None):
    return {
        'title': title,
        'status': status,
        'detail': detail,
    }, status, headers or {}


# Wie login_required, aber für die API: Gäste bekommen 401 als JSON
# statt einer Weiterleitung auf die Anmeldeseite.
def api_login_required(view):
    @wraps(view)
    def geschuetzte_api_view(*args, **kwargs):
        if aktueller_benutzer() is None:
            return api_error(
                'Nicht angemeldet', 401,
                'Für diesen API-Endpunkt ist eine gültige Anmeldung erforderlich.',
            )
        return view(*args, **kwargs)
    return geschuetzte_api_view
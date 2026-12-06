# Seynabou
from flask import Blueprint, render_template
# Importiere die Datenbank und Angebot + Benutzer für Kontaktaufnahme
from db import db, Angebot, Benutzer

# Blueprint für nachhilfe erstellen
bp = Blueprint('nachhilfe', __name__)

# - Routen für die Nachhilfe-Seiten ----------------------------------

@bp.route('/nachhilfe/anbieten')
def nachhilfe_anbieten():
    return render_template('nachhilfe_anbieten.html')

@bp.route('/nachhilfe/suchen')
def nachhilfe_suchen():
    # Aktive Angebote zusammen mit der Person laden, die sie erstellt hat
    angebote = db.session.execute(
        db.select(Angebot, Benutzer)
        .join(Benutzer, Angebot.benutzer_id == Benutzer.id)
        .where(Angebot.aktiv == True)
    ).all()
    return render_template('nachhilfe_suchen.html', angebote=angebote)


# ----- NACHHILFE ANBIETEN -----------------------------------------
# TODO: 
# - Route /nachhilfe/anbieten auf methods=['GET', 'POST'] erweitern
# - Prüfen: Titel, Beschreibung, Lernformat, Preis ausgefüllt; Preis ist Zahl (Komma erlauben)
# - Fehlermeldung anzeigen, Eingaben bleiben erhalten (auf fehlerhafte Eingaben vorbereiten)
# - Speichern mit aktiv = True → Erfolgsmeldung

# ----- ANGEBOTSKARTE ----------------------------------------------
# TODO: 
# - Initialen, Name, „HWR Berlin – Studiengang“ (Benutzer.hochschule + Studiengang.name),
#   Beschreibung, Tags/Kategorie, Preis, Lernformat

# ----- NACHHILFE SUCHEN -----------------------------
# TODO: 
# - Filterfunktion filter_angebote(params) bauen, die nur aktive Angebote lädt
#   → wird von Suche UND API benutzt
# - Lernformat- und Preis-Filter einbauen
# - Anzahl der Treffer anzeigen

# Später: API, Warten auf Login (Amine), DD03, DD04


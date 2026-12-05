# Seynabou
from flask import Blueprint, render_template
# Importiere die Datenbank und Angebot + Benutzer für Kontaktaufnahme
from db import db, Angebot, Benutzer

# Blueprint für nachhilfe erstellen
bp = Blueprint('nachhilfe', __name__)

#Routen für die Nachhilfe-Seiten
@bp.route('/nachhilfe/anbieten')
def nachhilfe_anbieten():
    return render_template('nachhilfe_anbieten.html')

# Route für die Suche nach Nachhilfeangeboten
@bp.route('/nachhilfe/suchen')
def nachhilfe_suchen():
    # Aktive Angebote zusammen mit der Person laden, die sie erstellt hat
    angebote = db.session.execute(
        db.select(Angebot, Benutzer)
        .join(Benutzer, Angebot.benutzer_id == Benutzer.id)
        .where(Angebot.aktiv == True)
    ).all()
    return render_template('nachhilfe_suchen.html', angebote=angebote)


#temp.: Vorlage -------------------------------------------
#@app.route('/todos/', methods=['GET', 'POST'])
#def todos():
#    if request.method == 'GET':
#        pass  # Meaningful code to show all to-dos missing
#        return ''
#    else:  # request.method == 'POST'
#        pass  # Meaningful code to create to-do missing
#        return ''

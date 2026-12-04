# Seynabou
from flask import Blueprint, render_template
from db import db, insert_sample
from db import db, insert_sample, Angebot, Benutzer

# Blueprint für nachhilfe erstellen
bp = Blueprint('nachhilfe', __name__)

#Routen für die Nachhilfe-Seiten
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


@bp.route('/insert/sample')
def run_insert_sample():
    insert_sample()
    return 'Testdaten für DD-02 wurden angelegt.'

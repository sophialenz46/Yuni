# Sophia
from flask import Blueprint, render_template
from db import db, GruppenLink, Kategorie
from konto import aktueller_benutzer, login_required
from forms import GruppenTeilenForm

# Blueprint für community erstellen
bp = Blueprint('community', __name__)

#Routen für die Community-Seiten
@bp.route('/community/forum')
def community_forum():
    return render_template('community_forum.html')


# WhatsApp-Gruppen und Kategorien aus der Datenbank abrufen
@bp.route('/community/gruppen')
def community_links():
    gruppen = db.session.scalars(
        db.select(GruppenLink)
    ).all()

    kategorien = db.session.scalars(
        db.select(Kategorie)
    ).all()

    # Formular erstellen und Kategorien zuordnen
    form = GruppenTeilenForm()
    form.kategorie.choices = [
        (kategorie.id, kategorie.name)
        for kategorie in kategorien
    ]

    return render_template(
        'community_links.html',
        gruppen=gruppen,
        kategorien=kategorien,
        form=form
    )
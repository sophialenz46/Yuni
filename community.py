# Sophia
from flask import Blueprint, render_template
from db import db, GruppenLink

# Blueprint für community erstellen
bp = Blueprint('community', __name__)

#Routen für die Community-Seiten
@bp.route('/community/forum')
def community_forum():
    return render_template('community_forum.html')

# WhatsApp-Gruppen aus der Datenbank abrufen
@bp.route('/community/gruppen')
def community_links():
    gruppen = db.session.scalars(
        db.select(GruppenLink)
    ).all()
    return render_template('community_links.html', gruppen=gruppen)
# Gizem
from flask import Blueprint, render_template, redirect, url_for, flash, request
from db import db, Guide, GuideAbschnitt, GuidePunkt
from konto import login_required
from api import api_error, api_login_required

# Blueprint für Studienguides erstellen
bp = Blueprint('guides', __name__)

#Routen für die Studienguide-Seiten
@bp.route('/guides')
@login_required
def guides():
    guides = db.session.execute(db.select(Guide).order_by(Guide.id)).scalars()
    sprache = request.args.get('lang', 'de')
    return render_template('studienguides.html', guides=guides, sprache=sprache, uebersetzen=uebersetzen) 


@bp.route('/guides/<int:id>')
@login_required
def guide(id):
    guide = db.session.get(Guide, id)
    if guide is not None:
        return render_template('studienguide.html', guide=guide)
    else:
        flash('Diesen Guide gibt es leider nicht', 'warning')
        return redirect(url_for('guides.guides'))
    

# ----- API: /api/guides/ (Gizem) --------------------------------
# Alle Studien-Guides für die API
# Wandelt einen Guide in ein Dict für die JSON-Antwort um
def guide_to_dict(guide):
    return {
        'id': guide.id,
        'phase': guide.phase,
        'titel': guide.titel,
        'text': guide.text, 
        'beschreibung': guide.beschreibung,
        'pdf_datei': guide.pdf_datei,
    }

# GET /api/guides/: alle Guides als JSON
@bp.route('/api/guides/')
@api_login_required
def list_guides():
    guides = db.session.execute(db.select(Guide).order_by(Guide.id)).scalars().all()
    eintraege = [guide_to_dict(guide) for guide in guides]
    return {'anzahl':len(eintraege), 'eintraege': eintraege}

# Für Design Decision 07: Übersetzung mit Python Dictionary
Englisch = {
    'Studien-Guides' : 'Study guides',
    'WISSEN FÜR JEDE PHASE' : 'KNOWLEDGE FOR EVERY PHASE',
    'Dein Studium, Schritt für Schritt' : 'Your studies, step by step',
    'Orientierung, Checklisten und Tipps für alle wichtigen Studienphasen.' : 'Orientation, checklists, and tips for all important study phases.',
    'Guide ansehen →' : 'View guide →'
}
# Gibt Text in der gewählten Sprache zurück
def uebersetzen(text, sprache):
    if sprache == 'en':
        return Englisch.get(text, text)
    return text
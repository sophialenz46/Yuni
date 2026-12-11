# Gizem
from flask import Blueprint, render_template, redirect, url_for, flash
from db import db, Guide, GuideAbschnitt, GuidePunkt
from konto import login_required

# Blueprint für Studienguides erstellen
bp = Blueprint('guides', __name__)

#Routen für die Studienguide-Seiten
@bp.route('/guides')
@login_required
def guides():
    guides = db.session.execute(db.select(Guide).order_by(Guide.id)).scalars()
    return render_template('studienguides.html', guides=guides) 


@bp.route('/guides/<int:id>')
@login_required
def guide(id):
    guide = db.session.get(Guide, id)
    if guide is not None:
        return render_template('studienguide.html', guide=guide)
    else:
        flash('Diesen Guide gibt es leider nicht', 'warning')
        return redirect(url_for('guides.guides'))
    



# Sophia
from flask import Blueprint, render_template
from db import db, Beitrag, Kategorie

# Blueprint für community erstellen
bp = Blueprint('community', __name__)

#Routen für die Community-Seiten
@bp.route('/community/forum')
def community_forum():
    return render_template('community_forum.html')


@bp.route('/community/links')
def community_links():
    return render_template('community_links.html')


#DD-05: Internal Forum Experiment
@bp.route('/community/test-forum')
def test_forum():

    beitraege = db.session.execute(
        db.select(Beitrag).order_by(Beitrag.erstellt_am.desc())
    ).scalars().all()

    kategorien = db.session.execute(
        db.select(Kategorie)
    ).scalars().all()

    return render_template(
        'test_forum.html',
        beitraege=beitraege,
        kategorien=kategorien
    )
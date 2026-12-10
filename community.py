# Sophia
from flask import Blueprint, render_template, request, redirect, url_for
from db import db, Beitrag, Kategorie, Antwort, Benutzer, Chatnachricht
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
@bp.route('/community/test-forum', methods=['GET', 'POST'])
def test_forum():

    #Neuen Beitrag erstellen
    if request.method == 'POST':
        beitrag = Beitrag(
            text=request.form['text'],
            kategorie_id=int(request.form['kategorie_id']),
            benutzer_id=int(request.form['benutzer_id'])
        )

        db.session.add(beitrag)
        db.session.commit()

        return redirect(url_for('community.test_forum'))

    #Beiträge abrufen
    beitraege = db.session.execute(
        db.select(Beitrag).order_by(Beitrag.erstellt_am.desc())
    ).scalars().all()

    #Kategorien abrufen
    kategorien = db.session.execute(
        db.select(Kategorie)
    ).scalars().all()

    #Benutzer abrufen
    benutzer = db.session.execute(
        db.select(Benutzer)
    ).scalars().all()

    return render_template(
        'test_forum.html',
        beitraege=beitraege,
        kategorien=kategorien,
        benutzer=benutzer
    )


#DD-05: Antwort erstellen
@bp.route('/community/test-forum/antwort/<int:beitrag_id>', methods=['POST'])
def test_antwort(beitrag_id):

    antwort = Antwort(
        text=request.form['text'],
        beitrag_id=beitrag_id,
        benutzer_id=int(request.form['benutzer_id'])
    )

    db.session.add(antwort)
    db.session.commit()

    return redirect(url_for('community.test_forum'))
#DD-05: Real-time Chat Experiment
@bp.route('/community/test-chat', methods=['GET', 'POST'])
def test_chat():

    #Neue Nachricht erstellen
    if request.method == 'POST':
        nachricht = Chatnachricht(
            text=request.form['text'],
            benutzer_id=int(request.form['benutzer_id'])
        )

        db.session.add(nachricht)
        db.session.commit()

        return redirect(url_for('community.test_chat'))

    #Nachrichten chronologisch abrufen
    nachrichten = db.session.execute(
        db.select(Chatnachricht).order_by(Chatnachricht.erstellt_am)
    ).scalars().all()

    #Benutzer abrufen
    benutzer = db.session.execute(
        db.select(Benutzer)
    ).scalars().all()

    return render_template(
        'test_chat.html',
        nachrichten=nachrichten,
        benutzer=benutzer
    )
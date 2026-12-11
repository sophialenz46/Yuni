# Sophia
from flask import Blueprint, render_template, redirect, url_for, flash, request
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
    # Ausgewählte Kategorie abrufen
    kategorie_id = request.args.get('kategorie', type=int)

    # Gruppen nach Kategorie filtern
    if kategorie_id is not None:
        gruppen = db.session.scalars(
            db.select(GruppenLink).filter_by(kategorie_id=kategorie_id)
        ).all()
    else:
        gruppen = db.session.scalars(
            db.select(GruppenLink)
        ).all()

    # Gruppen nach Suchbegriff filtern
    suchbegriff = request.args.get('q', '').strip()

    if suchbegriff:
        gruppen = [
            gruppe for gruppe in gruppen
            if suchbegriff.lower() in gruppe.name.lower()
        ]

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
        form=form,
        kategorie_id=kategorie_id,
        suchbegriff=suchbegriff
    )

# WhatsApp-Gruppe teilen
@bp.route('/community/gruppen/teilen', methods=['GET', 'POST'])
@login_required
def gruppe_teilen():
    kategorien = db.session.scalars(
        db.select(Kategorie)
    ).all()

    form = GruppenTeilenForm()
    form.kategorie.choices = [
        (kategorie.id, kategorie.name)
        for kategorie in kategorien
    ]

    if request.method == 'POST' and form.validate():

        # Prüfen, ob der Gruppenlink bereits vorhanden ist
        vorhandene_gruppe = db.session.execute(
            db.select(GruppenLink).filter_by(link=form.gruppenlink.data)
        ).scalar()

        if vorhandene_gruppe is not None:
            flash('Dieser WhatsApp-Gruppenlink wurde bereits geteilt.', 'warning')
            return redirect(url_for('community.community_links'))


        gruppe = GruppenLink(
            name=form.gruppenname.data,
            link=form.gruppenlink.data,
            kategorie_id=form.kategorie.data,
            benutzer_id=aktueller_benutzer().id
        )

        db.session.add(gruppe)
        db.session.commit()

        flash('Die Gruppe wurde erfolgreich geteilt.', 'success')
    elif request.method == 'POST':
        for fehler in form.gruppenlink.errors:
            flash(fehler, 'warning')

    return redirect(url_for('community.community_links'))
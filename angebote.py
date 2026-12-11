# Gizem
from flask import Blueprint, render_template, redirect, url_for, flash, request
from db import db, Angebot
from konto import login_required, aktueller_benutzer # login
import forms 
# Blueprint für meine Angebote erstellen
bp = Blueprint('angebote', __name__)


# Routen für die meine Angebote Seite

@bp.route('/angebote/<int:id>', methods=['POST'])
@login_required
def angebot(id):
    benutzer = aktueller_benutzer()
    form = forms.AngebotVerwaltenForm()
    angebot = db.session.get(Angebot, id)
    if angebot is None: 
        flash('Dieses Angebot gibt es nicht.', 'warning')
        return redirect(url_for('konto.profil'))

    if form.method.data == 'PATCH':
        if form.ausblenden.data:
            angebot.aktiv = False
            flash ('Dein Angebot wurde ausgeblendet.', 'success')
        elif form.einblenden.data:
            angebot.aktiv = True
            flash('Dein Angebot ist wieder sichtbar.', 'success')

        db.session.add(angebot)
        db.session.commit()
        return redirect(url_for('konto.profil'))
    elif form.method.data == 'DELETE':
        db.session.delete(angebot)
        db.session.commit()
        flash('Dein Angebot wurde gelöscht.', 'success')
        return redirect(url_for('konto.profil'), 303)
    else: 
        flash('Es ist nichts passiert.', 'info')
        return redirect(url_for('konto.profil'))
    


# Amine
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from werkzeug.security import check_password_hash
from db import db, Benutzer, Studiengang
from functools import wraps

# Blueprint für konto erstellen
bp = Blueprint('konto', __name__)


#Den angemeldeten Benutzer holen (oder None, wenn niemand angemeldet ist)
def aktueller_benutzer():
    benutzer_id = session.get('benutzer_id')
    if benutzer_id is None:
        return None
    else:
        return db.session.get(Benutzer, benutzer_id)


#Prüft, ob jemand angemeldet ist. Wenn nicht: weiter zur Anmeldeseite
def login_required(view):
    @wraps(view)
    def geschuetzte_view(*args, **kwargs):
        if aktueller_benutzer() is None:
            flash('Bitte melde dich an, um diese Seite zu sehen.', 'warning')
            return redirect(url_for('konto.anmelden'))
        else:
            return view(*args, **kwargs)
    return geschuetzte_view


#Routen für die Konto-Seiten
@bp.route('/')
def startseite():
    return render_template('startseite.html')

@bp.route('/willkommen')
@login_required
def willkommen():
    return render_template('willkommensseite.html', aktueller_benutzer=aktueller_benutzer())

@bp.route('/profil')
@login_required
def profil():
    return render_template('profil.html', aktueller_benutzer=aktueller_benutzer())


@bp.route('/einstellungen')
@login_required
def einstellungen():
    return render_template('einstellungen.html')


@bp.route('/registrieren')
def registrieren():
    #Alle Studiengänge für die Auswahlliste holen (alphabetisch sortiert)
    studiengaenge = db.session.execute(db.select(Studiengang).order_by(Studiengang.name)).scalars()
    return render_template('registrieren.html', studiengaenge=studiengaenge)


@bp.route('/anmelden', methods=['GET', 'POST'])
def anmelden():
    if request.method == 'GET':
        return render_template('anmelden.html')
    else:
        #Eingabe aus dem Formular abrufen
        email = request.form.get('email')
        passwort = request.form.get('passwort')

        #Benutzer mit dieser E-Mail-Adresse suchen
        benutzer = db.session.execute(db.select(Benutzer).filter_by(email=email)).scalar()


        #Gibt es den Benutzer und stimmt das Passwort?
        if benutzer is None or not check_password_hash(benutzer.passwort_hash, passwort):
            flash('E-Mail oder Passwort ist falsch.', 'warning')
            return redirect(url_for('konto.anmelden'))
        else:
            #Anmelden: Benutzer-ID in der Session speichern
            session['benutzer_id'] = benutzer.id
            return redirect(url_for('konto.willkommen'))


@bp.route('/abmelden')
def abmelden():
    #Abmelden: gespeicherte Benutzer-ID aus der Session löschen
    session.pop('benutzer_id', None)
    flash('Du wurdest abgemeldet.', 'success')
    return redirect(url_for('konto.startseite'))


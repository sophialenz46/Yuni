# Amine
from flask import Blueprint, render_template

# Blueprint für konto erstellen
bp = Blueprint('konto', __name__)

#Routen für die Konto-Seiten
@bp.route('/')
def startseite():
    return render_template('startseite.html')

@bp.route('/willkommen')
def willkommen():
    return render_template('willkommensseite.html')

@bp.route('/profil')
def profil():
    return render_template('profil.html')


@bp.route('/einstellungen')
def einstellungen():
    return render_template('einstellungen.html')


@bp.route('/registrieren')
def registrieren():
    return render_template('registrieren.html')


@bp.route('/anmelden')
def anmelden():
    return render_template('anmelden.html')

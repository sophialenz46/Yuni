from flask import Flask, render_template

app = Flask(__name__)

from db import db

@app.route('/')
def index():
    return render_template('Startseite.html')


@app.route('/willkommen')
def willkommen():
    return render_template('Willkommensseite.html')


@app.route('/registrieren')
def registrieren():
    return render_template('Registrieren.html')


@app.route('/anmelden')
def anmelden():
    return render_template('Anmelden.html')


@app.route('/guides')
def guides():
    return render_template('Studienguides.html')


@app.route('/guides/<int:id>')
def guide(id):
    return render_template('studienguide.html')


@app.route('/profile')
def profile():
    return render_template('Profil.html')


@app.route('/einstellungen')
def einstellungen():
    return render_template('Einstellungen.html')


@app.route('/community/forum')
def community_forum():
    return render_template('Community_forum.html')


@app.route('/community/links')
def community_links():
    return render_template('Community_links.html')


@app.route('/nachhilfe/anbieten')
def nachhilfe_anbieten():
    return render_template('Nachhilfe_anbieten.html')


@app.route('/nachhilfe/suchen')
def nachhilfe_suchen():
    return render_template('Nachhilfe_suchen.html')

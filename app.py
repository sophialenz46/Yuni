from flask import Flask, render_template

app = Flask(__name__)

from db import db

@app.route('/')
def startseite():
    return render_template('startseite.html')


@app.route('/willkommen')
def willkommen():
    return render_template('willkommensseite.html')


@app.route('/registrieren')
def registrieren():
    return render_template('registrieren.html')


@app.route('/anmelden')
def anmelden():
    return render_template('anmelden.html')


@app.route('/guides')
def guides():
    return render_template('studienguides.html')


@app.route('/guides/<int:id>')
def guide(id):
    return render_template('studienguide.html')


@app.route('/profil')
def profil():
    return render_template('profil.html')


@app.route('/einstellungen')
def einstellungen():
    return render_template('einstellungen.html')


@app.route('/community/forum')
def community_forum():
    return render_template('community_forum.html')


@app.route('/community/links')
def community_links():
    return render_template('community_links.html')


@app.route('/nachhilfe/anbieten')
def nachhilfe_anbieten():
    return render_template('nachhilfe_anbieten.html')


@app.route('/nachhilfe/suchen')
def nachhilfe_suchen():
    return render_template('nachhilfe_suchen.html')

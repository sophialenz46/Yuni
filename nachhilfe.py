# Seynabou
from konto import login_required, aktueller_benutzer # login
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_wtf import FlaskForm
from wtforms.fields import StringField, TextAreaField, DecimalField, SelectField, SubmitField
from wtforms.validators import InputRequired, Length, NumberRange
# Importiere die Datenbank und Angebot + Benutzer für Kontaktaufnahme
from db import db, Angebot, Benutzer


# Blueprint für nachhilfe erstellen
bp = Blueprint('nachhilfe', __name__)


# - Routen für die Nachhilfe-Seiten ----------------------------------
@bp.route('/nachhilfe/anbieten', methods=['GET', 'POST'])
@login_required
def nachhilfe_anbieten(): 
    benutzer = aktueller_benutzer()
    form = AngebotForm() # neues Formularobjekt erstellen
    if request.method == 'GET':
        return render_template('nachhilfe_anbieten.html', form=form, aktueller_benutzer=benutzer)
        # Formularobjekt an die HTML-Datei übergeben, damit die Felder angezeigt werden
    else:  # request.method == 'POST'
        # Formular wurde abgeschickt -> übermittelten Daten überprüfen
        if form.validate():
            angebot = Angebot( # neues Datenbankobjekt erstellen
                benutzer_id=benutzer.id,
                studiengang_id=benutzer.studiengang_id,
                titel=form.titel.data,
                beschreibung=form.beschreibung.data,
                lernformat=form.lernformat.data,
                preis=float(form.preis.data), 
                aktiv=True,
            )
            db.session.add(angebot)
            db.session.commit()
            flash('Dein Nachhilfeangebot wurde erstellt.', 'success')
            return redirect(url_for('nachhilfe.nachhilfe_suchen')) # Erfolg → Weiterleitung auf Suchseite
        else:
            # Seite neu anzeigen statt umleiten → Eingaben bleiben erhalten
            flash('Angebot nicht erstellt: Bitte prüfe deine Eingaben.', 'warning')
    return render_template('nachhilfe_anbieten.html', form=form, aktueller_benutzer=benutzer)


@bp.route('/nachhilfe/suchen')
@login_required
def nachhilfe_suchen():
    # Aktive Angebote zusammen mit der Person laden, die sie erstellt hat
    angebote = db.session.execute(
        db.select(Angebot, Benutzer)
        .join(Benutzer, Angebot.aktueller_benutzer_id == Benutzer.id)
        .where(Angebot.aktiv == True)
    ).all()
    return render_template('nachhilfe_suchen.html', angebote=angebote, aktueller_benutzer=aktueller_benutzer())


# ----- NACHHILFE ANBIETEN -----------------------------------------
# TODO: Testen; DD.03; Studiengang ausblenden

# Formular zum Anbieten
class AngebotForm(FlaskForm):
    titel = StringField(validators=[InputRequired(), Length(max=200)])
    beschreibung = TextAreaField(validators=[InputRequired(), Length(max=500)])
    lernformat = SelectField(choices=[('online', 'Online'), ('praesenz', 'In Präsenz'), ('both', 'Beide')], validators=[InputRequired()])
    preis = DecimalField(places=2, validators=[InputRequired(), NumberRange(min=5, max=50)])
    # TODO nach DD-03: modul_id = SelectField(coerce=int, choices=[], validate_choice=False)
    submit = SubmitField('Angebot erstellen')




# ----- ANGEBOTSKARTE ----------------------------------------------
# TODO: 
# - Initialen, Name, „HWR Berlin – Studiengang“ (Benutzer.hochschule + Studiengang.name),
#   Beschreibung, Tags/Kategorie, Preis, Lernformat

# ----- NACHHILFE SUCHEN -----------------------------
# TODO: 
# - Filterfunktion filter_angebote(params) bauen, die nur aktive Angebote lädt
#   → wird von Suche UND API benutzt
# - Lernformat- und Preis-Filter einbauen
# - Anzahl der Treffer anzeigen

# Später: API, Warten auf Login (Amine), DD03, DD04


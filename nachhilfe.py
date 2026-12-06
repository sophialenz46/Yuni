# Seynabou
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
def nachhilfe_anbieten():
    form = AngebotForm()
    if form.validate_on_submit():
        # TODO: Angebot in die Datenbank speichern
        pass
    return render_template('nachhilfe_anbieten.html', form=form)

@bp.route('/nachhilfe/suchen')
def nachhilfe_suchen():
    # Aktive Angebote zusammen mit der Person laden, die sie erstellt hat
    angebote = db.session.execute(
        db.select(Angebot, Benutzer)
        .join(Benutzer, Angebot.benutzer_id == Benutzer.id)
        .where(Angebot.aktiv == True)
    ).all()
    return render_template('nachhilfe_suchen.html', angebote=angebote)


# ----- NACHHILFE ANBIETEN -----------------------------------------
# TODO: 
# - Route /nachhilfe/anbieten auf methods=['GET', 'POST'] erweitern
# - Prüfen: Titel, Beschreibung, Lernformat, Preis ausgefüllt; Preis ist Zahl (Komma erlauben)
# - Fehlermeldung anzeigen, Eingaben bleiben erhalten (auf fehlerhafte Eingaben vorbereiten)
# - Speichern mit aktiv = True → Erfolgsmeldung

# Formular zum Anbieten
class AngebotForm(FlaskForm):
    titel = StringField(validators=[InputRequired(), Length(max=200)])
    beschreibung = TextAreaField(validators=[InputRequired(), Length(max=500)])
    lernformat = SelectField(choices=[('online', 'Online'), ('praesenz', 'In Präsenz'), ('both', 'Both')], validators=[InputRequired()])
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


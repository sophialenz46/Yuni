# Seynabou
from konto import login_required, aktueller_benutzer # login
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_wtf import FlaskForm
from wtforms.fields import StringField, TextAreaField, DecimalField, SelectField, SubmitField, BooleanField
from wtforms.validators import InputRequired, Length, NumberRange, Optional
# Importiere die Datenbank und Angebot + Benutzer für Kontaktaufnahme
from sqlalchemy import or_
from db import db, Angebot, Benutzer, Modul, Kategorie, Studiengang, Gesuch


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
                studiengang_id=None if form.studiengang_ausblenden.data else benutzer.studiengang_id,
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
    # Gefilterte Angebote laden; request.args enthält die Werte aus der Adresszeile
    angebote = filter_angebote(request.args)
    # Auswahllisten für die Filter
    kategorien = db.session.execute(db.select(Kategorie).order_by(Kategorie.name)).scalars().all()
    studiengaenge = db.session.execute(db.select(Studiengang).order_by(Studiengang.name)).scalars().all()
    module = db.session.execute(db.select(Modul).order_by(Modul.name)).scalars().all()
    return render_template('nachhilfe_suchen.html', angebote=angebote, anzahl=len(angebote),
                           kategorien=kategorien, studiengaenge=studiengaenge, module=module, aktueller_benutzer=aktueller_benutzer())



# ----- GESUCHE (Test DD-04: Option „Offers and requests“) ----------

@bp.route('/nachhilfe/gesuch/erstellen', methods=['GET', 'POST'])
@login_required
def gesuch_erstellen():
    benutzer = aktueller_benutzer()
    form = GesuchForm()  # neues Formularobjekt erstellen
    if request.method == 'GET':
        return render_template('gesuch_erstellen.html', form=form, aktueller_benutzer=benutzer)
    else:  # request.method == 'POST'
        if form.validate():
            gesuch = Gesuch(  # neues Datenbankobjekt erstellen
                benutzer_id=benutzer.id,
                studiengang_id=None if form.studiengang_ausblenden.data else benutzer.studiengang_id,
                titel=form.titel.data,
                beschreibung=form.beschreibung.data,
                lernformat=form.lernformat.data,
                # Höchstpreis ist freiwillig: leeres Feld → None
                max_preis=float(form.max_preis.data) if form.max_preis.data is not None else None,
                aktiv=True,
            )
            db.session.add(gesuch)
            db.session.commit()
            flash('Dein Gesuch wurde erstellt.', 'success')
            return redirect(url_for('nachhilfe.gesuche_finden'))  # Erfolg → Liste der Gesuche
        else:
            # Seite neu anzeigen statt umleiten → Eingaben bleiben erhalten
            flash('Gesuch nicht erstellt: Bitte prüfe deine Eingaben.', 'warning')
    return render_template('gesuch_erstellen.html', form=form, aktueller_benutzer=benutzer)


@bp.route('/nachhilfe/gesuche')
@login_required
def gesuche_finden():
    # Aktive Gesuche zusammen mit der Person laden, die sie erstellt hat; neueste zuerst
    gesuche = db.session.execute(
        db.select(Gesuch, Benutzer)
        .join(Benutzer, Gesuch.benutzer_id == Benutzer.id)
        .where(Gesuch.aktiv == True)
        .order_by(Gesuch.erstellt_am.desc())
    ).all()
    return render_template('gesuche_finden.html', gesuche=gesuche, anzahl=len(gesuche),
                           aktueller_benutzer=aktueller_benutzer())



# ----- NACHHILFE ANBIETEN -----------------------------------------

# Formular zum Anbieten
class AngebotForm(FlaskForm):
    titel = StringField(validators=[InputRequired(), Length(max=200)])
    beschreibung = TextAreaField(validators=[InputRequired(), Length(max=500)])
    lernformat = SelectField(choices=[('online', 'Online'), ('praesenz', 'In Präsenz'), ('both', 'Beide')], validators=[InputRequired()])
    preis = DecimalField(places=2, validators=[InputRequired(), NumberRange(min=5, max=50)])
    studiengang_ausblenden = BooleanField()
    submit = SubmitField('Angebot erstellen')


# Formular zum Erstellen eines Gesuchs (Test DD-04)
class GesuchForm(FlaskForm):
    titel = StringField(validators=[InputRequired(), Length(max=200)])
    beschreibung = TextAreaField(validators=[InputRequired(), Length(max=500)])
    lernformat = SelectField(choices=[('online', 'Online'), ('praesenz', 'In Präsenz'), ('both', 'Beide')],
                             validators=[InputRequired()])
    # Optional(): Feld darf leer bleiben; wenn ausgefüllt, muss es zwischen 5 und 50 liegen
    max_preis = DecimalField(places=2, validators=[Optional(), NumberRange(min=5, max=50)])
    studiengang_ausblenden = BooleanField()
    submit = SubmitField('Gesuch erstellen')



# ----- ANGEBOTSKARTE ----------------------------------------------
# TODO: 
# - Initialen, Name, „HWR Berlin – Studiengang“ (Benutzer.hochschule + Studiengang.name),
#   Beschreibung, Tags/Kategorie, Preis, Lernformat




# ----- NACHHILFE SUCHEN -----------------------------

def filter_angebote(params):
    abfrage = (
        db.select(Angebot, Benutzer)
        .join(Benutzer, Angebot.benutzer_id == Benutzer.id)
        .outerjoin(Modul, Angebot.modul_id == Modul.id)
        .where(Angebot.aktiv == True)
    )

    # Freitextsuche in Titel, Beschreibung und Modulname
    suchtext = params.get('q', '').strip()
    if suchtext:
        muster = f'%{suchtext}%'
        abfrage = abfrage.where(or_(
            Angebot.titel.ilike(muster),
            Angebot.beschreibung.ilike(muster),
            Modul.name.ilike(muster),
        ))

    # Kategorie, Studiengang, Modul: kommen als ID. type=int ergibt None,
    # wenn nichts oder etwas anderes als eine Zahl gewählt ist; dann wird nicht gefiltert.
    kategorie_id = params.get('Kategorie', type=int)
    if kategorie_id is not None:
        abfrage = abfrage.where(Angebot.kategorie_id == kategorie_id)

    studiengang_id = params.get('Studiengang', type=int)
    if studiengang_id is not None:
        abfrage = abfrage.where(Angebot.studiengang_id == studiengang_id)

    modul_id = params.get('Modul', type=int)
    if modul_id is not None:
        abfrage = abfrage.where(Angebot.modul_id == modul_id)


    # Lernformat
    lernformat = params.get('Lernformat', '')
    if lernformat in ('online', 'praesenz'):
        abfrage = abfrage.where(Angebot.lernformat.in_([lernformat, 'both']))

    # Preis: Höchstpreis pro Stunde
    max_preis = params.get('Preis', type=float)
    if max_preis is not None:
        abfrage = abfrage.where(Angebot.preis <= max_preis)

    # Angebotanzeige: Neueste Angebote zuerst
    abfrage = abfrage.order_by(Angebot.erstellt_am.desc())
    return db.session.execute(abfrage).all()





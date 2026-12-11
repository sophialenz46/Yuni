# Seynabou
from konto import login_required, aktueller_benutzer 
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_wtf import FlaskForm
from wtforms.fields import StringField, TextAreaField, DecimalField, SelectField, SubmitField, BooleanField
from wtforms.validators import InputRequired, Length, NumberRange
# Importiere die Datenbank und Angebot + Benutzer für Kontaktaufnahme
from sqlalchemy import or_
from db import db, Angebot, Benutzer, Modul, Fachbereich , Studiengang


# Blueprint für nachhilfe erstellen
bp = Blueprint('nachhilfe', __name__)


# - Routen für die Nachhilfe-Seiten ----------------------------------
@bp.route('/nachhilfe/anbieten', methods=['GET', 'POST'])
@login_required
def nachhilfe_anbieten(): 
    benutzer = aktueller_benutzer()
    form = AngebotForm() # neues Formularobjekt erstellen
    module = db.session.execute(db.select(Modul).order_by(Modul.name)).scalars().all()
    fachbereiche = db.session.execute(db.select(Fachbereich).order_by(Fachbereich.name)).scalars().all()
    form.modul.choices = [(0, 'Kein Modul')] + [(modul.id, modul.name) for modul in module]
    form.fachbereich.choices = [(0, 'Kein Fachbereich')] + [
        (fachbereich.id, fachbereich.name) for fachbereich in fachbereiche
    ]
    if request.method == 'GET':
        return render_template('nachhilfe_anbieten.html', form=form, aktueller_benutzer=benutzer)
        # Formularobjekt an die HTML-Datei übergeben, damit die Felder angezeigt werden
    else:  # request.method == 'POST'
        # Formular wurde abgeschickt -> übermittelten Daten überprüfen
        if form.validate():
            angebot = Angebot( # neues Datenbankobjekt erstellen
                benutzer_id=benutzer.id,
                studiengang_id=benutzer.studiengang_id,
                studiengang_anzeigen=not form.studiengang_ausblenden.data,  # Häkchen gesetzt → nicht anzeigen
                modul_id=form.modul.data or None,
                fachbereich_id=form.fachbereich.data or None,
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
    fachbereiche = db.session.execute(db.select(Fachbereich).order_by(Fachbereich.name)).scalars().all()
    studiengaenge = db.session.execute(db.select(Studiengang).order_by(Studiengang.name)).scalars().all()
    module = db.session.execute(db.select(Modul).order_by(Modul.name)).scalars().all()
    return render_template('nachhilfe_suchen.html', angebote=angebote, anzahl=len(angebote),
                           fachbereiche=fachbereiche, studiengaenge=studiengaenge, module=module, aktueller_benutzer=aktueller_benutzer())


# ----- NACHHILFE ANBIETEN -----------------------------------------

# Formular zum Anbieten
class AngebotForm(FlaskForm):
    titel = StringField(validators=[InputRequired(message='Bitte gib einen Titel ein.'),
        Length(max=200, message='Der Titel darf höchstens 200 Zeichen lang sein.'),
    ])
    beschreibung = TextAreaField(validators=[InputRequired(message='Bitte beschreibe dein Angebot.'),
        Length(max=500, message='Die Beschreibung darf höchstens 500 Zeichen lang sein.'),
    ])
    lernformat = SelectField(choices=[('online', 'Online'), ('praesenz', 'In Präsenz'), ('both', 'Beide')], validators=[InputRequired()])
    modul = SelectField(coerce=int, choices=[])    
    fachbereich = SelectField(coerce=int, choices=[]) 
    preis = DecimalField(places=2, validators=[InputRequired(message='Bitte gib einen Preis ein.'), 
                                               NumberRange(min=5, max=50, message='Der Preis muss zwischen 5 € und 50 € liegen.'),])
    studiengang_ausblenden = BooleanField()
    submit = SubmitField('Angebot erstellen')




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
    fachbereich_id = params.get('Fachbereich', type=int)
    if fachbereich_id is not None:
        abfrage = abfrage.where(Angebot.fachbereich_id == fachbereich_id)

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


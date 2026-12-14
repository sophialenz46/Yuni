from flask_wtf import FlaskForm
from wtforms import BooleanField, DecimalField, TextAreaField
from wtforms.fields import HiddenField, StringField, SelectField, SubmitField
from wtforms.validators import InputRequired, Length, NumberRange, Regexp


# Gizem
# Formular für das Verwalten eigener Angebote
class AngebotVerwaltenForm(FlaskForm):
    method = HiddenField()
    ausblenden = SubmitField('Ausblenden')
    einblenden = SubmitField('Einblenden')

# Gizem
# Formular für das Favorisieren von Angeboten, Beiträgen und Gruppenlinks
class FavoritForm(FlaskForm):
    submit = SubmitField('Submit')

# Sophia
# Formular zum Teilen von WhatsApp-Gruppen
class GruppenTeilenForm(FlaskForm):
    gruppenname = StringField(
        validators=[InputRequired()]
    )
    kategorie = SelectField(coerce=int, choices=[])

    gruppenlink = StringField(
        filters=[lambda x: x.strip() if x else x],
        validators=[
            InputRequired(),
            Regexp(
                r'^https://chat\.whatsapp\.com/[A-Za-z0-9]+/?(?:\?[^\s#]*)?$',
                message='Bitte gib einen gültigen WhatsApp-Einladungslink ein.'
            )
        ]
    )

# Formular zum Erstellen von Forum-Fragen
class FrageErstellenForm(FlaskForm):
    frage = StringField(validators=[InputRequired()])
    kategorie = SelectField(coerce=int, choices=[])
    absenden = SubmitField('Frage stellen')

# Formular zum Antworten auf Forum-Beiträge
class AntwortErstellenForm(FlaskForm):
    antwort = StringField(validators=[InputRequired()])
    absenden = SubmitField('Antworten')

# Formular zum Löschen eigener Community-Inhalte
class CommunityLoeschenForm(FlaskForm):
    loeschen = SubmitField('Löschen')

# Seynabou
# Formular zum Anbieten von Nachhilfe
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


# Amine
# Formular zum Registrieren eines neuen Kontos
class RegistrierenForm(FlaskForm):
    vorname = StringField(validators=[InputRequired()])
    nachname = StringField(validators=[InputRequired()])
    benutzername = StringField(validators=[InputRequired()])
    email = StringField(validators=[InputRequired()])
    # Studiengang-ID als Zahl, die Auswahlliste kommt im Template aus der Datenbank
    studiengang = SelectField(coerce=int, choices=[], validate_choice=False)
    passwort = StringField(validators=[InputRequired()])

# Formular zum Anmelden
class AnmeldenForm(FlaskForm):
    email = StringField(validators=[InputRequired()])
    passwort = StringField(validators=[InputRequired()])

# Formular zum Ändern des Namens auf der Einstellungsseite
class NameAendernForm(FlaskForm):
    vorname = StringField(validators=[InputRequired()])
    nachname = StringField(validators=[InputRequired()])

# Formular zum Ändern des Benutzernamens auf der Einstellungsseite
class BenutzernameAendernForm(FlaskForm):
    benutzername = StringField(validators=[InputRequired()])

# Formular zum Ändern des Passworts auf der Einstellungsseite
class PasswortAendernForm(FlaskForm):
    passwort_alt = StringField(validators=[InputRequired()])
    passwort_neu = StringField(validators=[InputRequired()])

# Formular zum Löschen des Kontos (Passwort zur Bestätigung)
class KontoLoeschenForm(FlaskForm):
    passwort_bestaetigung = StringField(validators=[InputRequired()])
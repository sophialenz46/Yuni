from flask_wtf import FlaskForm
from wtforms import BooleanField, DecimalField, TextAreaField
from wtforms.fields import HiddenField, StringField, SelectField, SubmitField
from wtforms.validators import InputRequired, Length, NumberRange, Regexp


# Gizem
#Formular
class AngebotVerwaltenForm(FlaskForm):
    method = HiddenField()
    ausblenden = SubmitField('Ausblenden')
    einblenden = SubmitField('Einblenden')



# Sophia
# Formular zum Teilen von WhatsApp-Gruppen
class GruppenTeilenForm(FlaskForm):
    gruppenname = StringField(validators=[InputRequired()])
    kategorie = SelectField(coerce=int, choices=[])
    
#Fehlermeldung bei inkorrekten Gruppenlinks
    gruppenlink = StringField(validators=[
        InputRequired(),
        Regexp(
            r'^https://chat\.whatsapp\.com/[A-Za-z0-9]+$',
            message='Bitte gib einen gültigen WhatsApp-Einladungslink ein.'
        )
    ])

# Formular zum Erstellen von Forum-Fragen
class FrageErstellenForm(FlaskForm):
    frage = StringField(validators=[InputRequired()])
    kategorie = SelectField(coerce=int, choices=[])
    absenden = SubmitField('Frage stellen')

# Formular zum Antworten auf Forum-Beiträge
class AntwortErstellenForm(FlaskForm):
    antwort = StringField(validators=[InputRequired()])
    absenden = SubmitField('Antworten')
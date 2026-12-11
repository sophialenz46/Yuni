from flask_wtf import FlaskForm
from wtforms.fields import HiddenField, StringField, SelectField, SubmitField
from wtforms.validators import InputRequired, Regexp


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
    gruppenlink = StringField(validators=[
        InputRequired(),
        Regexp(r'^https://chat\.whatsapp\.com/[A-Za-z0-9]+$')
    ])

#Fehlermeldung bei inkorrekten Gruppenlinks
    gruppenlink = StringField(validators=[
        InputRequired(),
        Regexp(
            r'^https://chat\.whatsapp\.com/[A-Za-z0-9]+$',
            message='Bitte gib einen gültigen WhatsApp-Einladungslink ein.'
        )
    ])
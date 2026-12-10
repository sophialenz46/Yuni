from flask_wtf import FlaskForm
from wtforms.fields import HiddenField, StringField, SelectField
from wtforms.validators import InputRequired


# Gizem
#Formular
class AngebotVerwaltenForm(FlaskForm):
    method = HiddenField()


# Sophia
# Formular zum Teilen von WhatsApp-Gruppen
class GruppenTeilenForm(FlaskForm):
    gruppenname = StringField(validators=[InputRequired()])
    kategorie = SelectField(coerce=int, choices=[])
    gruppenlink = StringField(validators=[InputRequired()])
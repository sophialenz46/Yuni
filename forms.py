from flask_wtf import FlaskForm
from wtforms.fields import HiddenField

# Gizem

#Formular
class AngebotVerwaltenForm(FlaskForm):
    method = HiddenField()

# Gizem
from flask import Blueprint, render_template, redirect, url_for, flash, request
from db import db, Angebot
from konto import login_required, aktueller_benutzer # login
from flask_wtf import FlaskForm
from wtforms.fields import HiddenField

# Blueprint für meine Angebote erstellen
bp = Blueprint('angebote', __name__)


# Routen für die meine Angebote Seite

@bp.route('/angebote/<int:id>', methods=['POST'])
@login_required
def angebot(id):
    benutzer = aktueller_benutzer()
    form = AngebotVerwaltenForm()
    angebot = db.session.get(Angebot, id)

# Formular 
class AngebotVerwaltenForm(FlaskForm):
    method = HiddenField()

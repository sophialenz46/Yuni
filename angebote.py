# Gizem
from flask import Blueprint, render_template, redirect, url_for, flash, request
from db import db, Angebot
from konto import login_required, aktueller_benutzer # login
from flask_wtf import FlaskForm
from wtforms.fields import HiddenField

# Blueprint für meine Angebote erstellen
bp = Blueprint('angebote', __name__)

# Gizem
from flask import Blueprint, render_template

# Blueprint für guides erstellen
bp = Blueprint('guides', __name__)

#Routen für die Guides-Seiten
@bp.route('/guides')
def guides():
    return render_template('studienguides.html')

@bp.route('/guides/<int:id>')
def guide(id):
    return render_template('studienguide.html')

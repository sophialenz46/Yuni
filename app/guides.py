from flask import Blueprint, render_template

# Blueprint für guides erstellen
guides_bp = Blueprint('guides', __name__)

@guides_bp.route('/guides')
def guides():
    return render_template('studienguides.html')
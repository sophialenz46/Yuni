# Sophia
from flask import Blueprint, render_template

# Blueprint für community erstellen
bp = Blueprint('community', __name__)

#Routen für die Community-Seiten
@bp.route('/community/forum')
def community_forum():
    return render_template('community_forum.html')


@bp.route('/community/links')
def community_links():
    return render_template('community_links.html')

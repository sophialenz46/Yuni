from flask import Blueprint, render_template

# Blueprint für community erstellen
community_bp = Blueprint('community', __name__)

@bp.route('/community/forum')
def community_forum():
    return render_template('community_forum.html')


@bp.route('/community/links')
def community_links():
    return render_template('community_links.html')
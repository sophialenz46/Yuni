from flask import Blueprint, render_template

bp = Blueprint('nachhilfe', __name__)


@bp.route('/nachhilfe/anbieten')
def nachhilfe_anbieten():
    return render_template('nachhilfe_anbieten.html')


@bp.route('/nachhilfe/suchen')
def nachhilfe_suchen():
    return render_template('nachhilfe_suchen.html')

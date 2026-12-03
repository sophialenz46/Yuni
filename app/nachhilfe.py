# Seynabou
from flask import Blueprint, render_template

# Blueprint für nachhilfe erstellen
bp = Blueprint('nachhilfe', __name__)

#Routen für die Nachhilfe-Seiten
@bp.route('/nachhilfe/anbieten')
def nachhilfe_anbieten():
    return render_template('nachhilfe_anbieten.html')


@bp.route('/nachhilfe/suchen')
def nachhilfe_suchen():
    return render_template('nachhilfe_suchen.html')


#temp.: Vorlage -------------------------------------------
#@app.route('/todos/', methods=['GET', 'POST'])
#def todos():
#    if request.method == 'GET':
#        pass  # Meaningful code to show all to-dos missing
#        return ''
#    else:  # request.method == 'POST'
#        pass  # Meaningful code to create to-do missing
#        return ''

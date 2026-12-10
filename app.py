from flask import Flask
from db import db, init, insert_sample

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret_key_just_for_dev_environment'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///yuni.sqlite'
db.init_app(app)
app.cli.add_command(init)

with app.app_context():
    db.create_all()

# Dateien importieren
import konto, nachhilfe, community, guides, angebote

# Blueprints registrieren
app.register_blueprint(konto.bp)
app.register_blueprint(nachhilfe.bp)
app.register_blueprint(community.bp)
app.register_blueprint(guides.bp)
app.register_blueprint(angebote.bp)


#Aufruf: /insert/sample
@app.route('/insert/sample')
def run_insert_sample():
    insert_sample()
    return 'Database flushed and populated with some sample data.'

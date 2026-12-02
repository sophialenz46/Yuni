from flask import Flask, render_template
from .db import db, init

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///yuni.sqlite'
db.init_app(app)
app.cli.add_command(init)

with app.app_context():
    db.create_all()

#@app.route('/')
#def startseite():
 #   return render_template('startseite.html')















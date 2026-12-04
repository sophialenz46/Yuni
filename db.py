import click
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import orm
from datetime import datetime
from flask.cli import with_appcontext


db = SQLAlchemy()

#Tabelle Beitrag 
class Beitrag(db.Model):
    id = db.Column(db.Integer, primary_key =True)
    kategorie_id = db.Column(db.Integer, db.ForeignKey('kategorie.id'),nullable=False)
    text = db.Column(db.Text, nullable=False)
    erstellt_am = db.Column(db.DateTime, default=datetime.now, nullable=False)
    benutzer_id = db.Column(db.Integer, db.ForeignKey('benutzer.id'), nullable=False)

#Tabelle Antwort  
class Antwort(db.Model):
     id = db.Column(db.Integer, primary_key=True)
     text = db.Column(db.Text, nullable=False)
     erstellt_am = db.Column(db.DateTime, default=datetime.now, nullable=False)
     beitrag_id = db.Column(db.Integer, db.ForeignKey('beitrag.id'), nullable=False)
     benutzer_id = db.Column(db.Integer, db.ForeignKey('benutzer.id'), nullable=False)

#Tabelle GruppenLink
class GruppenLink(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    link = db.Column(db.String(200), nullable=False, unique=True)
    kategorie_id = db.Column(db.Integer, db.ForeignKey('kategorie.id'), nullable=False)
    benutzer_id = db.Column(db.Integer, db.ForeignKey('benutzer.id'), nullable=False)

#Tabelle Kategorie
class Kategorie(db.Model):
 id = db.Column(db.Integer, primary_key=True)
 name = db.Column(db.String(200), nullable=False, unique=True)


#Tabelle Studiengang
class Studiengang(db.Model):
    id = db.Column(db.Integer, primary_key=True, index=True)
    name = db.Column(db.String(200), nullable=False, unique=True)


#Tabelle Modul
class Modul(db.Model): 
    id = db.Column(db.Integer, primary_key=True, index=True)
    name = db.Column(db.String(200), nullable=False)


#Tabelle Benutzer    
class Benutzer(db.Model):
    id = db.Column(db.Integer, primary_key=True, index=True)
    benutzername = db.Column(db.String(200), nullable=False, unique=True)
    vorname = db.Column(db.String(200), nullable=False)
    nachname = db.Column(db.String(200), nullable=False)
    email = db.Column(db.String(200), nullable=False, unique=True)
    passwort_hash = db.Column(db.String(200), nullable=False) 
    hochschule = db.Column(db.String(200), nullable=False, default='HWR Berlin')
    studiengang_id = db.Column(db.Integer, db.ForeignKey('studiengang.id'), nullable=False) 
    erstellt_am = db.Column(db.DateTime, nullable=False, default=datetime.now)   


#Tabelle Angebot   
class Angebot(db.Model):
    id = db.Column(db.Integer, primary_key=True, index=True)
    benutzer_id = db.Column(db.Integer, db.ForeignKey('benutzer.id'), nullable=False)
    titel = db.Column(db.String(200), nullable=False)
    beschreibung = db.Column(db.String(500), nullable=False)
    lernformat = db.Column(db.String(10), nullable=False)
    preis = db.Column(db.Float, nullable=False)
    aktiv = db.Column(db.Boolean, nullable=False, default=True)
    
    # Nullable=True, da Angaben freiwillig:
    modul_id = db.Column(db.Integer, db.ForeignKey('modul.id'), nullable=True)
    studiengang_id = db.Column(db.Integer, db.ForeignKey('studiengang.id'), nullable=True)
    kategorie_id = db.Column(db.Integer, db.ForeignKey('kategorie.id'), nullable=True)

    erstellt_am = db.Column(db.DateTime, nullable=False, default=datetime.now)            

#Tabelle GuideAbschnitt in den Guides
class GuideAbschnitt(db.Model):
    id = db.Column(db.Integer, primary_key=True, index=True)
    guide_id = db.Column(db.Integer, db.ForeignKey('guide.id'), nullable=False)
    titel = db.Column(db.String, nullable=False)
    text = db.Column(db.String, nullable=False)
    
#Tabelle Guide
class Guide(db.Model):
    id = db.Column(db.Integer, primary_key=True, index=True)
    phase = db.Column(db.String, nullable=False)
    titel = db.Column(db.String, nullable=False, unique=True)
    beschreibung = db.Column(db.String, nullable=False)
    text = db.Column(db.String, nullable=False)
    pdf_datei = db.Column(db.String, nullable=False)
    GuideAbschnitt = db.relationship(GuideAbschnitt, backref='guide')  


#Tabelle Favoriten - Benutzer und Gruppenlinks
Benutzer_gruppenLink = db.Table(
    'benutzer_gruppen_link',
    db.Column('benutzer_id', db.Integer, db.ForeignKey('benutzer.id'), primary_key=True),
    db.Column('gruppen_link_id', db.Integer, db.ForeignKey('gruppen_link.id'), primary_key=True)
)

#Tabelle Favoriten - Benutzer und Nachhilfeangebote 
Benutzer_angebot = db.Table(
    'benutzer_angebot',
    db.Column('benutzer_id', db.Integer, db.ForeignKey('benutzer.id'), primary_key=True),
    db.Column('angebot_id', db.Integer, db.ForeignKey('angebot.id'), primary_key=True)
)

#Tabelle Favoriten - Benutzer und Beiträge
Benutzer_beitrag = db.Table(
    'benutzer_beitrag',
    db.Column('benutzer_id', db.Integer, db.ForeignKey('benutzer.id'), primary_key=True),
    db.Column('beitrag_id', db.Integer, db.ForeignKey('beitrag.id'), primary_key=True)
)

@click.command('init-db')
@with_appcontext
def init():
    db.drop_all()
    db.create_all()
    click.echo('Database has been initialized.')

    # Testdaten einfügen
    insert_sample()

    # Testdaten für DD-02 (nach Vorlage insert_sample aus fswd-app)
def insert_sample():
    # Vorhandene Daten in diesen Tabellen löschen (Reihenfolge wegen der Fremdschlüssel)
    db.session.execute(db.delete(Benutzer_angebot))
    db.session.execute(db.delete(Angebot))
    db.session.execute(db.delete(Benutzer))
    db.session.execute(db.delete(Studiengang))

    # Studiengang anlegen
    wi = Studiengang(name='WI')
    db.session.add(wi)
    db.session.flush()  # damit wi eine id bekommt

    # Test-Benutzer anlegen
    tutorin = Benutzer(benutzername='anna.tutor', vorname='Anna', nachname='Tutor',
                       email='anna.tutor@stud.hwr-berlin.de',
                       passwort_hash='nur-zum-testen', studiengang_id=wi.id)
    student = Benutzer(benutzername='ben.student', vorname='Ben', nachname='Student',
                       email='ben.student@stud.hwr-berlin.de',
                       passwort_hash='nur-zum-testen', studiengang_id=wi.id)
    db.session.add_all([tutorin, student])
    db.session.flush()  # damit tutorin eine id bekommt

    # Nachhilfeangebot von Anna anlegen
    angebot1 = Angebot(benutzer_id=tutorin.id, titel='Full-Stack Nachhilfe',
                       beschreibung='Ich helfe bei Full-Stack Entwicklung.',
                       lernformat='Online', preis=15.0)

    # Alles in die Datenbank schreiben
    db.session.add(angebot1)
    db.session.commit()

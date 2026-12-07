import click
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import orm
from datetime import datetime
from flask.cli import with_appcontext
from werkzeug.security import generate_password_hash


db = SQLAlchemy()

#Tabelle Beitrag 
class Beitrag(db.Model):
    id = db.Column(db.Integer, primary_key =True)
    kategorie_id = db.Column(db.Integer, db.ForeignKey('kategorie.id'),nullable=False)
    text = db.Column(db.Text, nullable=False)
    erstellt_am = db.Column(db.DateTime, default=datetime.now, nullable=False)
    benutzer_id = db.Column(db.Integer, db.ForeignKey('benutzer.id'), nullable=False)
   
    kategorie = db.relationship('Kategorie', back_populates='beitraege')
    benutzer = db.relationship('Benutzer', back_populates='beitraege')
    antworten = db.relationship('Antwort', back_populates='beitrag')
    favoriten_benutzer = db.relationship('Benutzer', secondary='benutzer_beitrag', back_populates='favoriten_beitraege')


#Tabelle Antwort  
class Antwort(db.Model):
     id = db.Column(db.Integer, primary_key=True)
     text = db.Column(db.Text, nullable=False)
     erstellt_am = db.Column(db.DateTime, default=datetime.now, nullable=False)
     beitrag_id = db.Column(db.Integer, db.ForeignKey('beitrag.id'), nullable=False)
     benutzer_id = db.Column(db.Integer, db.ForeignKey('benutzer.id'), nullable=False)
    
     beitrag = db.relationship('Beitrag', back_populates='antworten')
     benutzer = db.relationship('Benutzer', back_populates='antworten')


#Tabelle GruppenLink
class GruppenLink(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    link = db.Column(db.String(200), nullable=False, unique=True)
    kategorie_id = db.Column(db.Integer, db.ForeignKey('kategorie.id'), nullable=False)
    benutzer_id = db.Column(db.Integer, db.ForeignKey('benutzer.id'), nullable=False)
   
    kategorie = db.relationship('Kategorie', back_populates='gruppen_links')
    benutzer = db.relationship('Benutzer', back_populates='gruppen_links')
    favoriten_benutzer = db.relationship('Benutzer', secondary='benutzer_gruppen_link', back_populates='favoriten_gruppen_links')


#Tabelle Kategorie
class Kategorie(db.Model):
 id = db.Column(db.Integer, primary_key=True)
 name = db.Column(db.String(200), nullable=False, unique=True)
 
 beitraege = db.relationship('Beitrag', back_populates='kategorie')
 gruppen_links = db.relationship('GruppenLink', back_populates='kategorie')
 angebote = db.relationship('Angebot', back_populates='kategorie')


#Tabelle Studiengang
class Studiengang(db.Model):
    id = db.Column(db.Integer, primary_key=True, index=True)
    name = db.Column(db.String(200), nullable=False, unique=True)
    
    benutzer = db.relationship('Benutzer', back_populates='studiengang')
    angebote = db.relationship('Angebot', back_populates='studiengang')


#Tabelle Modul
class Modul(db.Model): 
    id = db.Column(db.Integer, primary_key=True, index=True)
    name = db.Column(db.String(200), nullable=False)
    
    angebote = db.relationship('Angebot', back_populates='modul')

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
    
    studiengang = db.relationship('Studiengang', back_populates='benutzer')
    angebote = db.relationship('Angebot', back_populates='benutzer')
    beitraege = db.relationship('Beitrag', back_populates='benutzer') 
    antworten = db.relationship('Antwort', back_populates='benutzer')
    gruppen_links= db.relationship('GruppenLink', back_populates='benutzer')
    favoriten_gruppen_links = db.relationship('GruppenLink', secondary='benutzer_gruppen_link', back_populates='favoriten_benutzer')
    favoriten_angebote = db.relationship('Angebot', secondary='benutzer_angebot', back_populates='favoriten_benutzer')
    favoriten_beitraege = db.relationship('Beitrag', secondary='benutzer_beitrag', back_populates='favoriten_benutzer')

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

    benutzer = db.relationship('Benutzer', back_populates='angebote')
    modul = db.relationship('Modul', back_populates='angebote')
    studiengang = db.relationship('Studiengang', back_populates='angebote')
    kategorie = db.relationship('Kategorie', back_populates='angebote')
    favoriten_benutzer = db.relationship('Benutzer', secondary='benutzer_angebot', back_populates='favoriten_angebote')


#Tabelle GuideAbschnitt in den Guides
class GuideAbschnitt(db.Model):
    id = db.Column(db.Integer, primary_key=True, index=True)
    guide_id = db.Column(db.Integer, db.ForeignKey('guide.id'), nullable=False)
    titel = db.Column(db.String, nullable=False)
    
    guide = db.relationship('Guide', back_populates='abschnitte')
    punkte = db.relationship('GuidePunkt', back_populates='abschnitt')

#Tabelle GuidePunkt in den Guides für Stichpunkte
class GuidePunkt(db.Model):
    id = db.Column(db.Integer, primary_key=True, index=True)
    guide_abschnitt_id = db.Column(db.Integer, db.ForeignKey('guide_abschnitt.id'), nullable=False)
    text = db.Column(db.String, nullable=False)

    abschnitt = db.relationship('GuideAbschnitt', back_populates='punkte')

#Tabelle Guide
class Guide(db.Model):
    id = db.Column(db.Integer, primary_key=True, index=True)
    phase = db.Column(db.String, nullable=False)
    titel = db.Column(db.String, nullable=False, unique=True)
    beschreibung = db.Column(db.String, nullable=False)
    text = db.Column(db.String, nullable=False)
    pdf_datei = db.Column(db.String, nullable=False)
    
    abschnitte = db.relationship('GuideAbschnitt', back_populates='guide')


#Tabelle Favoriten - Benutzer und Gruppenlinks
benutzer_gruppenLink = db.Table(
    'benutzer_gruppen_link',
    db.Column('benutzer_id', db.Integer, db.ForeignKey('benutzer.id'), primary_key=True),
    db.Column('gruppen_link_id', db.Integer, db.ForeignKey('gruppen_link.id'), primary_key=True)
)

#Tabelle Favoriten - Benutzer und Nachhilfeangebote 
benutzer_angebot = db.Table(
    'benutzer_angebot',
    db.Column('benutzer_id', db.Integer, db.ForeignKey('benutzer.id'), primary_key=True),
    db.Column('angebot_id', db.Integer, db.ForeignKey('angebot.id'), primary_key=True)
)

#Tabelle Favoriten - Benutzer und Beiträge
benutzer_beitrag = db.Table(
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


# Data Integration – Regeln für Beispieldaten
#
# 1. Jedes Teammitglied ergänzt die Beispieldaten für sein Feature.
# 2. Beim Löschen zuerst abhängige Tabellen und Verbindungstabellen löschen.
# 3. Foreign-Key-Abhängigkeiten beim Einfügen berücksichtigen.
# 4. Gemeinsame Demo-Benutzer, Studiengänge und Module verwenden.
# 5. Foreign-Key-IDs nicht fest eintragen, sondern dynamisch referenzieren.
# 6. Pflichtfelder (nullable=False) und Constraints (unique=True) beachten.
# 7. Beispieldaten mit db.session.add_all() hinzufügen.
# 8. Alle Änderungen am Ende mit db.session.commit() speichern.
# 9. Änderungen am Datenmodell vorher gemeinsam absprechen.
# 10. insert_sample() nur für lokale Testdaten verwenden, da bestehende Daten gelöscht werden.



#Beispieldaten für die Tabellen
def insert_sample(db.session):
    # Löschen aller vorhandenen Angebote
    db.session.execute(db.delete(Angebot))

    #Amine - Benutzer, Module, Studiengänge löschen
    db.session.execute(db.delete(Benutzer))
    db.session.execute(db.delete(Modul))
    db.session.execute(db.delete(Studiengang))


    #Amine: Studiengänge, Module, Demo-Benutzer Beispieldaten
    studiengang1 = Studiengang(name='Wirtschaftsinformatik')
    studiengang2 = Studiengang(name='Betriebswirtschaftslehre')
    studiengang3 = Studiengang(name='Wirtschaftsrecht')


    modul1 = Modul(name='Datenbanken')
    modul2 = Modul(name='Programmierung')
    modul3 = Modul(name='Statistik')
    modul4 = Modul(name='Rechnungswesen')


    #Demo-Benutzer zum Testen (E-Mail: demo@stud.hwr-berlin.de | Passwort:demo1234)
    benutzer1 = Benutzer(
        benutzername='demo',
        vorname='Max',
        nachname='Mustermann',
        email='demo@stud.hwr-berlin.de',
        passwort_hash=generate_password_hash('demo1234'),
        studiengang=studiengang1
    )

    # Test DD-02 Teams: Tutor und Angebot zum Testen des Teams-Links
    tutor1 = Benutzer(
        benutzername='tutor',
        vorname='Maxine',
        nachname='Musterline',
        email='tutor@stud.hwr-berlin.de',
        passwort_hash=generate_password_hash('tutor1234'),
        studiengang=studiengang1
    )
    angebot1 = Angebot(
        titel='Nachhilfe in Full-Stack Webentwicklung',
        beschreibung='Hilfe bei der Entwicklung von Webanwendungen.',
        lernformat='online',
        preis=35,
        benutzer=tutor1,
        modul=modul1
    )

    db.session.add_all([studiengang1, studiengang2, studiengang3,
                        modul1, modul2, modul3, modul4,
                        benutzer1, tutor1, angebot1])
    db.session.commit()


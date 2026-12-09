from db import db, Studiengang, Modul, Benutzer
from werkzeug.security import generate_password_hash
from db import Kategorie, Beitrag, Antwort, GruppenLink, Angebot 

#Beispieldaten für die Tabellen

#Amine: Studiengänge, Module, Demo-Benutzer Beispieldaten
def insert_base_data():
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
        passwort_hash=generate_password_hash('demo1234')
        )
    
    #Demo-Benutzer dem Studiengang zuordnen
    studiengang1.benutzer.append(benutzer1)

    db.session.add_all([studiengang1, studiengang2, studiengang3,
                            modul1, modul2, modul3, modul4,
                            benutzer1])      

#Sophia: Beispieldaten für Kategorien, Beiträge, Antworten und Gruppenlinks
def insert_community():

 # Gemeinsamen Demo-Benutzer abrufen
    benutzer1 = db.session.execute(
        db.select(Benutzer).filter_by(benutzername='demo')
    ).scalars().one()

 # Kategorien
    kategorie1 = Kategorie(name='Studium')
    kategorie2 = Kategorie(name='Prüfungen')
    kategorie3 = Kategorie(name='Organisation')


 # Fragenforum
    beitrag1 = Beitrag(
        text='Wie melde ich mich für Prüfungen an?',
        kategorie=kategorie2,
        benutzer=benutzer1
    )

    beitrag2 = Beitrag(
        text='Wo finde ich meinen Stundenplan?',
        kategorie=kategorie3,
        benutzer=benutzer1
    )

  # Antworten
    antwort1 = Antwort(
        text='Die Prüfungsanmeldung erfolgt über das Hochschulportal.',
        beitrag=beitrag1,
        benutzer=benutzer1
    )

    # WhatsApp-Gruppenlinks
    gruppenLink1 = GruppenLink(
    link='https://chat.whatsapp.com/KCET4XurBas4MDSX8wrISl',
    kategorie=kategorie1,
    benutzer=benutzer1
    )


    db.session.add_all([kategorie1, kategorie2, kategorie3,
                        beitrag1, beitrag2, antwort1,
                        gruppenLink1])




















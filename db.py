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
def insert_sample():


    #Amine - Benutzer, Module, Studiengänge löschen
    db.session.execute(db.delete(Benutzer))
    db.session.execute(db.delete(Modul))
    db.session.execute(db.delete(Studiengang))

    #Gizem - Guides, Abschnitte, Guidepunkte löschen
    db.session.execute(db.delete(GuidePunkt))
    db.session.execute(db.delete(GuideAbschnitt))
    db.session.execute(db.delete(Guide))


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
        passwort_hash=generate_password_hash('demo1234')
        )
    #Demo-Benutzer dem Studiengang zuordnen
    studiengang1.benutzer.append(benutzer1)


    
    #Gizem: Guides, Guide Abschnitte und Guide Stichpunkte
    #Guides
    guide1 = Guide(phase='Studienstart', titel='Ersti-Guide', beschreibung='Stundenplan, Campus, Prüfungsanmeldung und erste Kontakte.', text='Der Studienstart bringt viel Neues mit sich: Gerade als Ersti ist man häufig aufgeregt und hat Schwierigkeiten, sich in der zunächst ungewohnten Umgebung zurechtzufinden. Anders als im Abitur spielt im Studium die Selbstständigkeit eine sehr große Rolle. Jeder wirkt bereits so erfahren, dass man sich fragt, wo man überhaupt anfangen soll. Gleichzeitig traut man sich zu Beginn oft nicht, direkt nach Hilfe zu fragen. Dieser Guide zeigt dir, was in den ersten Wochen besonders wichtig ist und gibt dir Tipps, Tricks und Insider für deinen Studienstart.', pdf_datei='pdf/ersti_guide.pdf')
    guide2 = Guide(phase='Studienalltag', titel='Module & Prüfungen', beschreibung='Prüfungsvorbereitung, Lernplanung und wichtige Fristen.', text='Nach den ersten Wochen beginnt der typische Uni-Alltag: mehrere Module gleichzeitig, Klausuren, Präsentationen, Projekte und Hausarbeiten. Viele unterschätzen, wie schnell das Semester vergeht und wie viel tatsächlich in dieser Zeit ansteht. Die HWR zeichnet sich besonders durch ihren praxisnahen Studienalltag aus. Dazu gehören neben regulären Klausuren viele Präsentationen und Projekte. Es gibt nicht nur eine Klausurphase, in der lediglich Klausuren geschrieben werden. Häufig musst du parallel verschiedene Projekte koordinieren und nebenbei noch eine Hausarbeit fertigstellen. Dieser Guide zeigt dir, wie du den Überblick behältst und gut durch die Prüfungsphase kommst.', pdf_datei='pdf/module_pruefungen_guide.pdf')
    guide3 = Guide(phase='Praxisphase', titel='Praktikum', beschreibung='Bewerbung, Praktikumsstellen und hilfreiche Erfahrungen.', text='Viele Studiengänge der HWR Berlin beinhalten ein Praxissemester, in dem du ein Pflichtpraktikum absolvieren musst. So ein Pflichtpraktikum ist für die meisten Studierenden der erste echte Einblick in die Arbeitswelt und in den eigenen Fachbereich. Gleichzeitig ist die Suche nach einem Pflichtpraktikum oft mit zahlreichen Bewerbungen, Bewerbungsgesprächen und vor allem mit strengen Fristen, Formularen und Bürokratie verbunden. Dieser Guide zeigt dir, wo du am besten Stellen findest, was du einreichen musst und worauf du achten solltest.', pdf_datei='pdf/praktikum_guide.pdf')
    guide4 = Guide(phase='Studienabschluss', titel='Bachelor- & Masterarbeit', beschreibung='Themenfindung, Betreuung, Anmeldung und Studienabschluss.', text='Die Abschlussarbeit ist das größte Projekt in deinem gesamten Studienverlauf. Du arbeitest mehrere Wochen oder sogar Monate eigenständig an einem wissenschaftlichen Thema. Dabei musst du Fristen einhalten, Formalien beachten und viel Selbstdisziplin mitbringen. Dieser Guide zeigt dir, wie du ein Thema und eine Betreuung findest, worauf du bei der Anmeldung achten solltest und vor allem wo du Unterstützung findest.', pdf_datei='pdf/bachelor_masterarbeit_guide.pdf')

    #Guide-Abschnitte
    #Abschnitte Ersti-Guide
    abschnitt1 = GuideAbschnitt(titel='1. Stundenplan erstellen')
    abschnitt2 = GuideAbschnitt(titel='2. Campus kennenlernen')
    abschnitt3 = GuideAbschnitt(titel='3. Prüfungsanmeldung')
    abschnitt4 = GuideAbschnitt(titel='4. Kontakte knüpfen')

    #Abschnitte Module & Prüfungen-Guide
    abschnitt5 = GuideAbschnitt(titel='1. Lernplanung im Semester')
    abschnitt6 = GuideAbschnitt(titel='2. Prüfungsformen und Vorbereitung')
    abschnitt7 = GuideAbschnitt(titel='3. Fristen und Prüfungszeiträume')
    abschnitt8 = GuideAbschnitt(titel='4. Hilfsangebote und Tools')

    #Abschnitte Praktikum-Guide
    abschnitt9 = GuideAbschnitt(titel='1. Praktikumsstelle finden')
    abschnitt10 = GuideAbschnitt(titel='2. Bewerbung')
    abschnitt11 = GuideAbschnitt(titel='3. Anmeldung und Formalitäten')
    abschnitt12 = GuideAbschnitt(titel='4. Während des Praktikums und Praktikum im Ausland')

    #Abschnitte Bachelor- & Masterarbeit-Guide
    abschnitt13 = GuideAbschnitt(titel='1. Thema und Betreuung finden')
    abschnitt14 = GuideAbschnitt(titel='2. Anmeldung und Bearbeitungszeit')
    abschnitt15 = GuideAbschnitt(titel='3. Schreiben und Unterstützung')
    abschnitt16 = GuideAbschnitt(titel='4. Abgabe und Studienabschluss')

    #Guide-Punkte
    punkt1 = GuidePunkt(text='das erste Mal den Stundenplan zu erstellen kann dir auf den ersten Blick sehr kompliziert vorkommen, aber es wird von Semester zu Semester einfacher – und am besten erkundigst du dich in den WhatsApp-Gruppen oder in unserem Community-Forum nach Tipps und Empfehlungen bei der Modul- und Dozentenauswahl.')
    punkt2 = GuidePunkt(text='Es herrschen strenge Fristen für die Kurswahl – bei einer Überschreitung der Frist kann es sein, dass du NICHT nachträglich in Module reinkommst, also verlasse dich nicht auf die Kulanz des Studienbüros.')
    punkt3 = GuidePunkt(text='Wie du deine Kurse am besten wählst: einen Blick auf den Musterstudienplan deines Studiengangs werfen und alle Kurse des jeweiligen Semesters wählen.')
    punkt4 = GuidePunkt(text='Schiebe keine Kurse auf: Anders als an vielen anderen Hochschulen gibt es an der HWR Berlin häufig strenge Voraussetzungen für die Belegung bestimmter Module (siehe Vorlesungsverzeichnis der HWR). Wenn du Module absichtlich auf ein späteres Semester verschiebst, kann es passieren, dass du andere Module, die diese voraussetzen, nicht belegen darfst. Das kann im schlimmsten Fall zur Verlängerung deiner Studienzeit führen!')
    punkt5 = GuidePunkt(text='Verpasse nicht die ersten Einführungsveranstaltungen, denn dort bilden sich die ersten Gruppen und es ist essenziell, schon früh Lerngruppen zu finden – im Fachbereich Wirtschaftswissenschaften gibt es einen Orientierungstag mit Infos zu Studiengang, Bibliothek, International Oﬃce, abgerundet von einer Campus-Tour.')
    punkt6 = GuidePunkt(text='WLAN-Falle bei eduroam: beim eduroam-WLAN musst du deinen HWR-Account mit der Endung „@hwr-berlin.de“ angeben – häufigster Anfängerfehler: nur der Benutzername ohne Endung oder mit „@stud.hwr-berlin.de“.')
    punkt7 = GuidePunkt(text='Bezahlung in der Mensa: Anders als auf dem Campus Lichtenberg, ist auf dem Campus Schöneberg keine Barzahlung möglich, sondern ausschließlich mit Mensa-Card.')
    punkt8 = GuidePunkt(text='Abgesehen von der Bibliothek stehen viele Gruppenräume zum Lernen zur Verfügung und es ist keine Anmeldung dafür erforderlich (1. und 2. Etage im A-Gebäude auf dem Campus Schöneberg).')
    punkt9 = GuidePunkt(text='Keine unnötige Zahlung für Tools: Microsoft 365 und Citavi stehen dir über deine HWR-Daten kostenlos zur Verfügung und beide sind essenziell für das Schreiben von Hausarbeiten.')
    punkt10 = GuidePunkt(text='Belegung und Prüfungsergebnisse laufen ausschließlich über den virtuellen Campus (S.A.M.).')
    punkt11 = GuidePunkt(text='An vielen Universitäten meldest du dich für Kurs und Prüfung separat an – an vielen Fachbereichen der HWR Berlin sind es nicht zwei getrennte Schritte, sondern die Anmeldung zum Modul bedeutet auch die Anmeldung zur Prüfung – wenn du dich also bei einem Modul anmeldest, nur um dir den Kurs mal anzuschauen, vergiss nicht, dass du gleichzeitig für die Prüfung angemeldet bist.')
    punkt12 = GuidePunkt(text='Trick für Klausurtermine: Grundsätzlich gibt es einen A- und einen B-Termin. Wenn du frühzeitig merkst, dass du die Prüfung zum A-Termin nicht schreiben kannst, solltest du dich noch rechtzeitig im Ummeldezeitraum zum B-Termin anmelden. Wenn du dich im A-Termin krankmeldest verlierst du einen Prüfungsversuch – das wäre ein verschwendeter Versuch und besonders ärgerlich.')
    punkt13 = GuidePunkt(text='Verbinde deinen Stundenplan am besten mit deiner Kalender-App auf deinem Handy, damit du dich nicht immer auf S.A.M. anmelden musst.')
    punkt14 = GuidePunkt(text='Bei Krankheit: Ein gewöhnliches Attest reicht an der HWR Berlin allein nicht aus! Es gibt ein spezielles Formular, das dein Arzt ausfüllen muss – reiche dieses Formular fristgerecht ein, da deine Krankmeldung sonst möglicherweise nicht anerkannt wird.')
    punkt15 = GuidePunkt(text='Das A und O – Yuni: Nutze das Yuni Community Feature, um dich im Forum auszutauschen und Lerngruppen über WhatsApp-Gruppen zu finden – oder nutze unser Nachhilfe-Feature, um Hilfe von anderen Studierenden zu erhalten.')
    punkt16 = GuidePunkt(text='Hochschulsport: Als HWR-Studierender kannst du dich zu gleichen Konditionen wie Studierende anderer Hochschulen am Hochschulsport teilnehmen, z.B. bei der FU oder der BHT. Das ist ein guter Weg, Leute außerhalb deines eigenen Studiengangs kennenzulernen.')
    punkt17 = GuidePunkt(text='Studium Generale: Wähle Kurse, die über das eigene Fach hinausgehen und knüpfe Kontakte aus verschiedenen Fachbereichen. Eine gute Möglichkeit als für frühes Networking!')
    punkt18 = GuidePunkt(text='Lehrende erreichen: Falls du mal bestimmte Dozenten erreichen möchtest, aber keine E-Mail hast, findest du alle Mail-Adressen auf der HWR-Website unter „HWR Berlin: Personen von A bis Z“.')
    punkt19 = GuidePunkt(text='Studierendenvertretung: Der AStA ist neben dem Studierendenparlament (StuPa) und den studentischen Fachbereichskommissionen ein aktives Organ der Studierenden – sie sind Ansprechpartner bei Problemen, die du nicht alleine lösen kannst und sind auch eine gute Möglichkeit durch Engagement weitere interessante Kontakte zu knüpfen.')
      
   
   
    #Abschnitte den Guides zuordnen, indem das Attribut Guide.abschnitte gefüllt wird.
    #Ersti-Guide
    guide1.abschnitte.append(abschnitt1)
    guide1.abschnitte.append(abschnitt2)
    guide1.abschnitte.append(abschnitt3)
    guide1.abschnitte.append(abschnitt4)

    #Module & Prüfungen-Guide
    guide2.abschnitte.append(abschnitt5)
    guide2.abschnitte.append(abschnitt6)
    guide2.abschnitte.append(abschnitt7)
    guide2.abschnitte.append(abschnitt8)

    #Praktikum-Guide
    guide3.abschnitte.append(abschnitt9)
    guide3.abschnitte.append(abschnitt10)
    guide3.abschnitte.append(abschnitt11)
    guide3.abschnitte.append(abschnitt12)

    #Bachelor- & Masterarbeit-Guide
    guide4.abschnitte.append(abschnitt13)
    guide4.abschnitte.append(abschnitt14)
    guide4.abschnitte.append(abschnitt15)
    guide4.abschnitte.append(abschnitt16)

    #Guide-Punkte
    abschnitt1.punkte.append(punkt)

    db.session.add_all([studiengang1, studiengang2, studiengang3,
                        modul1, modul2, modul3, modul4,
                        benutzer1])
    db.session.commit()


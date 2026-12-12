#Amine
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from werkzeug.security import check_password_hash, generate_password_hash
from db import db, Benutzer, Studiengang
from functools import wraps
import forms

#Blueprint für konto erstellen
bp = Blueprint('konto', __name__)


#Den angemeldeten Benutzer holen (oder None, wenn niemand angemeldet ist)
def aktueller_benutzer():
    benutzer_id = session.get('benutzer_id')
    if benutzer_id is None:
        return None
    else:
        return db.session.get(Benutzer, benutzer_id)


#Prüft, ob jemand angemeldet ist. Wenn nicht: weiter zur Anmeldeseite
def login_required(view):
    @wraps(view)
    def geschuetzte_view(*args, **kwargs):
        if aktueller_benutzer() is None:
            flash('Bitte melde dich an, um diese Seite zu sehen.', 'warning')
            return redirect(url_for('konto.anmelden'))
        else:
            return view(*args, **kwargs)
    return geschuetzte_view


#Routen für die Konto-Seiten
@bp.route('/')
def startseite():
    #Gäste sehen die Startseite, angemeldete Benutzer die Willkommensseite
    if aktueller_benutzer() is None:
        return render_template('startseite.html')
    else:
        return redirect(url_for('konto.willkommen'))


@bp.route('/willkommen')
@login_required
def willkommen():
    return render_template('willkommensseite.html', aktueller_benutzer=aktueller_benutzer())


@bp.route('/profil')
@login_required
def profil():
    form = forms.AngebotVerwaltenForm()
    return render_template('profil.html', aktueller_benutzer=aktueller_benutzer(), form=form)


@bp.route('/einstellungen')
@login_required
def einstellungen():
    return render_template('einstellungen.html', aktueller_benutzer=aktueller_benutzer())


#Formular "Name ändern" auf der Einstellungsseite schickt hierher
@bp.route('/einstellungen/name', methods=['GET', 'POST'])
@login_required
def name_aendern():
    if request.method == 'GET':
        #Adresse hat keine eigene Seite also zurück zu den Einstellungen
        return redirect(url_for('konto.einstellungen'))
    else:
        #request.method == 'POST'
        benutzer = aktueller_benutzer()
        vorname = request.form.get('vorname')
        nachname = request.form.get('nachname')

        #Beide Felder müssen ausgefüllt sein
        if not vorname or not nachname:
            flash('Bitte gib Vor- und Nachnamen ein.', 'warning')
        else:
            #Neue Werte am Benutzer setzen und in der Datenbank speichern
            benutzer.vorname = vorname
            benutzer.nachname = nachname
            db.session.add(benutzer)
            db.session.commit()
            flash('Dein Name wurde geändert.', 'success')
        return redirect(url_for('konto.einstellungen'))


#Formular "Benutzername ändern" auf der Einstellungsseite schickt hierher
@bp.route('/einstellungen/benutzername', methods=['GET', 'POST'])
@login_required
def benutzername_aendern():
    if request.method == 'GET':
        #Adresse hat keine eigene Seite, also zurück zu den Einstellungen
        return redirect(url_for('konto.einstellungen'))
    else:
        #request.method == 'POST'
        benutzer = aktueller_benutzer()
        benutzername = request.form.get('benutzername')

        #Feld muss ausgefüllt sein, der Name muss neu und noch frei sein
        if not benutzername:
            flash('Bitte gib einen Benutzernamen ein.', 'warning')
        elif benutzername == benutzer.benutzername:
            flash('Das ist schon dein Benutzername.', 'warning')
        elif db.session.execute(db.select(Benutzer).filter_by(benutzername=benutzername)).scalar() is not None:
            flash('Dieser Benutzername ist schon vergeben.', 'warning')
        else:
            #Neuen Benutzernamen setzen und in der Datenbank speichern
            benutzer.benutzername = benutzername
            db.session.add(benutzer)
            db.session.commit()
            flash('Dein Benutzername wurde geändert.', 'success')
        return redirect(url_for('konto.einstellungen'))


#Formular "Passwort ändern" auf der Einstellungsseite schickt hierher
@bp.route('/einstellungen/passwort', methods=['GET', 'POST'])
@login_required
def passwort_aendern():
    if request.method == 'GET':
        #Adresse hat keine eigene Seite, also zurück zu den Einstellungen
        return redirect(url_for('konto.einstellungen'))
    else:
        #request.method == 'POST'
        benutzer = aktueller_benutzer()
        passwort_alt = request.form.get('passwort_alt')
        passwort_neu = request.form.get('passwort_neu')

        #Beide Felder ausgefüllt, altes Passwort richtig, neues mind. 8 Zeichen und anders als das alte
        if not passwort_alt or not passwort_neu:
            flash('Bitte fülle beide Felder aus.', 'warning')
        elif not check_password_hash(benutzer.passwort_hash, passwort_alt):
            flash('Das aktuelle Passwort ist falsch.', 'warning')
        elif len(passwort_neu) < 8:
            flash('Das neue Passwort muss mindestens 8 Zeichen haben.', 'warning')
        elif passwort_neu == passwort_alt:
            flash('Das neue Passwort muss sich vom aktuellen unterscheiden.', 'warning')
        else:
            #Neues Passwort hashen und in der Datenbank speichern
            benutzer.passwort_hash = generate_password_hash(passwort_neu)
            db.session.add(benutzer)
            db.session.commit()
            flash('Dein Passwort wurde geändert.', 'success')
        return redirect(url_for('konto.einstellungen'))


#Test DD_12
#Formular "Konto deaktivieren" auf der Einstellungsseite schickt hierher
@bp.route('/einstellungen/deaktivieren', methods=['GET', 'POST'])
@login_required
def konto_deaktivieren():
    if request.method == 'GET':
        #Adresse hat keine eigene Seite, also zurück zu den Einstellungen
        return redirect(url_for('konto.einstellungen'))
    else:
        #request.method == 'POST'
        benutzer = aktueller_benutzer()
        passwort = request.form.get('passwort_deaktivieren')

        #Zur Sicherheit muss das Passwort eingegeben werden und stimmen
        if not passwort:
            flash('Bitte gib zur Bestätigung dein Passwort ein.', 'warning')
        elif not check_password_hash(benutzer.passwort_hash, passwort):
            flash('Das Passwort ist falsch. Dein Konto wurde nicht deaktiviert.', 'warning')
        else:
            #Konto deaktivieren und abmelden
            benutzer.aktiv = False

            #Test DD_12
            #Eigene Angebote ebenfalls ausblenden (Spalte aktiv gibt es schon)
            for angebot in benutzer.angebote:
                angebot.aktiv = False

            db.session.add(benutzer)
            db.session.commit()
            session.pop('benutzer_id', None)
            flash('Dein Konto wurde deaktiviert. Melde dich wieder an, um es zu aktivieren.', 'success')
            return redirect(url_for('konto.startseite'))
        return redirect(url_for('konto.einstellungen'))   


#Formular "Konto löschen" auf der Einstellungsseite schickt hierher
@bp.route('/einstellungen/loeschen', methods=['GET', 'POST'])
@login_required
def konto_loeschen():
    if request.method == 'GET':
        #Adresse hat keine eigene Seite, also zurück zu den Einstellungen
        return redirect(url_for('konto.einstellungen'))
    else:
        #request.method == 'POST'
        benutzer = aktueller_benutzer()
        passwort = request.form.get('passwort_bestaetigung')

        #Zur Sicherheit muss das Passwort eingegeben werden und stimmen
        if not passwort:
            flash('Bitte gib zur Bestätigung dein Passwort ein.', 'warning')
            return redirect(url_for('konto.einstellungen'))
        elif not check_password_hash(benutzer.passwort_hash, passwort):
            flash('Das Passwort ist falsch. Dein Konto wurde nicht gelöscht.', 'warning')
            return redirect(url_for('konto.einstellungen'))
        else:
            #Eigene Antworten löschen (auch unter Beiträgen von anderen)
            for antwort in benutzer.antworten:
                db.session.delete(antwort)

            #Eigene Beiträge löschen (die Antworten darunter löscht cascade in db.py mit)
            for beitrag in benutzer.beitraege:
                db.session.delete(beitrag)

            #Eigene Gruppenlinks und Angebote löschen (auch ausgeblendete Angebote)
            for gruppenlink in benutzer.gruppenLinks:
                db.session.delete(gruppenlink)
            for angebot in benutzer.angebote:
                db.session.delete(angebot)

            #Zum Schluss den Benutzer löschen, speichern und abmelden
            db.session.delete(benutzer)
            db.session.commit()
            session.pop('benutzer_id', None)
            flash('Dein Konto und alle deine Daten wurden gelöscht.', 'success')
            return redirect(url_for('konto.startseite'))      


@bp.route('/registrieren', methods=['GET', 'POST'])
def registrieren():
    if request.method == 'GET':
        #Alle Studiengänge für die Auswahlliste holen (alphabetisch sortiert)
        studiengaenge = db.session.execute(db.select(Studiengang).order_by(Studiengang.name)).scalars()
        return render_template('registrieren.html', studiengaenge=studiengaenge)
    else:
        #request.method == 'POST'
        #Eingaben aus dem Formular abrufen
        vorname = request.form.get('vorname')
        nachname = request.form.get('nachname')
        benutzername = request.form.get('benutzername')
        email = request.form.get('email').lower()
        studiengang_id = request.form.get('studiengang')
        passwort = request.form.get('passwort')

        #Eingaben prüfen (bei einem Fehler: Meldung und zurück zum Formular)
        if not vorname or not nachname or not benutzername or not email or not studiengang_id or not passwort:
            flash('Bitte fülle alle Felder aus.', 'warning')
        elif not email.endswith('@stud.hwr-berlin.de'):
            flash('Bitte verwende deine HWR-Mail (@stud.hwr-berlin.de).', 'warning')
        elif len(passwort) < 8:
            flash('Das Passwort muss mindestens 8 Zeichen haben.', 'warning')
        elif db.session.execute(db.select(Benutzer).filter_by(email=email)).scalar() is not None:
            flash('Diese E-Mail-Adresse ist schon registriert.', 'warning')
        elif db.session.execute(db.select(Benutzer).filter_by(benutzername=benutzername)).scalar() is not None:
            flash('Dieser Benutzername ist schon vergeben.', 'warning')
        else:
            #Alles in Ordnung: neuen Benutzer anlegen und speichern
            benutzer = Benutzer(
                vorname=vorname,
                nachname=nachname,
                benutzername=benutzername,
                email=email,
                passwort_hash=generate_password_hash(passwort),
                studiengang_id=int(studiengang_id)
            )
            db.session.add(benutzer)
            db.session.commit()

            #Direkt anmelden und zur Willkommensseite
            session['benutzer_id'] = benutzer.id
            flash('Dein Konto wurde erstellt. Willkommen bei Yuni!', 'success')
            return redirect(url_for('konto.willkommen'))

        return redirect(url_for('konto.registrieren'))


@bp.route('/anmelden', methods=['GET', 'POST'])
def anmelden():
    if request.method == 'GET':
        return render_template('anmelden.html')
    else:
        #request.method == 'POST'
        #Eingabe aus dem Formular abrufen
        email = request.form.get('email').lower()
        passwort = request.form.get('passwort')

        #Benutzer mit dieser E-Mail-Adresse suchen
        benutzer = db.session.execute(db.select(Benutzer).filter_by(email=email)).scalar()

        #Gibt es den Benutzer und stimmt das Passwort?
        if benutzer is None or not check_password_hash(benutzer.passwort_hash, passwort):
            flash('E-Mail oder Passwort ist falsch.', 'warning')
            return redirect(url_for('konto.anmelden'))
        else:
            #Test DD_12
            #Deaktiviertes Konto beim Anmelden wieder aktivieren
            if not benutzer.aktiv:
                benutzer.aktiv = True
                db.session.add(benutzer)
                db.session.commit()
                flash('Willkommen zurück! Dein Konto ist wieder aktiv.', 'success')

            #Anmelden: Benutzer-ID in der Session speichern
            session['benutzer_id'] = benutzer.id
            return redirect(url_for('konto.willkommen'))


@bp.route('/abmelden')
def abmelden():
    #Abmelden: gespeicherte Benutzer-ID aus der Session löschen
    session.pop('benutzer_id', None)
    flash('Du wurdest abgemeldet.', 'success')
    return redirect(url_for('konto.startseite'))


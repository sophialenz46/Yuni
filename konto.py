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


#NICHT NACH OBEN VERSCHIEBEN, weil api.py aktueller_benutzer() braucht
from api import api_error, api_login_required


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


@bp.route('/impressum')
def impressum():
    #Das Impressum ist für alle sichtbar, auch für Gäste (deshalb ohne @login_required)
    return render_template('impressum.html')


@bp.route('/profil')
@login_required
def profil():
    form = forms.AngebotVerwaltenForm()
    favorit_form = forms.FavoritForm()
    #Sophia - Löschformular für eigene Community-Inhalte
    community_loeschen_form = forms.CommunityLoeschenForm()
    return render_template('profil.html', aktueller_benutzer=aktueller_benutzer(), form=form, favorit_form=favorit_form,  community_loeschen_form=community_loeschen_form)


@bp.route('/einstellungen')
@login_required
def einstellungen():
    #Ein Formular pro Kasten auf der Einstellungsseite
    name_form = forms.NameAendernForm()
    benutzername_form = forms.BenutzernameAendernForm()
    passwort_form = forms.PasswortAendernForm()
    loeschen_form = forms.KontoLoeschenForm()
    return render_template('einstellungen.html', aktueller_benutzer=aktueller_benutzer(), name_form=name_form, benutzername_form=benutzername_form, passwort_form=passwort_form, loeschen_form=loeschen_form)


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
        form = forms.NameAendernForm()

        #Beide Felder müssen ausgefüllt sein (prüft das Formular aus forms.py)
        if not form.validate():
            flash('Bitte gib Vor- und Nachnamen ein.', 'warning')
        else:
            #Neue Werte am Benutzer setzen und in der Datenbank speichern
            benutzer.vorname = form.vorname.data
            benutzer.nachname = form.nachname.data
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
        form = forms.BenutzernameAendernForm()
        benutzername = form.benutzername.data

        #Feld muss ausgefüllt sein, der Name muss neu und noch frei sein
        if not form.validate():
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
        form = forms.PasswortAendernForm()
        passwort_alt = form.passwort_alt.data
        passwort_neu = form.passwort_neu.data

        #Beide Felder ausgefüllt, altes Passwort richtig, neues mind. 8 Zeichen und anders als das alte
        if not form.validate():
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
        form = forms.KontoLoeschenForm()
        passwort = form.passwort_bestaetigung.data

        #Zur Sicherheit muss das Passwort eingegeben werden und stimmen
        if not form.validate():
            flash('Bitte gib zur Bestätigung dein Passwort ein.', 'warning')
            return redirect(url_for('konto.einstellungen'))
        elif not check_password_hash(benutzer.passwort_hash, passwort):
            flash('Das Passwort ist falsch. Dein Konto wurde nicht gelöscht.', 'warning')
            return redirect(url_for('konto.einstellungen'))
        else:
            #Eigene Antworten löschen (auch unter Beiträgen von anderen)
            for antwort in benutzer.antworten:
                db.session.delete(antwort)

            #Eigene Beiträge löschen (die Antworten löscht cascade in db.py mit)
            for beitrag in benutzer.beitraege:
                db.session.delete(beitrag)

            #Eigene Gruppenlinks und Angebote löschen (auch ausgeblendete Angebote)
            for gruppenlink in benutzer.gruppenLinks:
                db.session.delete(gruppenlink)
            for angebot in benutzer.angebote:
                db.session.delete(angebot)

            #Benutzer löschen, speichern und abmelden
            db.session.delete(benutzer)
            db.session.commit()
            session.pop('benutzer_id', None)
            flash('Dein Konto und alle deine Daten wurden gelöscht.', 'success')
            return redirect(url_for('konto.startseite'))      


@bp.route('/registrieren', methods=['GET', 'POST'])
def registrieren():
    form = forms.RegistrierenForm()

    if request.method == 'GET':
        #Alle Studiengänge für die Auswahlliste holen (alphabetisch sortiert)
        studiengaenge = db.session.execute(db.select(Studiengang).order_by(Studiengang.name)).scalars()
        return render_template('registrieren.html', studiengaenge=studiengaenge, form=form)
    else:
        #request.method == 'POST'
        #Formular prüfen: alle Felder ausgefüllt, Studiengang gewählt und CSRF-Token gültig
        if not form.validate():
            flash('Bitte fülle alle Felder aus.', 'warning')
            return redirect(url_for('konto.registrieren'))

        #Eingaben aus dem Formular abrufen
        vorname = form.vorname.data
        nachname = form.nachname.data
        benutzername = form.benutzername.data
        email = form.email.data.lower()
        studiengang_id = form.studiengang.data
        passwort = form.passwort.data

        #Eingaben prüfen (bei einem Fehler: Meldung und zurück zum Formular)
        if not email.endswith('@stud.hwr-berlin.de'):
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
                studiengang_id=studiengang_id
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
    form = forms.AnmeldenForm()

    if request.method == 'GET':
        return render_template('anmelden.html', form=form)
    else:
        #request.method == 'POST'
        #Formular prüfen: beide Felder ausgefüllt und CSRF-Token gültig
        if not form.validate():
            flash('Bitte gib E-Mail und Passwort ein.', 'warning')
            return redirect(url_for('konto.anmelden'))

        #Eingabe aus dem Formular abrufen
        email = form.email.data.lower()
        passwort = form.passwort.data

        #Benutzer mit dieser E-Mail-Adresse suchen
        benutzer = db.session.execute(db.select(Benutzer).filter_by(email=email)).scalar()

        #Gibt es den Benutzer und stimmt das Passwort?
        if benutzer is None or not check_password_hash(benutzer.passwort_hash, passwort):
            flash('E-Mail oder Passwort ist falsch.', 'warning')
            return redirect(url_for('konto.anmelden'))
        else:
            #Anmelden: Benutzer-ID in der Session speichern
            session['benutzer_id'] = benutzer.id
            return redirect(url_for('konto.willkommen'))


@bp.route('/abmelden')
def abmelden():
    #Abmelden: gespeicherte Benutzer-ID aus der Session löschen
    session.pop('benutzer_id', None)
    flash('Du wurdest abgemeldet.', 'success')
    return redirect(url_for('konto.startseite'))


#API
#Wandelt den Benutzer in ein Dict für die JSON-Antwort um
#Enthält dieselben Angaben wie der Kopf der Profilseite, aber nie den passwort_hash
def benutzer_to_dict(benutzer):
    return {
        'id': benutzer.id,
        'benutzername': benutzer.benutzername,
        'vorname': benutzer.vorname,
        'nachname': benutzer.nachname,
        'email': benutzer.email,
        'hochschule': benutzer.hochschule,
        'studiengang': benutzer.studiengang.name,
    }


#GET /api/profil: Profil der angemeldeten Person als JSON
#Gäste bekommen 401 als JSON statt einer Weiterleitung zur Anmeldeseite
@bp.route('/api/profil')
@api_login_required
def api_profil():
    return benutzer_to_dict(aktueller_benutzer())


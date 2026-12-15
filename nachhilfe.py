# Seynabou
from konto import login_required, aktueller_benutzer 
from flask import Blueprint, render_template, request, redirect, url_for, flash, abort
from api import api_error, api_login_required
from forms import AngebotForm, AngebotVerwaltenForm, FavoritForm
# Importiere die Datenbank und Angebot + Benutzer für Kontaktaufnahme
from sqlalchemy import or_
from db import db, Angebot, Benutzer, Modul, Fachbereich , Studiengang


# Blueprint für nachhilfe erstellen
bp = Blueprint('nachhilfe', __name__)

# - Routen für die Nachhilfe-Seiten ----------------------------------
@bp.route('/nachhilfe/anbieten', methods=['GET', 'POST'])
@login_required
def nachhilfe_anbieten(): 
    benutzer = aktueller_benutzer()
    form = AngebotForm() # neues Formularobjekt erstellen
    module = db.session.execute(db.select(Modul).order_by(Modul.name)).scalars().all()
    fachbereiche = db.session.execute(db.select(Fachbereich).order_by(Fachbereich.name)).scalars().all()
    form.modul.choices = [(0, 'Kein Modul')] + [(modul.id, modul.name) for modul in module]
    form.fachbereich.choices = [(0, 'Kein Fachbereich')] + [
        (fachbereich.id, fachbereich.name) for fachbereich in fachbereiche
    ]
    if request.method == 'GET':
        return render_template('nachhilfe_anbieten.html', form=form, aktueller_benutzer=benutzer)
        # Formularobjekt an die HTML-Datei übergeben, damit die Felder angezeigt werden
    else:  # request.method == 'POST'
        # Formular wurde abgeschickt -> übermittelten Daten überprüfen
        if form.validate():
            angebot = Angebot( # neues Datenbankobjekt erstellen
                benutzer_id=benutzer.id,
                studiengang_id=benutzer.studiengang_id,
                studiengang_anzeigen=not form.studiengang_ausblenden.data,  # Häkchen gesetzt → nicht anzeigen
                modul_id=form.modul.data or None,
                fachbereich_id=None if form.modul.data else (form.fachbereich.data or None),
                titel=form.titel.data,
                beschreibung=form.beschreibung.data,
                lernformat=form.lernformat.data,
                preis=float(form.preis.data), 
                aktiv=True,
            )
            db.session.add(angebot)
            db.session.commit()
            flash('Dein Nachhilfeangebot wurde erstellt.', 'success')
            return redirect(url_for('nachhilfe.nachhilfe_suchen')) # Erfolg → Weiterleitung auf Suchseite
        else:
            # Seite neu anzeigen statt umleiten → Eingaben bleiben erhalten
            flash('Angebot nicht erstellt: Bitte prüfe deine Eingaben.', 'warning')
    return render_template('nachhilfe_anbieten.html', form=form, aktueller_benutzer=benutzer)


@bp.route('/nachhilfe/suchen')
@login_required
def nachhilfe_suchen():
    # Gefilterte Angebote laden; request.args enthält die Werte aus der Adresszeile
    angebote = filter_angebote(request.args)
    # Auswahllisten für die Filter
    fachbereiche = db.session.execute(db.select(Fachbereich).order_by(Fachbereich.name)).scalars().all()
    studiengaenge = db.session.execute(db.select(Studiengang).order_by(Studiengang.name)).scalars().all()
    module = db.session.execute(db.select(Modul).order_by(Modul.name)).scalars().all()
    favorit_form=FavoritForm()
    return render_template('nachhilfe_suchen.html', angebote=angebote, anzahl=len(angebote),
                           fachbereiche=fachbereiche, studiengaenge=studiengaenge, module=module, favorit_form = favorit_form, aktueller_benutzer=aktueller_benutzer())


# ----- NACHHILFE SUCHEN -----------------------------

def filter_angebote(params):
    abfrage = (
        db.select(Angebot, Benutzer)
        .join(Benutzer, Angebot.benutzer_id == Benutzer.id)
        .outerjoin(Modul, Angebot.modul_id == Modul.id)
        .where(Angebot.aktiv == True)
    )

    # Freitextsuche in Titel, Beschreibung und Modulname
    suchtext = params.get('q', '').strip()
    if suchtext:
        muster = f'%{suchtext}%'
        abfrage = abfrage.where(or_(
            Angebot.titel.ilike(muster),
            Angebot.beschreibung.ilike(muster),
            Modul.name.ilike(muster),
        ))

    # Fachbereich, Studiengang, Modul: kommen als ID. type=int ergibt None,
    # wenn nichts oder etwas anderes als eine Zahl gewählt ist; dann wird nicht gefiltert.
    fachbereich_id = params.get('Fachbereich', type=int)
    if fachbereich_id is not None:
        abfrage = abfrage.where(or_(
            Modul.fachbereich_id == fachbereich_id,
            Angebot.fachbereich_id == fachbereich_id,
        ))

    studiengang_id = params.get('Studiengang', type=int)
    if studiengang_id is not None:
        abfrage = abfrage.where(Angebot.studiengang_id == studiengang_id)

    modul_id = params.get('Modul', type=int)
    if modul_id is not None:
        abfrage = abfrage.where(Angebot.modul_id == modul_id)


    # Lernformat
    lernformat = params.get('Lernformat', '')
    if lernformat in ('online', 'praesenz'):
        abfrage = abfrage.where(Angebot.lernformat.in_([lernformat, 'both']))

    # Preis: Höchstpreis pro Stunde
    max_preis = params.get('Preis', type=float)
    if max_preis is not None:
        abfrage = abfrage.where(Angebot.preis <= max_preis)

    # Angebotanzeige: Neueste Angebote zuerst
    abfrage = abfrage.order_by(Angebot.erstellt_am.desc())
    return db.session.execute(abfrage).all()



# ----- API: /api/angebote/ (Seynabou) --------------------------------
# Beschreibung des Endpunkts

# Wandelt ein Angebot in ein Dict für die JSON-Antwort um
def angebot_to_dict(angebot, benutzer):
    fachbereich = angebot.fachbereich or (angebot.modul.fachbereich if angebot.modul else None)
    return {
        'id': angebot.id,
        'titel': angebot.titel,
        'beschreibung': angebot.beschreibung,
        'lernformat': angebot.lernformat,
        'preis': angebot.preis,
        'modul': angebot.modul.name if angebot.modul else None,
        'fachbereich': fachbereich.name if fachbereich else None,
        # Ausgeblendeter Studiengang wird auch in der API nicht angezeigt
        'studiengang': angebot.studiengang.name
            if angebot.studiengang and angebot.studiengang_anzeigen else None,
        'tutor': {
            'vorname': benutzer.vorname,
            'nachname': benutzer.nachname,
            'email': benutzer.email,
        },
        'erstellt_am': angebot.erstellt_am.isoformat(),
    }


# Prüft die Filter der API. Gibt den Namen des ersten ungültigen Parameters
# zurück oder None, wenn alle gültig sind
def ungueltiger_filter(params):
    for name in ('Fachbereich', 'Studiengang', 'Modul'):
        if params.get(name) and params.get(name, type=int) is None:
            return name
    if params.get('Preis') and params.get('Preis', type=float) is None:
        return 'Preis'
    if params.get('Lernformat') and params.get('Lernformat') not in ('online', 'praesenz'):
        return 'Lernformat'
    return None


# GET /api/angebote/: dieselben aktiven Angebote und Filter wie die Suchseite
@bp.route('/api/angebote/')
@api_login_required
def list_angebote():
    fehler = ungueltiger_filter(request.args)
    if fehler is not None:
        return api_error('Ungültiger Parameter', 400, f'Der Wert für "{fehler}" ist ungültig.')

    ergebnisse = filter_angebote(request.args)  # gemeinsame Funktion mit der Suchseite
    eintraege = [angebot_to_dict(angebot, benutzer) for angebot, benutzer in ergebnisse]
    return {'anzahl': len(eintraege), 'eintraege': eintraege}

# Gizem 
# Routen für die meine Angebote Seite

@bp.route('/angebote/<int:id>', methods=['POST'])
@login_required
def angebot(id):
    benutzer = aktueller_benutzer()
    form = AngebotVerwaltenForm()
    angebot = db.session.get(Angebot, id)
    if angebot is None: 
        flash('Dieses Angebot gibt es nicht.', 'warning')
        return redirect(url_for('konto.profil'))
    if angebot.benutzer_id != benutzer.id:
        abort(403)

     # CSRF-Token prüfen
    if not form.validate():
        flash('Die Aktion konnte nicht ausgeführt werden.', 'warning')
        return redirect(url_for('konto.profil'))

    if form.method.data == 'PATCH':

    if form.method.data == 'PATCH':
        if form.ausblenden.data:
            angebot.aktiv = False
            flash ('Dein Angebot wurde ausgeblendet.', 'success')
        elif form.einblenden.data:
            angebot.aktiv = True
            flash('Dein Angebot ist wieder sichtbar.', 'success')

        db.session.add(angebot)
        db.session.commit()
        return redirect(url_for('konto.profil'))
    elif form.method.data == 'DELETE':
        db.session.delete(angebot)
        db.session.commit()
        flash('Dein Angebot wurde gelöscht.', 'success')
        return redirect(url_for('konto.profil'), 303)
    else: 
        flash('Es ist nichts passiert.', 'info')
        return redirect(url_for('konto.profil'))
# Gizem 
# Routen für die Favoriten Funktion

# Route für das Favorisieren von Angeboten
@bp.route('/angebote/<int:id>/favorisieren', methods=['POST'])
@login_required
def angebot_favorisieren(id):
    benutzer = aktueller_benutzer()
    form = FavoritForm()
    if form.validate():
        angebot = db.session.get(Angebot, id)
        if angebot is None:
            flash('Dieses Angebot gibt es nicht.', 'warning')
            return redirect(url_for('nachhilfe.nachhilfe_suchen'))
        if angebot.benutzer_id == benutzer.id:
            flash('Du kannst dein eigenes Angebot nicht favorisieren. Du findest eigene Angebote bereits in deinem Profil.', 'warning')
            return redirect (url_for('nachhilfe.nachhilfe_suchen'))
        benutzer.angebot_favorisieren(angebot)
        db.session.commit()
        flash('Angebot gemerkt.','success')
        return redirect(url_for('nachhilfe.nachhilfe_suchen'))
    else:
        return redirect(url_for('nachhilfe.nachhilfe_suchen'))

# Route für das Entfavorisieren von Angeboten
@bp.route('/angebote/<int:id>/entfavorisieren', methods=['POST'])
@login_required
def angebot_entfavorisieren(id):
    benutzer = aktueller_benutzer()
    form = FavoritForm()
    if form.validate():
        angebot = db.session.get(Angebot, id)
        if angebot is None:
            flash('Dieses Angebot gibt es nicht.', 'warning')
            return redirect(url_for('nachhilfe.nachhilfe_suchen'))
        benutzer.angebot_entfavorisieren(angebot)
        db.session.commit()
        flash('Angebot aus deinen Favoriten entfernt.','success')
        return redirect(url_for('nachhilfe.nachhilfe_suchen'))
    else:
        return redirect(url_for('nachhilfe.nachhilfe_suchen'))
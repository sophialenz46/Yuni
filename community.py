# Sophia
from flask import Blueprint, render_template, redirect, url_for, flash, request, abort
from db import db, GruppenLink, Kategorie, Beitrag, Antwort
from konto import aktueller_benutzer, login_required
from forms import GruppenTeilenForm, FrageErstellenForm, AntwortErstellenForm, FavoritForm, CommunityLoeschenForm
from datetime import datetime
from api import api_login_required, api_error

# Blueprint
bp = Blueprint('community', __name__)

#=====
#Hilfsfunktion: Relative Zeitangabe
#=====
def relative_zeit(erstellt_am):
    differenz = datetime.now() - erstellt_am
    minuten = int(differenz.total_seconds() / 60)

    if minuten < 1:
        return 'Gerade eben'
    elif minuten < 60:
        return f'vor {minuten} Min.'
    elif minuten < 1440:
        return f'vor {minuten // 60} Std.'
    else:
        return f'vor {differenz.days} T.'


#=====
# Hilfsfunktion: Forum-Beiträge filtern
#=====
def filter_beitraege(kategorie_id=None, suchbegriff=''):

    # Beiträge nach Kategorie filtern
    if kategorie_id is not None:
        beitraege = db.session.scalars(
            db.select(Beitrag)
            .filter_by(kategorie_id=kategorie_id)
            .order_by(Beitrag.erstellt_am.desc())
        ).all()
    else:
        beitraege = db.session.scalars(
            db.select(Beitrag)
            .order_by(Beitrag.erstellt_am.desc())
        ).all()

    # Beiträge nach Suchbegriffen filtern
    if suchbegriff:
        suchwoerter = suchbegriff.lower().split()

        beitraege = [
            beitrag for beitrag in beitraege
            if all(wort in beitrag.text.lower() for wort in suchwoerter)
        ]

    return beitraege


#=====
# Hilfsfunktion: WhatsApp-Gruppenlinks filtern
#=====
def filter_gruppenlinks(kategorie_id=None, suchbegriff=''):

    # Gruppen nach Kategorie filtern
    if kategorie_id is not None:
        gruppen = db.session.scalars(
            db.select(GruppenLink).filter_by(kategorie_id=kategorie_id)
        ).all()
    else:
        gruppen = db.session.scalars(
            db.select(GruppenLink)
        ).all()

    # Gruppen nach Suchbegriffen filtern
    if suchbegriff:
        suchwoerter = suchbegriff.lower().split()

        gruppen = [
            gruppe for gruppe in gruppen
            if all(wort in gruppe.name.lower() for wort in suchwoerter)
        ]

    return gruppen

    

#======
#Forum
#=====

# Forum-Beiträge und Kategorien aus der Datenbank abrufen
@bp.route('/community/forum')
@login_required
def community_forum():

    # Ausgewählte Kategorie und Suchbegriff abrufen
    kategorie_id = request.args.get('kategorie', type=int)
    suchbegriff = request.args.get('q', '').strip()

    # Beiträge filtern
    beitraege = filter_beitraege(kategorie_id, suchbegriff)

    # Kategorien abrufen
    kategorien = db.session.scalars(
        db.select(Kategorie)
    ).all()
   
  # Formular erstellen und Kategorien zuordnen
    form = FrageErstellenForm()
    form.kategorie.choices = [
        (kategorie.id, kategorie.name)
        for kategorie in kategorien
    ]
    # Gizem - Formular für Favoriten 
    favorit_form = FavoritForm()

    return render_template(
        'community_forum.html',
        beitraege=beitraege,
        kategorien=kategorien,
        kategorie_id=kategorie_id, 
        relative_zeit=relative_zeit,
        form=form,
        suchbegriff=suchbegriff,
        favorit_form=favorit_form,
        aktueller_benutzer=aktueller_benutzer() 
        )


# API: Forum-Beiträge als JSON abrufen
@bp.route('/api/forum/', methods=['GET'])
@api_login_required
def api_forum():

    # Filterparameter abrufen
    kategorie = request.args.get('kategorie')
    suchbegriff = request.args.get('q', '').strip()

    kategorie_id = None

    # Kategorieparameter überprüfen
    if kategorie is not None:
        try:
            kategorie_id = int(kategorie)
            if kategorie_id < 1:
                raise ValueError
        except ValueError:
            return api_error(
                'Ungültiger Parameter', 400,
                'Die Kategorie muss eine positive Ganzzahl sein.'
            )

    # Beiträge filtern
    beitraege = filter_beitraege(kategorie_id, suchbegriff)

    # Beiträge für die JSON-Ausgabe aufbereiten
    eintraege = [
        {
            'id': beitrag.id,
            'text': beitrag.text,
            'kategorie': beitrag.kategorie.name,
            'benutzername': beitrag.benutzer.benutzername,
            'erstellt_am': beitrag.erstellt_am.isoformat(),
            'anzahl_antworten': len(beitrag.antworten)
        }
        for beitrag in beitraege
    ]

    return {
        'anzahl': len(eintraege),
        'eintraege': eintraege
    }, 200


# Forum-Frage erstellen
@bp.route('/community/forum/frage', methods=['GET', 'POST'])
@login_required
def frage_erstellen():
    kategorien = db.session.scalars(
        db.select(Kategorie)
    ).all()

    form = FrageErstellenForm()
    form.kategorie.choices = [
        (kategorie.id, kategorie.name)
        for kategorie in kategorien
    ]

    if request.method == 'POST' and form.validate():
        beitrag = Beitrag(
            text=form.frage.data,
            kategorie_id=form.kategorie.data,
            benutzer_id=aktueller_benutzer().id
        )

        db.session.add(beitrag)
        db.session.commit()

        flash('Deine Frage wurde erfolgreich erstellt.', 'success')

    elif request.method == 'POST':
        flash('Bitte fülle alle Felder korrekt aus.', 'warning')

    return redirect(url_for('community.community_forum'))


# Detailansicht eines Forum-Beitrags
@bp.route('/community/forum/<int:id>')
@login_required
def forum_beitrag(id):
    beitrag = db.session.get(Beitrag, id)

    if beitrag is not None:
        form = AntwortErstellenForm()

        return render_template(
            'community_beitrag.html',
            beitrag=beitrag,
            relative_zeit=relative_zeit,
            form=form
        )
    else:
        abort(404)



# Antwort auf einen Forum-Beitrag erstellen
@bp.route('/community/forum/<int:id>/antwort', methods=['POST'])
@login_required
def antwort_erstellen(id):
    beitrag = db.session.get(Beitrag, id)

    if beitrag is None:
        abort(404)

    form = AntwortErstellenForm()

    if form.validate():
        antwort = Antwort(
            text=form.antwort.data,
            beitrag_id=beitrag.id,
            benutzer_id=aktueller_benutzer().id
        )

        db.session.add(antwort)
        db.session.commit()

        flash('Deine Antwort wurde erfolgreich erstellt.', 'success')
    else:
        flash('Bitte gib eine Antwort ein.', 'warning')

    return redirect(url_for('community.forum_beitrag', id=id))

# Eigenen Forum-Beitrag löschen
@bp.route('/community/forum/<int:id>/loeschen', methods=['POST'])
@login_required
def beitrag_loeschen(id):
    beitrag = db.session.get(Beitrag, id)

    if beitrag is None:
        abort(404)

    # Prüfen, ob der Beitrag dem angemeldeten Benutzer gehört
    if beitrag.benutzer_id != aktueller_benutzer().id:
        abort(403)

    form = CommunityLoeschenForm()

    if form.validate():
        db.session.delete(beitrag)
        db.session.commit()
        flash('Dein Beitrag wurde erfolgreich gelöscht.', 'success')
    else:
        flash('Der Beitrag konnte nicht gelöscht werden.', 'warning')

    return redirect(url_for('konto.profil'))

# Eigene Antwort löschen
@bp.route('/community/antwort/<int:id>/loeschen', methods=['POST'])
@login_required
def antwort_loeschen(id):
    antwort = db.session.get(Antwort, id)

    if antwort is None:
        abort(404)

    # Prüfen, ob die Antwort dem angemeldeten Benutzer gehört
    if antwort.benutzer_id != aktueller_benutzer().id:
        abort(403)

    form = CommunityLoeschenForm()

    if form.validate():
        db.session.delete(antwort)
        db.session.commit()
        flash('Deine Antwort wurde erfolgreich gelöscht.', 'success')
    else:
        flash('Die Antwort konnte nicht gelöscht werden.', 'warning')

    return redirect(url_for('konto.profil'))

#====
# Forum-Favoriten -- Gizem
#====

# Route für das Favorisieren von Beiträgen
@bp.route('/beitraege/<int:id>/favorisieren', methods=['POST'])
@login_required
def beitrag_favorisieren(id):
    benutzer = aktueller_benutzer()
    form = FavoritForm()
    if form.validate():
        beitrag = db.session.get(Beitrag, id)
        if beitrag is None:
            flash('Diesen Beitrag gibt es nicht.', 'warning')
            return redirect(url_for('community.community_forum'))
        if beitrag.benutzer_id == benutzer.id:
            flash('Du kannst deinen eigenen Beitrag nicht favorisieren. Du findest eigene Beiträge bereits in deinem Profil.', 'warning')
            return redirect (url_for('community.community_forum'))
        benutzer.beitrag_favorisieren(beitrag)
        db.session.commit()
        flash('Beitrag gemerkt.','success')
        return redirect(url_for('community.community_forum'))
    else:
        return redirect(url_for('community.community_forum'))

# Route für das Entfavorisieren von Beiträgen
@bp.route('/beitraege/<int:id>/entfavorisieren', methods=['POST'])
@login_required
def beitrag_entfavorisieren(id):
    benutzer = aktueller_benutzer()
    form = FavoritForm()
    # Weiterleitung abhängig davon, wo der Favorit entfernt wurde
    if request.form.get('quelle') == 'profil':
        zielseite = 'konto.profil'
    else:
        zielseite = 'community.community_forum'

    if form.validate():
        beitrag = db.session.get(Beitrag, id)
        if beitrag is None:
            flash('Diesen Beitrag gibt es nicht.', 'warning')
            return redirect(url_for(zielseite))

        benutzer.beitrag_entfavorisieren(beitrag)
        db.session.commit()
        flash('Beitrag aus deinen Favoriten entfernt.', 'success')
        return redirect(url_for(zielseite))
    else:
        return redirect(url_for(zielseite))



# ===========
# WhatsApp-Gruppen
# ===========

# API für WhatsApp-Gruppenlinks
@bp.route('/api/gruppenlinks/', methods=['GET'])
@api_login_required
def api_gruppenlinks():

    kategorie = request.args.get('kategorie')
    suchbegriff = request.args.get('q', '').strip()
    kategorie_id = None

    # Kategorieparameter überprüfen
    if kategorie is not None:
        try:
            kategorie_id = int(kategorie)
            if kategorie_id < 1:
                raise ValueError
        except ValueError:
            return api_error(
                'Ungültiger Parameter',
                400,
                'Die Kategorie muss eine positive Ganzzahl sein.'
            )

    # Gruppenlinks filtern
    gruppen = filter_gruppenlinks(kategorie_id, suchbegriff)

    # Gruppenlinks als JSON ausgeben
    eintraege = [
        {
            'id': gruppe.id,
            'name': gruppe.name,
            'link': gruppe.link,
            'kategorie': gruppe.kategorie.name
        }
        for gruppe in gruppen
    ]

    return {
        'anzahl': len(eintraege),
        'eintraege': eintraege
    }, 200


# WhatsApp-Gruppen und Kategorien aus der Datenbank abrufen
@bp.route('/community/gruppen')
@login_required
def community_links():    
    
    # Ausgewählte Kategorie und Suchbegriff abrufen
    kategorie_id = request.args.get('kategorie', type=int)
    suchbegriff = request.args.get('q', '').strip()

    # Gruppen filtern
    gruppen = filter_gruppenlinks(kategorie_id, suchbegriff)

    kategorien = db.session.scalars(
        db.select(Kategorie)
    ).all()

    # Formular erstellen und Kategorien zuordnen
    form = GruppenTeilenForm()
    form.kategorie.choices = [
        (kategorie.id, kategorie.name)
        for kategorie in kategorien
    ]
    # Gizem - Formular für Favoriten
    favorit_form = FavoritForm()
    
    return render_template(
        'community_links.html',
        gruppen=gruppen,
        kategorien=kategorien,
        form=form,
        kategorie_id=kategorie_id,
        suchbegriff=suchbegriff,
        favorit_form=favorit_form,
        aktueller_benutzer=aktueller_benutzer()  
        )

# WhatsApp-Gruppe teilen
@bp.route('/community/gruppen/teilen', methods=['GET', 'POST'])
@login_required
def gruppe_teilen():
    kategorien = db.session.scalars(
        db.select(Kategorie)
    ).all()

    form = GruppenTeilenForm()
    form.kategorie.choices = [
        (kategorie.id, kategorie.name)
        for kategorie in kategorien
    ]

    if request.method == 'POST' and form.validate():

        # Prüfen, ob der Gruppenlink bereits vorhanden ist
        vorhandene_gruppe = db.session.execute(
            db.select(GruppenLink).filter_by(link=form.gruppenlink.data)
        ).scalar()

        if vorhandene_gruppe is not None:
            flash('Dieser WhatsApp-Gruppenlink wurde bereits geteilt.', 'warning')
            return redirect(url_for('community.community_links'))


        gruppe = GruppenLink(
            name=form.gruppenname.data,
            link=form.gruppenlink.data,
            kategorie_id=form.kategorie.data,
            benutzer_id=aktueller_benutzer().id
        )

        db.session.add(gruppe)
        db.session.commit()

        flash('Die Gruppe wurde erfolgreich geteilt.', 'success')
    elif request.method == 'POST':
        for feld, fehlerliste in form.errors.items():
            for fehler in fehlerliste:
                flash(f'{feld}: {fehler}', 'warning')

    return redirect(url_for('community.community_links'))


# Eigenen WhatsApp-Gruppenlink löschen
@bp.route('/community/gruppen/<int:id>/loeschen', methods=['POST'])
@login_required
def gruppenLink_loeschen(id):
    gruppe = db.session.get(GruppenLink, id)

    if gruppe is None:
        abort(404)

    # Prüfen, ob der Gruppenlink dem angemeldeten Benutzer gehört
    if gruppe.benutzer_id != aktueller_benutzer().id:
        abort(403)

    form = CommunityLoeschenForm()

    if form.validate():
        db.session.delete(gruppe)
        db.session.commit()
        flash('Dein Gruppenlink wurde erfolgreich gelöscht.', 'success')
    else:
        flash('Der Gruppenlink konnte nicht gelöscht werden.', 'warning')

    return redirect(url_for('konto.profil'))



#======
# WhatsApp-Gruppen-Favoriten -- Gizem
#======

# Route für das Favorisieren von Gruppenlinks
@bp.route('/gruppenlinks/<int:id>/favorisieren', methods=['POST'])
@login_required
def gruppenLink_favorisieren(id):
    benutzer = aktueller_benutzer()
    form = FavoritForm()
    if form.validate():
        gruppenLink = db.session.get(GruppenLink, id)
        if gruppenLink is None:
            flash('Diesen Gruppenlink gibt es nicht.', 'warning')
            return redirect(url_for('community.community_links'))
        if gruppenLink.benutzer_id == benutzer.id:
            flash('Du kannst deinen eigenen Gruppenlink nicht favorisieren. Du findest eigene Gruppenlinks bereits in deinem Profil.', 'warning')
            return redirect (url_for('community.community_links'))
        benutzer.gruppenLink_favorisieren(gruppenLink)
        db.session.commit()
        flash('Gruppenlink gemerkt.','success')
        return redirect(url_for('community.community_links'))
    else:
        return redirect(url_for('community.community_links'))

# Route für das Entfavorisieren von Gruppenlinks
@bp.route('/gruppenlinks/<int:id>/entfavorisieren', methods=['POST'])
@login_required
def gruppenLink_entfavorisieren(id):
    benutzer = aktueller_benutzer()
    form = FavoritForm()

    # Weiterleitung abhängig davon, wo der Favorit entfernt wurde
    if request.form.get('quelle') == 'profil':
        zielseite = 'konto.profil'
    else:
        zielseite = 'community.community_links'

    if form.validate():
        gruppenLink = db.session.get(GruppenLink, id)

        if gruppenLink is None:
            flash('Diesen Gruppenlink gibt es nicht.', 'warning')
            return redirect(url_for(zielseite))

        benutzer.gruppenLink_entfavorisieren(gruppenLink)
        db.session.commit()
        flash('Gruppenlink aus deinen Favoriten entfernt.', 'success')
        return redirect(url_for(zielseite))
    else:
        return redirect(url_for(zielseite))
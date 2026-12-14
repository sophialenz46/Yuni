from db import Angebot, db, Studiengang, Modul, Benutzer, Guide, GuideAbschnitt, GuidePunkt, Fachbereich
from werkzeug.security import generate_password_hash
from db import Kategorie, Beitrag, Antwort, GruppenLink

#Beispieldaten für die Tabellen

#Amine: Studiengänge, Module, Demo-Benutzer Beispieldaten
def insert_base_data():
    studiengang1 = Studiengang(name='Wirtschaftsinformatik')
    studiengang2 = Studiengang(name='Business Administration')
    studiengang3 = Studiengang(name='Wirtschaftsrecht')
    studiengang4 = Studiengang(name='Bauingenieurwesen')
    studiengang5 = Studiengang(name='Gehobener Polizeivollzugsdienst')
    studiengang6 = Studiengang(name='Industrielle Elektrotechnik')
    studiengang7 = Studiengang(name='Informatik')
    studiengang8 = Studiengang(name='Öffentliche Verwaltung')
    studiengang9 = Studiengang(name='Maschinenbau')
    studiengang10 = Studiengang(name='Volkswirtschaftslehre')

# Seynabou: Fachbereiche für die Nachhilfe (jedes Modul gehört zu einem Fachbereich)
    fachbereich1 = Fachbereich(name='Informatik und Wirtschaftsinformatik')
    fachbereich2 = Fachbereich(name='Wirtschaft und Finanzen')
    fachbereich3 = Fachbereich(name='Ingenieurwesen und Bau')
    fachbereich4 = Fachbereich(name='Recht und Verwaltung')
    fachbereich5 = Fachbereich(name='Kriminalistik und Sicherheit')

    modul1 = Modul(name='Datenbanken', fachbereich=fachbereich1)
    modul2 = Modul(name='Programmierung', fachbereich=fachbereich1)
    modul3 = Modul(name='Statistik', fachbereich=fachbereich2)
    modul4 = Modul(name='Rechnungswesen', fachbereich=fachbereich2)
    modul5 = Modul(name='Statik der Baukonstruktionen', fachbereich=fachbereich3)
    modul6 = Modul(name='Baustoffkunde', fachbereich=fachbereich3)
    modul7 = Modul(name='Marketing', fachbereich=fachbereich2)
    modul8 = Modul(name='Kriminalistik', fachbereich=fachbereich5)
    modul9 = Modul(name='Strafrecht', fachbereich=fachbereich5)
    modul10 = Modul(name='Elektrotechnik', fachbereich=fachbereich3)
    modul11 = Modul(name='Elektrische Energietechnik', fachbereich=fachbereich3)
    modul12 = Modul(name='Allgemeines Verwaltungsrecht', fachbereich=fachbereich4)
    modul13 = Modul(name='Öffentliche Betriebswirtschaftslehre', fachbereich=fachbereich4)
    modul14 = Modul(name='Technische Mechanik', fachbereich=fachbereich3)
    modul15 = Modul(name='Konstruktion und Fertigung', fachbereich=fachbereich3)
    modul16 = Modul(name='Mikroökonomie', fachbereich=fachbereich2)
    modul17 = Modul(name='Makroökonomie', fachbereich=fachbereich2)
    modul18 = Modul(name='Betriebliche Informationssysteme', fachbereich=fachbereich1)
    modul19 = Modul(name='Bürgerliches Recht (BGB)', fachbereich=fachbereich4)
    modul20 = Modul(name='Handels- und Gesellschaftsrecht', fachbereich=fachbereich4)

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

    db.session.add_all([studiengang1, studiengang2, studiengang3, studiengang4, studiengang5,
                        studiengang6, studiengang7, studiengang8, studiengang9, studiengang10,
                        modul1, modul2, modul3, modul4, modul5, modul6, modul7, modul8, modul9, modul10,
                        modul11, modul12, modul13, modul14, modul15, modul16, modul17, modul18, modul19, modul20,
                        fachbereich1, fachbereich2, fachbereich3, fachbereich4, fachbereich5,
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
    name='Wirtschaftsinformatik - Lerngruppe',
    link='https://chat.whatsapp.com/KCET4XurBas4MDSX8wrISl',
    kategorie=kategorie1,
    benutzer=benutzer1
    )


    db.session.add_all([kategorie1, kategorie2, kategorie3,
                        beitrag1, beitrag2, antwort1,
                        gruppenLink1])


#Gizem: Guides, Guide Abschnitte und Guide Stichpunkte
def insert_guides():  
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
    #Punkte Ersti-Guide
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

    #Punkte Module & Prüfungen-Guide
    punkt20 = GuidePunkt(text='Lerngruppen: Finde frühzeitig Lerngruppen über das Yuni-Community-Feature und tritt WhatsApp Gruppen bei.')
    punkt21 = GuidePunkt(text='Vorbereitung und Nachbereitung von Vorlesungsinhalten: Man hört es immer wieder und es klingt vielleicht wie ein klischeehafter Ratschlag, aber die Vor- und Nachbereitung von Vorlesungen ist das Fundament für eine stressfreie(-re) Prüfungsphase. Neben Präsentationen und Projekten, die du parallel zum Klausurzeitraum bewältigen musst, wirst du kaum Zeit haben, um Vorlesungsinhalte von vor mehreren Wochen nachzuarbeiten.')
    punkt22 = GuidePunkt(text='Struktur während des Semesters: Erstelle dir einen wöchentlichen Lernplan, bei dem vor allem die Nachbereitung der Vorlesungsinhalte im Vordergrund steht. So kannst du dir unnötigen Stress in der Prüfungsphase ersparen. Setze dir wöchentliche Ziele, damit du immer auf dem aktuellsten Stand bleibst.')
    punkt23 = GuidePunkt(text='Lernorte: Die Bibliotheken der HWR Berlin haben leider keine besonders langen Öﬀnungszeiten. Dafür gibt es aber Gruppenräume, die du ohne Anmeldung nutzen kannst. Ein unterschätzter Lernort ist die Mensa: Nach 16 Uhr ist es dort meistens sehr ruhig und angenehm. Außerdem darfst du oﬃziell bis 22 Uhr in der Mensa bleiben.')
    punkt24 = GuidePunkt(text='Verschiedene Prüfungsformen: An der HWR liegt der Fokus stark auf der Praxis: Neben regulären Klausuren gibt es viele Präsentationen, Gruppenprojekte, mündliche Prüfungen und Hausarbeiten. Oft werden aber auch verschiedene Prüfungsformen innerhalb eines Moduls kombiniert (z. B. Klausur + Hausarbeit oder Klausur + Projekt).')
    punkt25 = GuidePunkt(text='Schreibzentrum: Das Schreibzentrum unterstützt Studierende beim Verfassen von Hausarbeiten und gibt Feedback zu wissenschaftlichen Texten. Es befindet sich am Campus Schöneberg im Haus E, Raum E 4.11. Wenige Studenten wissen, dass man dort Texte vor Abgabe intensiv besprechen und Feedback erhalten kann.')
    punkt26 = GuidePunkt(text='Hausarbeit Workshop im Studium Generale: Der Workshop richtet sich an Studierende, die sich kurz vor Abgabe ihrer Hausarbeit befinden. Der Fokus liegt auf Themen wie Struktur, Argumentation, sprachliche Präzision und Formalien.')
    punkt27 = GuidePunkt(text='Fachspezifische Zitierregeln: Einzelne Fachbereiche haben teilweise eigene Vorgaben für wissenschaftliche Arbeiten. Informiere dich über die Richtlinien deines Fachbereichs. Jeder Fachbereich hat aber in der Regel eigene Leitfäden zum Schreiben wissenschaftlicher Arbeiten, orientiere dich daran.')
    punkt28 = GuidePunkt(text='Gruppenarbeiten: Es ist leider oft Glückssache, mit wem man in einer Projektgruppe landet. Sorge daher frühzeitig für eine klare Struktur und Aufgabenverteilung. Scheue dich nicht davor die Lehrperson zu informieren, wenn einzelne Gruppenmitglieder nicht genug Verantwortung übernehmen.')
    punkt29 = GuidePunkt(text='Prüfungszeiträume: Diese unterscheiden sich je nach Fachbereich und stehen auf der HWR-Seite unter „Fristen und Termine“. Orientiere dich also nicht blind an den Prüfungszeiträumen von Kommillitonen aus anderen Fachbereichen.')
    punkt30 = GuidePunkt(text='Weihnachtspause: Für die Fachbereiche 1, 3 und 4 ist der Zeitraum vom 23.12.2026 bis zum 02.01.2027 vorlesungsfrei. Die Pause liegt immer kurz vor der Prüfungsphase – nutze die Zeit also idealerweise zum Aufholen und Nacharbeiten.')
    punkt31 = GuidePunkt(text='Abmeldephase: Diese Phase ist relativ kurz, also verpasse sie nicht! Nach Ablauf der Frist bist du fest im Kurs angemeldet, inklusive dazugehörige Prüfung.')
    punkt32 = GuidePunkt(text='Ummeldung auf B-Termin hat eine Frist: Die Fristen unterscheiden sich je nach Fachbereich. Es gibt es aber eine Frist dafür und du kannst dich nicht unmittelbar vor dem A-Termin ummelden – wer es zu spät merkt, kann nicht mehr wechseln!')
    punkt33 = GuidePunkt(text='Rückmeldungsfrist: Die Semestergebühren müssen innerhalb der Frist erfolgt sein. Bei Nichteinhaltung der Frist kann eine Versäumnisgebühr ca. 20 € anfallen und im schlimmsten Fall kann eine automatische Exmatrikulation die Folge sein, wenn du die Rückmeldefrist versäumst.')
    punkt34 = GuidePunkt(text='Tipp zur Organisation aller Fristen: Notiere dir bereits zum Semesterbeginn alle wichtigen Fristen und erstelle dir Erinnerungen auf deinem Handy!')
    punkt35 = GuidePunkt(text='Abgabe von Hausarbeiten und Klausurphasen: Die Abgabefristen von Hausarbeiten können oft in dieselbe Woche wie Klausuren fallen. Versuche daher Hausarbeiten am besten immer schon vor der Klausurphase fertigzustellen, bevor der eigentliche Klausurenstress beginnt.')   
    punkt36 = GuidePunkt(text='Fachstudienberatung deines Fachbereichs: Deine erste Anlaufstelle, wenn du mit Modulen, Prüfungen oder deinem Studienverlauf nicht weiterkommst. Sie ist eine der wichtigsten Anlaufstellen an der HWR.')
    punkt37 = GuidePunkt(text='Moodle-Kurse der Module: Hier findest du Vorlesungsfolien, Übungsaufgaben und wichtige Ankündigungen der Lehrenden. Bei Fragen zum Lernstoﬀ solltest du zuerst dort nachschauen.') 
    punkt38 = GuidePunkt(text='Bibliothek: Die Bibliotheken haben einen Bestand von mehr als 200.000 Medieneinheiten und ermöglichen über lizenzierte Datenbanken auch den Zugriﬀ auf elektronische Ressourcen – die sind vor allem praktisch beim Schreiben von Hausarbeiten, da du mit deinen HWR-Zugangsdaten viele kostenpflichtige Ressourcen kostenlos nutzen kannst.')
    punkt39 = GuidePunkt(text='Nachhilfe auf Yuni: Studierende aus höheren Semestern, die die gleichen Module wie du bereits absolviert haben, können dir Tipps und Tricks geben und dich mit individueller Nachhilfe unterstützen.')
    punkt40 = GuidePunkt(text='SPPS im Browser: als Studierender der HWR kannst du mit einer VPN-Verbindung IBM SPSS direkt im Webbrowser des HWR Netzes nutzen – das ist besonders praktisch für Statistik Module.')

    #Punkte Praktikum-Guide
    punkt41 = GuidePunkt(text='GOPraktikum: diese Plattform ist ein kostenloser Service der HWR, der Stellen für Praktika speziell für HWR-Studierende anzeigt')
    punkt42 = GuidePunkt(text='Stellenticket: ein spezielles Stellenportal der HWR mit deutschlandweiten und internationalen Angeboten von Unternehmen, Forschungseinrichtungen und Behörden')
    punkt43 = GuidePunkt(text='Liste früherer Praktikumsstellen: Am FB 1 gibt es in Moodle eine Liste mit bisherigen Praktikumsstellen – sehr praktisch für Inspiration bei der Unternehmesnsuche und um zu sehen, wo Kommilitonen bereits waren.')
    punkt44 = GuidePunkt(text='LinkedIn: LinkedIn ist super, um dich mit Kommilitonen zu vernetzen und zu schauen, wer wo bereits gearbeitet oder ein Pflichtpraktikum absolviert hat. So bewirbst dich nicht völlig blind, sondern siehst, ob bereits andere HWR-Studierende bei dem Unternehmen waren und welche Einstiegsmöglichkeiten sich dort bieten.')
    punkt45 = GuidePunkt(text='Career Day / Career Week: Hier kannst du Unternehmen persönlich kennenlernen, Fragen an HR-Recruiter stellen, deinen Lebenslauf überprüfen lassen und sogar kostenlos Bewerbungsfotos machen lassen.')
    punkt46 = GuidePunkt(text='Sprachzertifikat: über das Sprachzentrum der HWR kannst du kostenfrei UNIcert-Sprachzertifikate erwerben oder Sprachnachweise erhalten und für deine Bewerbungen einreichen. Solche Skills machen sich sehr gut im Lebenslauf!') 
    punkt47 = GuidePunkt(text='Anzahl der notwendigen Bewerbungen: Vergleiche dich nicht mit anderen, denn jeder Bewerbungsprozess ist individuell. Du solltest aber vorsichtshalber damit rechnen, dass es nicht sofort bei den ersten drei Bewerbungen klappt. Erfahrungsgemäß versenden viele Studierende ungefähr mindestens 50 Bewerbungen ab, bevor sie eine passende Stelle finden.')
    punkt48 = GuidePunkt(text='Tracking mit Notion: Eine praktische Möglichkeit, um deinen Bewerbungsprozess zu organisieren und im Blick zu behalten, ist die App „Notion“. Du kannst dir eine Tabellenansicht erstellen mit den Spalten „Firma und Stellenausschreibung“, „Status“, „Link zur Ausschreibung“ , „Bewerbungsdatum und Frist“ usw. und so deinen eigenen personalisierten Bewerbungstracker haben, der dir hilft den Überblick bei all den Bewerbungen zu behalten.')
    punkt49 = GuidePunkt(text='Wichtig – Rechtzeitig in S.A.M anmelden: am FB 1 läuft die Anmeldung der Praxisphase über bestimmte Abgaben in S.A.M. Viele Studierende denken, mit dem unterschriebenen Vertrag sei bereits alles erledigt. Ohne die oﬃzielle Anmeldung in S.A.M. kann das Praktikum jedoch nicht als Bestandteil deines Studiums anerkannt werden.')
    punkt50 = GuidePunkt(text='Typische Unterlagen (z.B. im FB 1): A n m e l d e b o g e n , Ve r t ra g , Aufgabenbeschreibung – alle Vordrucke findest du auf der Praktikumsseite deines Fachbereichs.')
    punkt51 = GuidePunkt(text='Praxisseminar: viele Studierende unterschätzen das Praxisseminar, das verpflichtend ist. Es ist ein Pflichtbestandteil, keine freiwillige Zusatzveranstaltung. Ohne die Teilnahme am Seminar erhälst du nicht die vollen Credits.')
    punkt52 = GuidePunkt(text='Kümmere dich rechtzeitig um dein Praktikum und um alle Formalitäten, die dazu gehören: Der Erhalt der Credits für das Pflichtpraktikum ist sehr wichtig. Wer sich nicht rechtzeitig um einen Pflichtpraktikumsplatz kümmert, kann sich unter Umständen auch nicht rechtzeitig zur Bachelorarbeit anmelden. Im schlimmsten Fall bedeutet das, ein ganzes Semester länger studieren zu müssen.')
    punkt53 = GuidePunkt(text='Dauer: Die Dauer ist je nach Studiengang unterschiedlich. Am FB 1 erstreckt sich das Praktikum in den meisten Studiengängen über ein ganzes Semester und dauert in der Regel fünf bis sechs Monate.')
    punkt54 = GuidePunkt(text='Praxisseminar: Neben der Vollzeit-Arbeit im Unternehmen ist diese Veranstaltung verpflichtend!')
    punkt55 = GuidePunkt(text='Terminkonflikte mit Unternehmen: Laut Praktikumsvertrag der HWR ist deine Praktikumsstelle dazu verpflichtet, dir die Teilnahme an Veranstaltungen der HWR zu ermöglichen. Merke dir das, falls sich deine Praktikumsstelle weigern sollte.')
    punkt56 = GuidePunkt(text='Notizen während des Praktikums: Das Unternehmen muss nach Ende des Praktikums in der Praktikumsbestätigung eintragen, in welchen Tätigkeitsbereichen du eingesetzt warst und welche Kompetenzen und Fähigkeiten du erlernt hast. Wenn du dir schon während des Praktikums regelmäßig Notizen machst, an welchen Aufgaben du konkret gearbeitet hast, kannst du deinem Betreuer am Ende eine übersichtliche Liste zur Verfügung stellen.')
    punkt57 = GuidePunkt(text='BAföG, Semesterticket und Praktikum: Informiere dich frühzeitig darüber, wie sich dein Praktikum um deine BAföG-Förderung steht. Bei einem Pflichtpraktikum wird deine Vergütung vollständig auf dein BAföG angerechnet – ohne Freibetrag.')
    punkt58 = GuidePunkt(text='Praktikum als Sprungbrett: Gute Werkstudentenjobs zu finden ist heutzutage nicht gerade einfach. Umso besser, wenn du dir nach einem erfolgreichen Praktikum im besten Fall einen Werkstudentenjob im gleichen Bereich sichern kannst. Außerdem finden viele Studierende während ihres Praktikums Ideen für ihre Bachelorarbeit oder schreiben ihre Bachelorarbeit sogar mit dem Unternehmen zusammen.')
    punkt59 = GuidePunkt(text='Eramus+ in Europa: Du hast die Möglichkeit über die HWR eine Erasmus+ Förderung zu beantragen. Damit kannst du ein Praktikum in Unternehmen im europäischen Ausland absolvieren. Die Förderung gilt für Pflicht- und freiwillige Praktika und erstreckt sich über einen Zeitraum von zwei bis zwölf Monaten.')  
    punkt60 = GuidePunkt(text='Außerhalb Europas: Die Erasmus+ Förderung gilt leider nicht für außerhalb Europas. Du hast hier aber andere Möglichkeit eine Förderung zu beantragen, wie beispielsweise das Auslands-BAföG oder PROMOS.')
    punkt61 = GuidePunkt(text='Auslandspraktikum früh planen: Ein Auslandspraktikum braucht wesentlich mehr Vorlauf als ein Praktikum in Berlin. Bewirb dich daher rechtzeitig und entscheide dich, ob deine Praktikumsplatzvermittlung beispielsweise über eine Organisation erfolgen soll. Auch Bürokratie kostet viel Zeit, vor allem beim Erasmus+. Daher solltest du dich frühzeitig um alle Unterschriften und Nachweise kümmern.')    

    #Punkte Bachelor- & Masterarbeit-Guide
    punkt62 = GuidePunkt(text='Früh Kontakt aufnehmen: Nicht alle Betreuende übernehmen jedes Thema. Die Zusage hängt häufig davon ab, ob dein Thema zu den jeweiligen fachlichen Schwerpunkten passt.')
    punkt63 = GuidePunkt(text='Merkblätter der Dozierenden lesen: Viele Professoren stellen auf ihrer HWR-Seite eigene Merkblätter mit Infos zu ihren Erwartungen und Informationen zur Betreuung von Abschlussarbeiten zur Verfügung. Bevor du erste Mails abschickst, kannst du dir über diese Merkblätter erste Eindrücke verschaﬀen.')
    punkt64 = GuidePunkt(text='Alte Abschlussarbeiten ansehen: Die Bibliothek bietet dir Zugriﬀ auf alte Bachelor- und Masterarbeiten von anderen HWR-Studierenden. Zudem gibt es auch digitale Abschlussarbeiten auf dem OPUS-Publikationsserver. Das Durchsehen älterer Abschlussarbeiten kann dir wertvolle Inspiration für deine eigene Themenfindung liefern.')
    punkt65 = GuidePunkt(text='Thema aus dem Praktikum: Viele Studierende schreiben über Themen aus dem Praktikum. Überlege daher, ob du während deines Praktikums interessante Einblicke gewonnen oder Bereiche kennengelernt hast, die sich für deine Abschlussarbeit eignen könnten.')
    punkt66 = GuidePunkt(text='Vorlaufzeit: Viele Betreuende empfehlen, bereits ein bis zwei Semester im Voraus Kontakt aufzunehmen, um Einzelheiten wie z. B. Informationen zum Exposé zu klären.')
    punkt67 = GuidePunkt(text='Zulassungsvoraussetzungen prüfen: Meist müssen bestimmte Module bestanden sein. Beispielsweise setzt der FB 3 das Bestehen der Module 1 bis 25 voraus. Das heißt, dass es nicht ausreicht, sich laut Musterstudienplan im vorgesehenen Semester für die Abschlussarbeit zu befinden. Du musst eine bestimmte Anzahl an Credits erreicht haben, um dich für die Bachelorarbeit anmelden zu können.')
    punkt68 = GuidePunkt(text='Praktikum unbedingt rechtzeitig abgeschlossen haben: Am FB 1 gelten die 29 Credits als sehr wichtig für die Anmeldung der Abschlussarbeit – zögere die Praktikumsbestätigung nicht hinaus.')
    punkt69 = GuidePunkt(text='Zweitgutachter suchen: Meistens brauchst du zwei Gutachter und einer der beiden muss eine Professur an der HWR haben. Eine fachliche Nähe zum Thema ist hilfreich, aber nicht zwingend notwendig – der Zweitgutachter muss also nicht zwingend aus dem Fachgebiet deiner Abschlussarbeit ausgewählt werden.')
    punkt70 = GuidePunkt(text='Bearbeitungszeit ist fachbereichspezifisch: In vielen Bachelorstudiengängen, beispielsweise im FB 3 oder Wirtschaftsinformatik B.A., beträgt die Bearbeitungszeit drei Monate. In anderen Fachbereichen sind es vier Monate, wie beispielsweise im FB 1. Im Abendstudium hingegen kann die Bearbeitungszeit fünf Monate betragen. Informiere dich hier also genau über die Regelungen in deinem Fachbereich.')
    punkt71 = GuidePunkt(text='Verlängerung der Frist: Je nach Fachbereich und Prüfungsordnung beträgt die maximale Verlängerung in der Regel 14 Tage (z. B. im FB 1) oder bis zu einen Monat (z. B. im FB 3 und FB 4). Der Antrag muss unbedingt vor dem regulären Abgabetermin beim Studienbüro eingereicht werden und es ist ein oﬃzieller Nachweis erforderlich (z. B. ein ärztliches Attest).')
    punkt72 = GuidePunkt(text='Schreibzentrum der HWR: das „Schreibzentrum“ der HWR unterstützt dich bei Hausarbeiten, Bachelorarbeiten und Masterarbeiten und gibt regelmäßiges Feedback zu Texten. Es befindet sich am Campus Schöneberg im Haus E, Raum E 4.11. Das Schreibzentrum hat auch einen eigenen Moodle-Kurs, in den du dich einschreiben kannst.')
    punkt73 = GuidePunkt(text='Schreibgruppe im Zwei-Wochen-Rhythmus für Abschlussarbeiten im Studium Generale: Die Schreibgruppe für Abschlussarbeiten richtet sich an Studierende aus allen Fachbereichen. Du triﬀst dich an insgesamt acht Terminen im Zwei-Wochen-Rhytmus am Campus Schöneberg und hast dort die Möglichkeit individuelle Unterstützung für deine Probleme in der Schreibphase zu bekommen.')
    punkt74 = GuidePunkt(text='Eigener Arbeitsplatz in der Bibliothek: Für Abschlussarbeiten kannst du in der Bibliothek am Campus Schöneberg Carrels reservieren.')
    punkt75 = GuidePunkt(text='Citavi: Nutze mit deinen HWR-Daten kostenfrei Citavi und lege alle Quellen von Anfang an in Citavi an, nicht erst am Ende.')
    punkt76 = GuidePunkt(text='Psychologische Beratung: Die Schreibphase der Abschlussarbeit ist stressig und kräftezehrend. Sich Unterstützung zu suchen, ist kein Tabu. Solche Angebote gibt es für genau solche anspruchsvollen Phasen. Die Psychologische Beratung der HWR bietet dir Hilfe in Form von persönlichen Gesprächen, Online-Selbsthilfe-Kits oder verschiedenen Veranstaltungen an.')
    punkt77 = GuidePunkt(text='Community-Feature von Yuni: Stelle Fragen in unserem Community Forum oder stöbere im Forum, vielleicht hatten andere Kommilitonen bereits ähnliche Probleme und haben dort eine Lösung finden können!')
    punkt78 = GuidePunkt(text='Deine Arbeit kann in die Bibliothek kommen: Hast du für deine Abschlussarbeit eine 1,7 oder eine noch bessere Note erhalten, dann kann sie mit deiner Zustimmung als Open-Access-Publikation veröﬀentlicht werden.')
    punkt79 = GuidePunkt(text='Arbeit selbst veröﬀentlichen: Du kannst deine bestandene Abschlussarbeit auch selbst über den OPUS-Publikationsserver der HWR zusammen mit der digital ausgefüllten Deposit-Lizenz veröﬀentlichen. Alternativ kannst du deine Abschlussarbeit auch als Printexemplar abgeben.')
    punkt80 = GuidePunkt(text='Sperrvermerk bei strengvertraulichen Unternehmensdaten: Wenn du deine Abschlussarbeit mit einem Unternehmen zusammen geschrieben hast und dabei mit strengvertraulichen Unternehmensdaten arbeitest, solltest du beim Prüfungsamt einen Sperrvermerk beantragen, damit deine Arbeit nach Abgabe nicht online veröﬀentlicht wird.')
    punkt81 = GuidePunkt(text='Daten rechtzeitig sichern: Nach deiner Exmatrikulation endet dein Zugang zu Microsoft 365 und OneDrive. Speichere deine Arbeit und all deine Daten vorher an einem anderen Speicherort!')
    punkt82 = GuidePunkt(text='Alumni-Portal: Die Registrierung ist kostenlos und du profitierst von Einladungen zu diversen Events und vor allem durch die persönliche Unterstützung durch das Alumni-Management bei Networking-Anfragen.')
    punkt83 = GuidePunkt(text='Career-Service: Der Career-Service der HWR unterstützt Absolventen gezielt beim Berufseinstieg. Diverse Formate wie „Career Lunchbreak“, „Alumni Talks“, der „Career Day“ können dir nach Abgabe deiner Abschlussarbeit einen leichteren Berufseinstieg ermöglichen.')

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

    #Punkte den Abschnitten zuordnen, indem das Attribut GuideAbschnitt.punkte gefüllt wird.
    #Ersti-Guide Abschnitt 1
    abschnitt1.punkte.append(punkt1)
    abschnitt1.punkte.append(punkt2)
    abschnitt1.punkte.append(punkt3)
    abschnitt1.punkte.append(punkt4)

    #Ersti-Guide Abschnitt 2
    abschnitt2.punkte.append(punkt5)
    abschnitt2.punkte.append(punkt6)
    abschnitt2.punkte.append(punkt7)
    abschnitt2.punkte.append(punkt8)
    abschnitt2.punkte.append(punkt9)

    #Ersti-Guide Abschnitt 3
    abschnitt3.punkte.append(punkt10)
    abschnitt3.punkte.append(punkt11)
    abschnitt3.punkte.append(punkt12)
    abschnitt3.punkte.append(punkt13)
    abschnitt3.punkte.append(punkt14)

    #Ersti-Guide Abschnitt 4
    abschnitt4.punkte.append(punkt15)
    abschnitt4.punkte.append(punkt16)
    abschnitt4.punkte.append(punkt17)
    abschnitt4.punkte.append(punkt18)
    abschnitt4.punkte.append(punkt19)

    #Module & Prüfungen-Guide Abschnitt 1
    abschnitt5.punkte.append(punkt20)
    abschnitt5.punkte.append(punkt21)
    abschnitt5.punkte.append(punkt22)
    abschnitt5.punkte.append(punkt23)

    #Module & Prüfungen-Guide Abschnitt 2
    abschnitt6.punkte.append(punkt24)
    abschnitt6.punkte.append(punkt25)
    abschnitt6.punkte.append(punkt26)
    abschnitt6.punkte.append(punkt27)
    abschnitt6.punkte.append(punkt28)

    #Module & Prüfungen-Guide Abschnitt 3
    abschnitt7.punkte.append(punkt29)
    abschnitt7.punkte.append(punkt30)
    abschnitt7.punkte.append(punkt31)
    abschnitt7.punkte.append(punkt32)
    abschnitt7.punkte.append(punkt33)
    abschnitt7.punkte.append(punkt34)
    abschnitt7.punkte.append(punkt35)

    #Module & Prüfungen-Guide Abschnitt 4
    abschnitt8.punkte.append(punkt36)
    abschnitt8.punkte.append(punkt37)
    abschnitt8.punkte.append(punkt38)
    abschnitt8.punkte.append(punkt39)
    abschnitt8.punkte.append(punkt40)

    #Praktikum-Guide Abschnitt 1
    abschnitt9.punkte.append(punkt41)
    abschnitt9.punkte.append(punkt42)
    abschnitt9.punkte.append(punkt43)
    abschnitt9.punkte.append(punkt44)

    #Praktikum-Guide Abschnitt 2
    abschnitt10.punkte.append(punkt45)
    abschnitt10.punkte.append(punkt46)
    abschnitt10.punkte.append(punkt47)
    abschnitt10.punkte.append(punkt48)

    #Praktikum-Guide Abschnitt 3
    abschnitt11.punkte.append(punkt49)
    abschnitt11.punkte.append(punkt50)
    abschnitt11.punkte.append(punkt51)
    abschnitt11.punkte.append(punkt52)

    #Praktikum-Guide Abschnitt 4
    abschnitt12.punkte.append(punkt53)
    abschnitt12.punkte.append(punkt54)
    abschnitt12.punkte.append(punkt55)
    abschnitt12.punkte.append(punkt56)
    abschnitt12.punkte.append(punkt57)
    abschnitt12.punkte.append(punkt58)
    abschnitt12.punkte.append(punkt59)
    abschnitt12.punkte.append(punkt60)
    abschnitt12.punkte.append(punkt61)

    #Bachelor- & Masterarbeit-Guide Abschnitt 1
    abschnitt13.punkte.append(punkt62)
    abschnitt13.punkte.append(punkt63)
    abschnitt13.punkte.append(punkt64)
    abschnitt13.punkte.append(punkt65)
    abschnitt13.punkte.append(punkt66)

    #Bachelor- & Masterarbeit-Guide Abschnitt 2
    abschnitt14.punkte.append(punkt67)
    abschnitt14.punkte.append(punkt68)
    abschnitt14.punkte.append(punkt69)
    abschnitt14.punkte.append(punkt70)
    abschnitt14.punkte.append(punkt71)
    
    #Bachelor- & Masterarbeit-Guide Abschnitt 3
    abschnitt15.punkte.append(punkt72)
    abschnitt15.punkte.append(punkt73)
    abschnitt15.punkte.append(punkt74)
    abschnitt15.punkte.append(punkt75)
    abschnitt15.punkte.append(punkt76)
    abschnitt15.punkte.append(punkt77)

    #Bachelor- & Masterarbeit-Guide Abschnitt 4
    abschnitt16.punkte.append(punkt78)
    abschnitt16.punkte.append(punkt79)
    abschnitt16.punkte.append(punkt80)
    abschnitt16.punkte.append(punkt81)
    abschnitt16.punkte.append(punkt82)
    abschnitt16.punkte.append(punkt83)

    db.session.add_all([guide1, guide2, guide3, guide4,
                        abschnitt1, abschnitt2, abschnitt3, abschnitt4,
                        abschnitt5, abschnitt6, abschnitt7, abschnitt8,
                        abschnitt9, abschnitt10, abschnitt11, abschnitt12,
                        abschnitt13, abschnitt14, abschnitt15, abschnitt16,
                        punkt1, punkt2, punkt3, punkt4, punkt5, punkt6, punkt7, punkt8, punkt9, punkt10,
                        punkt11, punkt12, punkt13, punkt14, punkt15, punkt16, punkt17, punkt18, punkt19, punkt20,
                        punkt21, punkt22, punkt23, punkt24, punkt25, punkt26, punkt27, punkt28, punkt29, punkt30,
                        punkt31, punkt32, punkt33, punkt34, punkt35, punkt36, punkt37, punkt38, punkt39, punkt40,
                        punkt41, punkt42, punkt43, punkt44, punkt45, punkt46, punkt47, punkt48, punkt49, punkt50,
                        punkt51, punkt52, punkt53, punkt54, punkt55, punkt56, punkt57, punkt58, punkt59, punkt60,
                        punkt61, punkt62, punkt63, punkt64, punkt65, punkt66, punkt67, punkt68, punkt69, punkt70,
                        punkt71, punkt72, punkt73, punkt74, punkt75, punkt76, punkt77, punkt78, punkt79, punkt80,
                        punkt81, punkt82, punkt83])




#Seynabou: Beispieldaten für Nachhilfeangebote
def insert_nachhilfe():

    # Hilfsfunktion: vorhandenen Eintrag über seinen Namen abrufen
    # (Studiengänge, Module und Fachbereiche legt insert_base_data() an)
    def nach_name(tabelle, name):
        return db.session.execute(db.select(tabelle).filter_by(name=name)).scalars().one()

    benutzer2 = Benutzer(
        benutzername='maxeline.m',
        vorname='Maxeline',
        nachname='Musterline',
        email='maxeline.musterline@stud.hwr-berlin.de',
        passwort_hash=generate_password_hash('maxeline1234'),
        studiengang=nach_name(Studiengang, 'Informatik'),
    )

    # Angebot mit Modul, online, Studiengang sichtbar
    angebot1 = Angebot(
        benutzer=benutzer2,
        titel='Python für Anfänger',
        beschreibung='Ich erkläre dir die Grundlagen von Python: Variablen, Schleifen, Funktionen und Listen. '
                     'Wir üben gemeinsam an Aufgaben aus der Vorlesung.',
        lernformat='online',
        preis=15.0,
        modul=nach_name(Modul, 'Programmierung'),
        studiengang=benutzer2.studiengang,
        studiengang_anzeigen=True,
    )

    # Angebot mit Modul, in Präsenz, Studiengang ausgeblendet
    angebot2 = Angebot(
        benutzer=benutzer2,
        titel='BGB-Klausurvorbereitung mit Fallbearbeitung',
        beschreibung='Wir lösen typische Klausurfälle im Gutachtenstil und wiederholen die wichtigsten '
                     'Anspruchsgrundlagen. Treffen in der Bibliothek am Campus Schöneberg.',
        lernformat='praesenz',
        preis=20.0,
        modul=nach_name(Modul, 'Bürgerliches Recht (BGB)'),
        studiengang=benutzer2.studiengang,
        studiengang_anzeigen=False,
    )

    # Angebot ohne Modul, nur mit Fachbereich, online und in Präsenz
    angebot3 = Angebot(
        benutzer=benutzer2,
        titel='Mathe-Grundlagen für Wirtschaftsstudiengänge',
        beschreibung='Prozentrechnung, Funktionen und Ableitungen verständlich erklärt, '
                     'mit Übungsaufgaben zur Vorbereitung auf Statistik und Mikroökonomie.',
        lernformat='both',
        preis=12.5,
        fachbereich=nach_name(Fachbereich, 'Wirtschaft und Finanzen'),
        studiengang=benutzer2.studiengang,
        studiengang_anzeigen=True,
    )

    db.session.add_all([benutzer2, angebot1, angebot2, angebot3])
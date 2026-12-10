[← Documentation Home](README.md)

# Value Proposition

## Target Users and Their Problems
Unsere Plattform richtet sich an Studierende der Hochschule für Wirtschaft und Recht Berlin (HWR). Sie soll Studierende miteinander vernetzen und die gegenseitige Unterstützung im Studienalltag erleichtern.

### Grundlage der Product Discovery
Zur Untersuchung der Bedürfnisse und Herausforderungen unserer Zielgruppe wurde eine anonyme Online-Umfrage unter 40 Studierenden der HWR Berlin durchgeführt. Die Ergebnisse dienen als Grundlage für die weitere Entwicklung unserer Plattform Yuni.

Die Umfrage und ihre Ergebnisse sind in der Product Discovery unter [Target Users and Their Problems](product-discovery/02-users-problems.md) dokumentiert.

### Demand Side: Studierende, die Unterstützung suchen
Zur Nachfrageseite gehören Studierende aller Semester, insbesondere Erstsemester, die Unterstützung bei ihrem Studium benötigen. Gerade zu Beginn des Studiums fällt es vielen Studenten schwer, sich im Hochschulalltag zurechtzufinden sowie geeignete Nachhilfe zu finden, die genau den Anforderungen des Moduls entsprechen. Die Idee ist, dass Studenten aus höheren Semestern die Nachhilfe in diesen Modulen anbieten. Es entsteht ein Austausch zwischen den Studenten aus derselben Hochschule.

### Supply Side: Studierende, die Unterstützung anbieten
Zur Angebotsseite gehören Studierende der HWR, die bereits Erfahrungen im Studium gesammelt haben und ihr Wissen mit anderen teilen möchten. Diese Studierenden können beispielsweise Nachhilfe in Modulen anbieten, Fragen beantworten oder hilfreiche Erfahrungen und Informationen weitergeben. Gleichzeitig bietet die Plattform die Möglichkeit für Studenten neben dem Studium Geld zu verdienen.

## Our Platform Solution
Wir entwickeln eine zentrale Webplattform von Studierenden für Studierende der HWR Berlin. Die Plattform verbindet Studierende, die Unterstützung suchen, mit Studierenden, die Nachhilfe, Wissen oder Erfahrungen anbieten. Unser Ziel ist es, die Bereiche Nachhilfevermittlung, Community und Studienorganisation auf einer gemeinsamen Plattform zusammenzuführen.

Yuni ist ausschließlich für Studierende der HWR Berlin gedacht. Die Registrierung erfolgt mit der HWR-E-Mail-Adresse (`@stud.hwr-berlin.de`). Ohne Anmeldung sind nur die Startseite sowie Anmeldung und Registrierung erreichbar; alle Funktionen stehen erst nach dem Login zur Verfügung (siehe [DD-08](design-decisions/dd-08.md)).

**Unsere drei Kernfunktionen umfassen:**

**1. Nachhilfe anbieten und suchen:** Studierende können Nachhilfeangebote veröffentlichen und über die Such- und Filterfunktion passende Unterstützung finden. Die Angebotsseite erstellt die Nachhilfeangebote, während die Nachfrageseite aktiv nach passenden Angeboten sucht. Dazu kombinieren Studierende eine Freitextsuche mit Filtern nach Kategorie, Studiengang, Modul, Lernformat und Preis (siehe [DD-03](design-decisions/dd-03.md)). Die Kontaktaufnahme erfolgt per E-Mail außerhalb von Yuni (siehe [DD-02](design-decisions/dd-02.md)). Eigene Angebote können Nachhilfegebende später deaktivieren oder löschen (siehe [DD-06](design-decisions/dd-06.md)). Eigene Nachhilfegesuche zu veröffentlichen, haben wir getestet und vorerst zurückgestellt; wer kein passendes Angebot findet, kann in den WhatsApp-Gruppen des Community-Bereichs nachfragen (siehe [DD-04](design-decisions/dd-04.md)).

**2. Studien-Guides:** Die Plattform stellt PDF-Dokumente mit hilfreichen Informationen und Orientierungshilfen für verschiedene Studienphasen bereit. Diese sollen Studierenden insbesondere zu Beginn ihres Studiums helfen, sich im Hochschulalltag zurechtzufinden. Die Guides können direkt auf der Plattform eingesehen und heruntergeladen werden.

**3. Community und Austausch:** Studierende können sich über ein Community-Forum und eine Übersicht relevanter WhatsApp-Gruppen miteinander vernetzen. Im Forum können sie eigene Fragen stellen, Erfahrungen austauschen und auf Beiträge anderer Studierender antworten. Zusätzlich können sie passende WhatsApp-Gruppen für ihren Studiengang oder einzelne Module finden und eigene Gruppen-Links teilen. Im Unterschied zu den Studien-Guides steht hier der direkte und interaktive Austausch zwischen Studierenden im Mittelpunkt.

### Solution for the Demand Side
Studierende, die Unterstützung suchen, erhalten eine zentrale Anlaufstelle für ihre Fragen und Bedürfnisse. 
Über die Nachhilfevermittlung können sie passende Angebote anderer Studierende finden und die Nachhilfegebenden per E-Mail kontaktieren. Finden sie kein passendes Angebot, können sie in den WhatsApp-Gruppen ihres Studiengangs oder Moduls nachfragen. Zusätzlich bieten Studien-Guides Orientierung zu wichtigen Themen des Hochschulalltags. Über das Community-Forum und die WhatsApp-Gruppen können Studierende Fragen stellen, Erfahrungen austauschen und neue Kontakte knüpfen.

### Solution for the Supply Side
Studierende, die Unterstützung anbieten möchten, erhalten die Möglichkeit, ihr Wissen und ihre Erfahrungen mit anderen zu teilen. Über die Nachhilfevermittlung können sie eigene Angebote veröffentlichen und von suchenden Studierenden gefunden werden. Ihre Angebote können sie jederzeit deaktivieren, wenn sie vorübergehend keine Kapazitäten haben, und später wieder aktivieren oder endgültig löschen. Durch die Nachhilfe entsteht eine Möglichkeit, andere Studierende zu unterstützen und gegebenenfalls neben dem Studium Geld zu verdienen. Auch über das Community-Forum können erfahrene Studierende ihr Wissen weitergeben und Fragen beantworten.

## Happy Paths
Erstsemester Studierende suchen nach Orientierung, da Sie neu an der Hochschule sind. Erfahrene Studierende berichten von ihren Erfahrungen, dadurch entsteht ein Austausch zwischen Studenten derselben Hochschule. Hinzu kommt das Angebot der Nachhilfe von Studierenden die bereits Module erfolgreich absolviert haben, sowie die Nachfrage von Studierenden die in diesen Modulen eine Prüfung oder Prüfungsleistung absolvieren und dabei Nachfragen oder Hilfe benötigen. 

### Demand-Side Happy Path
Ausgangssituation: Eine Erstsemesterstudentin der HWR hat Schwierigkeiten in einem Modul und sucht nach geeigneter Nachhilfe.

1. Die Studentin öffnet die Webplattform, meldet sich mit ihrer HWR-E-Mail-Adresse an und erhält auf der Willkommensseite einen Überblick über die verfügbaren Funktionen.
2. Sie navigiert zum Bereich „Nachhilfe suchen“ findet eine Vorauswahl aus den neusten Angeboten. Sie filtert die Angebote nach ihrem Studiengang und Modul.
3. Sie entscheidet sich für ein Angebot, das zu ihrem Unterstützungsbedarf passt.
4. Über den Button „E-Mail senden“ kontaktiert sie die nachhilfegebende Person. Alternativ nutzt Sie die auf der Plattform angegebene E-Mail Adresse, um die nachhilfegebende Person zu kontaktieren. Beide Studierenden stimmen einen Termin und die weiteren Einzelheiten per E-Mail ab.
5. Die Studentin nimmt die vereinbarte Nachhilfe in Anspruch und erhält Hilfe bei ihren fachlichen Schwierigkeiten.
6. Die Studentin findet über die Plattform passende Unterstützung und kann ihre Schwierigkeiten im Studium gezielt angehen.

### Supply-Side Happy Path
Ausgangssituation: Ein Student aus einem höheren Semester möchte sein Wissen in einem bestimmten Modul weitergeben und Nachhilfe anbieten.

1. Der Student öffnet die Webplattform und meldet sich mit seiner HWR-E-Mail-Adresse an und navigiert zum Bereich „Nachhilfe anbieten“.
2. Er gibt Titel, Beschreibung, Lernformat und Stundenpreis seines Angebots ein. Sein Studiengang wird automatisch übernommen und kann auf Wunsch ausgeblendet werden.
3. Er veröffentlicht sein Nachhilfeangebot auf der Plattform.
4. Eine Studentin entdeckt das Angebot und kontaktiert ihn per E-Mail. Beide besprechen den Unterstützungsbedarf und vereinbaren einen Termin.
5. Der Student unterstützt die Studentin beim Verständnis der Lerninhalte.
6. Der Student kann sein Wissen weitergeben, andere Studierende unterstützen und gegebenenfalls durch die Nachhilfe Geld verdienen.
7. Hat er vorübergehend keine Zeit mehr, deaktiviert er sein Angebot, sodass es nicht mehr in der Suche erscheint.

# Initial Target Scope

## 1. Startseite (vor Anmeldung/Registrierung):
Die Startseite stellt die Plattform Yuni und ihre drei Kernfunktionen vor: Nachhilfe, Studien-Guides und Community. Studierende können sich hier mit ihrer Hochschul-Email-Adresse registrieren oder anmelden. 

![Yuni Startseite](./assets/images/ScreenStartseite.jpeg)

## 2. Willkommensseite (nach Anmeldung/Registrierung): 
Nach der Anmeldung gelangen Studierende auf ihre personalisierte Startseite. Von hier aus können sie direkt auf die Bereiche Nachhilfe, Studien-Guides und Community zugreifen.

![Yuni Startseite](./assets/images/ScreenWelcome.jpeg)

## 3. Nachhilfe finden:
Studierende können nach passenden Nachhilfeangeboten suchen und diese nach Studiengang, Modul, Lernformat und Preis filtern. Die verfügbaren Angebote werden übersichtlich dargestellt und können favorisiert werden. 

![Yuni Nachhilfe suchen](./assets/images/ScreenNachhilfeFinden.jpeg)

## 4. Nachhilfe anbieten: 
Studierende können auch eigene Nachhilfeangebote erstellen und veröffentlichen. Dafür geben sie unter anderem das Modul, Lernformat, Stundenpreis und eine Beschreibung an. 

![Yuni Nachhilfe anbieten](./assets/images/ScreenNachhilfeAnbieten.jpeg)

## 5. Guides: 
Die Guides bieten strukturierte Informationen, Checklisten und praktische Orientierungshilfen für verschiedene Studienphasen. Im Gegensatz zur interaktiven Community stehen hier __fertig aufbereitete Informationsmaterialien__ im Vordergrund, die eingesehen und als PDF heruntergeladen werden können.

![Yuni GuidesScreen](./assets/images/ScreenGuides.jpeg)

## 6. Community - Gruppen-Links:
Im Community-Bereich können Studierende passende WhatsApp-Gruppen für ihren Studiengang oder einzelne Module entdecken. Zusätzlich können sie eigene Gruppen-Links teilen und interessante Gruppen als Favoriten speichern. 

![Yuni CommunityScreen1](./assets/images/ScreenCommunity1.jpeg)

## 7. Community - Forum:
Das Community Forum ermöglicht Studierenden, Fragen und Anliegen zu teilen und sich über studienbezognene Themen auszutauschen. Bestehende Diskussionen können eingesehen und interessante Beiträge als Favoriten gespeichert werden.

![Yuni CommunityScreen2](./assets/images/ScreenCommunity2.jpeg)

## 8. Mein Profil: 
Im persönlichen Profil können Studierende ihre Kontoinformationen einsehen, Einstellungen verwalten und sich abmelden. Außerdem werden hier gespeicherte Nachhilfe Angebote und Community-Beiträge gesammelt angezeigt. 

![Yuni MeinProfil](./assets/images/ScreenMeinProfil.jpeg)

**Hinweis:** Der erste UI-Entwurf wurde mit Proto.io erstellt und im Nachhinein mit KI überarbeitet. Siehe AI Directory Seynabou-Mbaye.md.


## Änderungen seit dem Initial Target Scope

| Bereich | Initial Target Scope | Aktueller Stand | Grund |
|---|---|---|---|
| Zugang | Startseite mit Registrierung per Hochschul-E-Mail | Alle Funktionen nur nach Login; Registrierung nur mit `@stud.hwr-berlin.de` | [DD-08](design-decisions/dd-08.md) |
| Nachhilfe – Kontakt | nicht festgelegt | Kontakt per E-Mail außerhalb von Yuni | [DD-02](design-decisions/dd-02.md) |
| Nachhilfe – Gesuche | nicht vorgesehen | getestet und vorerst zurückgestellt | [DD-04](design-decisions/dd-04.md) |
| Nachhilfe – eigene Angebote | nicht vorgesehen | deaktivieren (Soft Delete) und löschen | [DD-06](design-decisions/dd-06.md) |
| Community | Forum und Gruppen-Links | Forum statt Echtzeit-Chat | [DD-05](design-decisions/dd-05.md) |
| Favoriten | Angebote, Gruppen und Beiträge favorisieren | *in progress* | |


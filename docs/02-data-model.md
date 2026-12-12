[← Documentation Home](README.md)

# Data Model

## Overview

Das Datenmodell von Yuni bildet die Grundlage für den Informationsaustausch und die Vernetzung von Studierenden. In der relationalen Datenbank werden Benutzerkonten, Studiengänge, Module, Fachbereiche, Kategorien, Beiträge, Antworten, Gruppenlinks, Nachhilfeangebote, Studienguides und Favoriten gespeichert. Die einzelnen Tabellen werden über Primär- und Fremdschlüssel miteinander verknüpft.

Die Entwicklung des Datenmodells erfolgte entsprechend dem Prinzip des Vertical Feature Ownership. Jedes Gruppenmitglied war für die Modellierung und Implementierung der für sein jeweiliges Feature erforderlichen Tabellen verantwortlich. Diese wurden anschließend zu einem gemeinsamen Datenmodell zusammengeführt.

## Entity-Relationship Diagram

Das folgende Entity-Relationship-Diagramm (ERD) visualisiert die Struktur der Datenbank und stellt die Entitäten, ihre Attribute, Primär- und Fremdschlüssel sowie die Beziehungen zwischen den Entitäten dar.

```mermaid 

erDiagram

direction TB

    Benutzer ||--o{ Beitrag : erstellt
    Kategorie ||--o{ Beitrag : beinhaltet

    Benutzer ||--o{ Antwort : schreibt
    Beitrag ||--o{ Antwort : erhaelt

    Benutzer ||--o{ GruppenLink : erstellt
    Kategorie ||--o{ GruppenLink : beinhaltet

    Studiengang ||--o{ Benutzer : hat

    Benutzer ||--o{ Angebot : erstellt
    Modul |o--o{ Angebot : zugeordnet
    Studiengang |o--o{ Angebot : zugeordnet
    Fachbereich |o--o{ Angebot : zugeordnet

    Fachbereich |o--o{ Modul : zugeordnet

    Guide ||--o{ GuideAbschnitt : beinhaltet
    GuideAbschnitt ||--o{ GuidePunkt : beinhaltet

    Benutzer ||--o{ benutzer_gruppenLink : favorisiert
    GruppenLink ||--o{ benutzer_gruppenLink : gespeichert

    Benutzer ||--o{ benutzer_angebot : favorisiert
    Angebot ||--o{ benutzer_angebot : gespeichert

    Benutzer ||--o{ benutzer_beitrag : favorisiert
    Beitrag ||--o{ benutzer_beitrag : gespeichert

    Beitrag {
        int id PK
        int kategorie_id FK
        text text
        datetime erstellt_am
        int benutzer_id FK
    }

    Antwort {
        int id PK
        text text
        datetime erstellt_am
        int beitrag_id FK
        int benutzer_id FK
    }

    GruppenLink {
        int id PK
        string link UK
        int kategorie_id FK
        int benutzer_id FK
        string name
    }

    Kategorie {
        int id PK
        string name UK
    }

    Studiengang {
        int id PK
        string name UK
    }

    Modul {
        int id PK
        string name
        int fachbereich_id FK
    }

    Benutzer {
        int id PK
        string benutzername UK
        string vorname
        string nachname
        string email UK
        string passwort_hash
        string hochschule
        int studiengang_id FK
        datetime erstellt_am
    }

    Angebot {
        int id PK
        int benutzer_id FK
        string titel
        text beschreibung
        string lernformat
        float preis
        boolean aktiv
        int modul_id FK
        int studiengang_id FK
        datetime erstellt_am
        boolean studiengang_anzeigen
        int fachbereich_id FK
    }

    Fachbereich {
        int id PK
        string name UK
    }

    GuideAbschnitt {
        int id PK
        int guide_id FK
        string titel
    }

    GuidePunkt {
        int id PK
        int guide_abschnitt_id FK
        text text
    }

    Guide {
        int id PK
        string phase
        string titel UK
        text beschreibung
        text text
        string pdf_datei
    }

    benutzer_gruppenLink {
        int benutzer_id PK, FK
        int gruppenLink_id PK, FK
    }

    benutzer_angebot {
        int benutzer_id PK, FK
        int angebot_id PK, FK
    }

    benutzer_beitrag {
        int benutzer_id PK, FK
        int beitrag_id PK, FK
    }
```


## Entities and Relationships

Die **Entität Benutzer** repräsentiert die registrierten Studierenden. Da Studierende sowohl Unterstützung suchen als auch selbst anbieten können, wird im Datenmodell nicht zwischen zwei festen Benutzerrollen unterschieden. Stattdessen können dieselben Benutzer sowohl auf der Angebots- als auch auf der Nachfrageseite agieren.

Die **Entitäten Beitrag und Antwort** ermöglichen den gegenseitigen Informationsaustausch im Fragenforum. Studierende können Fragen stellen, ihr Wissen mit anderen teilen und sich gegenseitig bei studienbezogenen Anliegen unterstützen.

Die **Entität Kategorie** dient der thematischen Zuordnung von Beiträgen und Gruppenlinks. Durch die gemeinsame Verwendung von Kategorien in verschiedenen Funktionsbereichen wird das Auffinden relevanter Inhalte erleichtert.

Über die **Entität GruppenLink** können Studierende Links zu externen WhatsApp-Gruppen bereitstellen und dadurch die Vernetzung untereinander fördern. Die eigentliche Kommunikation innerhalb dieser Gruppen findet außerhalb von Yuni statt. Die Eindeutigkeit der Gruppenlinks verhindert das mehrfache Speichern identischer Links.

Die **Entitäten Studiengang und Modul** ermöglichen die fachliche Einordnung von Nachhilfeangeboten und unterstützen Studierende bei der gezielten Suche nach passenden Angeboten. Der Studiengang dient zusätzlich der Zuordnung von Benutzern zu ihrem jeweiligen Studiengang.

Die **Entität Fachbereich** dient der fachlichen Gruppierung von Modulen und Nachhilfeangeboten. Durch die optionale Zuordnung eines Moduls oder eines Nachhilfeangebots zu einem Fachbereich wird eine strukturierte Einteilung nach fachlichen Schwerpunkten ermöglicht. Dadurch können Nachhilfeangebote auch unabhängig von einem konkreten Studiengang oder Modul einem übergeordneten Fachbereich zugeordnet werden.

Die **Entität Angebot** repräsentiert die von Studierenden bereitgestellten Nachhilfeangebote. Die Angebotsseite wird durch das Erstellen von Nachhilfeangeboten abgebildet, während die Nachfrageseite durch das Suchen, Filtern und Favorisieren bestehender Angebote berücksichtigt wird. Auf eine separate Entität für Nachhilfegesuche wird verzichtet. Die optionale Zuordnung zu einem Modul, einem Studiengang und einem Fachbereich ermöglicht auch fachübergreifende Angebote.

Die **Entitäten Guide, GuideAbschnitt und GuidePunkt** dienen der Bereitstellung strukturierter Informationen zu verschiedenen Studienphasen. Durch die Unterteilung eines Studienguides in Abschnitte und einzelne Stichpunkte können Inhalte übersichtlich organisiert und unabhängig voneinander gepflegt werden. Ergänzend stehen PDF-Dateien zum Download zur Verfügung.

Die **assoziativen Entitäten benutzer_gruppenLink, benutzer_angebot und benutzer_beitrag** ermöglichen das Speichern von Favoriten. Dadurch können Studierende relevante Inhalte für einen späteren Zugriff vormerken. Die Verwendung separater Verbindungstabellen ermöglicht eine benutzerbezogene Verwaltung der Favoriten. Zusammengesetzte Primärschlüssel verhindern, dass derselbe Inhalt von einem Benutzer mehrfach als Favorit gespeichert wird. 


## Related Design Decisions
- [01: How to access the database - SQL or SQLAlchemy](design-decisions/dd-01.md)
- [03: Search and filtering of tutoring offers by degree program and module](design-decisions/dd-03.md)
- [04: Scope of the tutoring functionality - offers only or also requests](design-decisions/dd-04.md)
- [05: Community communication - internal forum or real-time chat](design-decisions/dd-05.md)


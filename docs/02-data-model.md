[← Documentation Home](README.md)

# Data Model

## Overview

Das Datenmodell von Yuni bildet die Grundlage für den Informationsaustausch und die Vernetzung von Studierenden. In der relationalen Datenbank werden Benutzerkonten, Studiengänge, Module, Kategorien, Beiträge, Antworten, Gruppenlinks, Nachhilfeangebote, Studienguides und Favoriten gespeichert. Die einzelnen Tabellen werden über Primär- und Fremdschlüssel miteinander verknüpft.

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
    Kategorie |o--o{ Angebot : zugeordnet

    Guide ||--o{ GuideAbschnitt : beinhaltet

    Benutzer ||--o{ benutzer_gruppen_link : favorisiert
    GruppenLink ||--o{ benutzer_gruppen_link : gespeichert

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
        string beschreibung
        string lernformat
        float preis
        boolean aktiv
        int modul_id FK
        int studiengang_id FK
        int kategorie_id FK
        datetime erstellt_am
    }

    GuideAbschnitt {
        int id PK
        int guide_id FK
        string titel
        string text
    }

    Guide {
        int id PK
        string phase
        string titel UK
        string beschreibung
        string text
        string pdf_datei
    }

    Benutzer_gruppenLink {
        int benutzer_id PK, FK
        int gruppen_link_id PK, FK
    }

    Benutzer_angebot {
        int benutzer_id PK, FK
        int angebot_id PK, FK
    }

    Benutzer_beitrag {
        int benutzer_id PK, FK
        int beitrag_id PK, FK
    }
```


## Entities and Relationships

Die **Entität Benutzer** repräsentiert die registrierten Studierenden. Da alle Studierenden sowohl Informationen suchen als auch bereitstellen können, wird im Datenmodell nicht zwischen zwei festen Benutzerrollen unterschieden. Jeder Benutzer ist einem Studiengang zugeordnet.

Die **Entitäten Beitrag und Antwort** ermöglichen den gegenseitigen Informationsaustausch. Studierende können eigene Beiträge erstellen und auf Beiträge anderer Studierender antworten. Jeder Beitrag und jede Antwort sind einem Benutzer zugeordnet. 

Die **Entität Kategorie** dient der thematischen Zuordnung von Beiträgen und Gruppenlinks und Nachhilfeangeboten, um das Auffinden relevanter Informationen zu erleichtern.

Über die **Entität GruppenLink** können Studierende Links zu externen Gruppen bereitstellen und dadurch die Vernetzung untereinander fördern.

Die **Entitäten Studiengang** ermöglicht die Zuordnung von Studierenden zu ihren jeweiligen Studiengängen.

Die **Entität Modul** dient der fachlichen Zuordnung von Nachhilfeangeboten.

Die **Entität Angebot** repräsentiert Nachhhilfeangebote, die von Studierenden erstellt werden. Ein Angebot kann optional einem Modul, einem Studiengang und einer Kategorie zugeordnet werden.

Die **Entitäten Guide und GuideAbschnitt** dienen der Bereitstellung von Informationen zu verschiedenen Studienphasen. Ein Studienguide kann mehrere Textabschnitte enthalten und eine PDF-Datei zum Download bereitstellen.

Die **assoziativen Entitäten Benutzer_gruppenLink, benutzer_angebot und benutzer_beitrag**  ermöglichen das Speichern von Favoriten. Sie bilden jeweils eine n:m-Beziehung ab, sodass Benutzer mehrere Inhalte als Favoriten speichern können und jeder Inhalt von mehreren Benutzern favorisiert werden kann. Zusammengesetzte Primärschlüssel verhindern, dass derselbe Inhalt von einem Benutzer mehrfach als Favorit gespeichert wird.


## Related Design Decisions

[Link to the Design Decisions that explain important choices in your data model, such as the representation of user roles, relationships between entities, or data integrity constraints. Keep the rationale in those documents rather than duplicating it here. Use relative links for referencing, like so:

- [01: How to access the database - SQL or SQLAlchemy](design-decisions/dd-01.md)

[**Important:** The documented data model, including related Design Decisions, must reflect your app's actual implementation.]

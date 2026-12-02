[← Documentation Home](README.md)

# Data Model

## Overview

Das Datenmodell von Yuni bildet die Grundlage für den Informationsaustausch und die Vernetzung von Studierenden. In der Datenbank werden Benutzerkonten, Studiengänge, Module, Kategorien, Beiträge, Antworten und Gruppenlinks gespeichert.

Studierende können Fragen stellen, Informationen austauschen, auf Beiträge anderer Studierender antworten und Links zu relevanten Gruppen teilen. Dabei können sie sowohl als Informationssuchende als auch als Informationsanbieter auftreten.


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

    benutzer_gruppen_link {
        int benutzer_id PK, FK
        int gruppen_link_id PK, FK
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

Die **Entität User** repräsentiert die registrierten Studierenden. Da alle Studierenden sowohl Informationen suchen als auch bereitstellen können, wird im Datenmodell nicht zwischen zwei festen Benutzerrollen unterschieden.

Die **Entitäten Beitrag und Antwort** ermöglichen den gegenseitigen Informationsaustausch. Studierende können eigene Beiträge erstellen und auf Beiträge anderer Studierender antworten.

Die **Entität Kategorie** dient der thematischen Zuordnung von Beiträgen und Gruppenlinks, um das Auffinden relevanter Informationen zu erleichtern.

Über die **Entität GruppenLink** können Studierende Links zu externen Gruppen bereitstellen und dadurch die Vernetzung untereinander fördern.

Die **Entitäten Studiengang und Modul** bilden die akademische Struktur ab. Sie ermöglichen die Zuordnung von Studierenden und Modulen zu den jeweiligen Studiengängen.

## Related Design Decisions

[Link to the Design Decisions that explain important choices in your data model, such as the representation of user roles, relationships between entities, or data integrity constraints. Keep the rationale in those documents rather than duplicating it here. Use relative links for referencing, like so:

- [01: How to access the database - SQL or SQLAlchemy](design-decisions/dd-01.md)

[**Important:** The documented data model, including related Design Decisions, must reflect your app's actual implementation.]

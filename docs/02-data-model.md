[← Documentation Home](README.md)

# Data Model

## Overview

Yuni’s data model provides the foundation for information sharing and student networking. The relational database stores user accounts, degree programs, modules, departments, categories, posts, replies, group links, tutoring offers, study guides, and favorites. The individual tables are linked through primary and foreign keys.

The data model was developed according to the principle of Vertical Feature Ownership. Each team member was responsible for modeling and implementing the tables required for their respective feature. These tables were subsequently integrated into a shared data model.

## Entity-Relationship Diagram

The following Entity-Relationship Diagram (ERD) visualizes the database structure and illustrates the entities, their attributes, primary and foreign keys, as well as the relationships between the entities.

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
The **Benutzer (User) entity** represents registered students. Since students can both seek and offer support, the data model does not distinguish between two fixed user roles. Instead, the same users can participate on both the supply side and the demand side.

The **Beitrag (Post) and Antwort (Reply) entities** facilitate peer-to-peer information sharing within the community forum. Students can ask questions, share their knowledge with others, and support each other with study-related matters.

The **Kategorie (Category) entity** is used to classify posts and group links by topic. The shared use of categories across different functional areas makes it easier to find relevant content.

The **GruppenLink (Group Link) entity** allows students to share links to external WhatsApp groups, thereby promoting student networking. The actual communication within these groups takes place outside Yuni. The uniqueness constraint on group links prevents identical links from being stored multiple times.

The **Studiengang (Degree Program) and Modul (Module) entities** enable the academic classification of tutoring offers and support students in finding suitable offers through targeted searches. The degree program also serves to associate users with their respective degree programs.

The **Fachbereich (Department) entity** is used to group modules and tutoring offers by academic subject area. The optional association of a module or tutoring offer with a department enables structured classification according to academic focus areas. This allows tutoring offers to be assigned to a broader subject area independently of a specific degree program or module.

The **Angebot (Offer) entity** represents tutoring offers provided by students. The supply side is represented by the creation of tutoring offers, while the demand side is addressed through searching, filtering, and saving existing offers as favorites. No separate entity for tutoring requests is included. The optional association with a module, degree program, and department also enables interdisciplinary tutoring offers.

The **Guide (Guide), GuideAbschnitt (Guide Section), and GuidePunkt (Guide Item) entities** provide structured information for different stages of academic studies. By dividing a study guide into sections and individual bullet points, content can be organized clearly and maintained independently. Additionally, PDF files are available for download.

The **associative entities benutzer_gruppenLink, benutzer_angebot, and benutzer_beitrag** enable users to save favorites. This allows students to bookmark relevant content for later access. The use of separate junction tables enables user-specific management of favorites. Composite primary keys prevent the same content from being saved as a favorite multiple times by the same user.


## Related Design Decisions
- [01: How to access the database - SQL or SQLAlchemy](design-decisions/dd-01.md)
- [03: Search and filtering of tutoring offers by degree program and module](design-decisions/dd-03.md)
- [04: Scope of the tutoring functionality - offers only or also requests](design-decisions/dd-04.md)
- [05: Community communication - internal forum or real-time chat](design-decisions/dd-05.md)
- [12: Account deactivation in addition to account deletion](design-decisions/dd-12.md)


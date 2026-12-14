# Gizem Söylemez

## Meta-Goals

### Target grade

My target grade is between 1.0 and 1.3.

### Personal goals

My personal learning goals for this module include, in particular, deepening my existing knowledge of Python and expanding my understanding of backend processes in web application development. 

In addition, I would like to broaden my understanding of the interaction between front-end and back-end systems. I also want to deepen my knowledge of Git and GitHub to gain more confidence when collaborating on programming projects in teams and to better prepare myself for working in development teams later in my career.

---

## Eidesstattliche Erklärung

**[Gizem Söylemez, Matrikelnr.: 77203702868]**

Ich erkläre an Eides statt:

Diese Arbeit habe ich selbständig und eigenhändig erstellt. Die den benutzten Quellen wörtlich oder inhaltlich entnommenen Stellen habe ich als solche kenntlich gemacht. Diese Erklärung gilt für jeglichen als Projektergebnis eingereichten Inhalt, einschließlich Quellcode, Texte und Illustrationen.

KI-Systeme (z.B. LLM-basierte Werkzeuge) habe ich ausschließlich als Hilfsmittel gemäß der Vorgaben im Modul eingesetzt. Insbesondere habe ich zu keiner Zeit und in keiner Weise agentische Systeme ("Agentic AI") genutzt. Jegliche Nutzung habe ich vollständig und gemäß der geltenden Regeln und Vorgaben an HWR Berlin und Fachbereich 1 dokumentiert. 

Mir ist bewusst, dass folgendes als Täuschungsversuch gewertet wird und zu einer Beurteilung der Modulleistung mit "nicht ausreichend" führt:

- Die wörtliche oder nahezu wörtliche Wiedergabe von fremden Inhalten - einschließlich KI-generierte Inhalte - ohne Quellenangabe;
- Die nicht vollständige Offenlegung genutzter KI-Systeme;
- Jegliche Nutzung von Agentic AI.

Mir ist weiterhin bewusst, dass ich, sofern ich zur Erstellung dieser Arbeit KI-basierte Hilfsmittel verwendet habe, die Verantwortung für eventuell durch die KI generierte fehlerhafte oder verzerrte Inhalte, fehlerhafte Referenzen, Verstöße gegen das Datenschutz- und Urheberrecht oder Plagiate trage.

---
## Vertical Feature Ownership

I owned the **Study Guides and Personal Area feature (study guides, profile page, favorites, my offers)**.

My responsibilities included the database tables `guide`, `guide_abschnitt` and `guide_punkt` with example data, the study guides overview and the guide detail pages with PDF download, the favorites feature with the star button for tutoring offers, forum posts and WhatsApp group links and its association tables `benutzer_angebot`, `benutzer_beitrag` and `benutzer_gruppenLink`, the favorites list on the profile page, the section "Meine Angebote" on the profile page (hide, show and delete own offers, restricted to the owner) and the guides API (`/api/guides/`).

### Step-by-step walkthrough

**Preparation**

1. Start the app with `flask run` and open `http://127.0.0.1:5000/insert/sample` to load the sample data. 
2. Log in with the demo account: `demo@stud.hwr-berlin.de` / `demo1234`.
3. All features of this walkthrough are reached via the navigation: "Studien-Guides", "Nachhilfe suchen", "Community" (with "Forum" and "WhatsApp-Gruppen") and "Mein Profil".

**1. Study guides**

1. Click "Studien-Guides" in the navigation. The page "Dein Studium, Schritt für Schritt" shows one card per guide with its study phase and title. 
2. Click "Guide ansehen →" on a card. The guide page shows the phase, title and description and the sections with their points. 
3. Click "PDF herunterladen" to download the PDF version of the guide.
4. Open `http://127.0.0.1:5000/guides/999`. You are redirected to the overview and see the message "Diesen Guide gibt es leider nicht." 
5. Log out and open "Studien-Guides" again. As a guest, you are directed to the login/register page. Log in again afterwards. 

**2. Save favorites with the star**

1. Click "Nachhilfe suchen" in the navigation. On the offers of other users, a star is shown in the top right corner of the card. Your own offers show no star. 
2. Click the star of an offer. You see "Angebot gemerkt." and the star is filled. Click it again and you will see "Angebot aus deinen Favoriten entfernt.". Click it once more so that the offer stays saved for step 3. 
3. Click "Community" in the navigation to access "Forum" and "WhatsApp-Gruppen". Every post and every group has a star as well. Click it to save the entry as favorite and click it again to remove it. 

**3. Profile page with favorites**

1. Click "Mein Profil" in the navigation. The box "Meine Favoriten & gemerkte Einträge" lists the saved offers, posts and group links. 
2. Click "Beitrag ansehen" to open the post or "Gruppe öffnen" to open the WhatsApp group. For offers, "Zur Nachhilfesuche" leads to the tutoring search. 
3. Click the filled star next to an entry to remove it from the favorites. Without any favorites, the box shows "Noch keine Favoriten hinzugefügt. Klicke bei Angeboten, Community-Beiträgen oder Gruppen auf das Stern-Symbol, um sie hier zu speichern.".

**4. Management of own offers ("Meine Angebote")**

1. Under "Meine Angebote" on the profile page, each of your offers shows its title, the status ("Aktiv" or "Ausgeblendet"), the learning format and the price per hour. 
2. Click "Ausblenden". You see "Dein Angebot wurde ausgeblendet." and the offer disappears from "Nachhilfe suchen" and the status changes to "Ausgeblendet". 
3. Click "Einblenden". You see "Dein Angebot ist wieder sichtbar." and the offer reappears in the search and the status changes to "Aktiv". 
4. Click "Löschen". You see "Dein Angebot wurde gelöscht." and the offer is removed. Only the owner can hide, show or delete an offer. 

**5. Study-Guides API (`GET /api/guides/`)**

1. While logged in, open `http://127.0.0.1:5000/api/guides/` in the same browser. The response is JSON in the form `{"anzahl": …, "eintraege": [ … ]}`. Every entry contains `id`, `phase`, `titel`, `beschreibung`, `text` and `pdf_datei`.  
2. Without login (e.g., in a private window) the API returns status `401` in the shared error format `{"title": …, "status": …, "detail": …}`. 

The endpoint is described in [`static/api/openapi.yaml`](../../static/api/openapi.yaml) and the [API documentation](../05-api.md). 

### Proof of ownership 

| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
|Add route /guides for the study guides page |[730b30b]|Flask Notebook 5.1|
|Create study guides page Studienguides.html bases on base.html with page jeader| [53af4db], [b48106d]|fwd-intro 4.1-4.2|
|Implement guide cards with HTML and CSS| in process |  |
|  |  |  |
|  |  |  |

---

## Portfolio Ownership

I owned Portfolio **C** in our **4-person** team. 

| Portfolio Task | Concrete Tasks at Yuni | Proof |
| :-- | :-- |:-- |
| **User Experience** |||
|Maintain the central user journey | Ensure that all vertical features form one coherent flow: start page, registration and login, welcome page, tutoring search, study guides and profile. ||
|Integrate navigation and page structure | Provide a shared base template (base.html) with navigation and footer, make all pages extend it and keep page headers consistent.|9e96476, 475e679, 6086b5e, 7d85b19|
|Integrate forms and feedback|Ensure consistent labels, success and error messages and empty states in all forms and lists.||
|Maintain UI terminology| Ensure one term per concept in app and documentation (e.g "Studien-Guides", informal "du", German page language).||
**Design + Code**|||
|Enforce software-design boundaries|Ensure compliance with the mandatory structure: no JavaScript except Bootstrap's, only Flask, Jinja2 and SQLite.||
|Integrate cross-cutting code conventions|Agree on shared conventions: naming of route functions, consistent CSS units, static files via url_for, @login_required for access control, 404 for unknown IDs.||
|Monitor code integration|Keep main runnable while all members commit directly to main; detect and resolve any (merge-) conflicts.|_**18.11.:**_ I proposed working rules for committing directly to main in our team meeting: 1. pull before starting work, 2. announce changes to shared files (app.py, db.py, requirements.txt, base.html, style.css) beforehand and confirm once pushed, 3. start the app and check that all pages load before every push, 4. always keep commit messages clear and understandable.|

---

## Design Decisions that I led

- [07: Language of application](../design-decisions/dd-07.md)
- [13: Shared design rules - central variables and rules or values per page](../design-decisions/dd-13.md)

---

## AI Directory
| # | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :-- | :-- | :-- | :-- |
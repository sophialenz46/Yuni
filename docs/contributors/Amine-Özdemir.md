# Amine Özdemir

## Meta-Goals

### Target grade

Meine angestrebte Note liegt zwischen 1,0 und 1,3.

### Personal goals

Im Rahmen dieses Moduls möchte ich meine bisherigen Kenntnisse in Python vertiefen und lernen, diese bei der Entwicklung von Webanwendungen praktisch anzuwenden. Darüber hinaus möchte ich ein besseres Verständnis für die Frontend- und Backend-Entwicklung sowie deren Zusammenspiel gewinnen. Ein weiteres Ziel ist es, meine Fähigkeiten im Umgang mit Git und GitHub auszubauen, um die Versionsverwaltung sicherer zu beherrschen und die Zusammenarbeit an gemeinsamen Projekten zu verbessern. Diese Kenntnisse möchte ich sowohl in zukünftigen Studienprojekten als auch im späteren Berufsleben nutzen, um effektiv in Entwicklungsteams mitarbeiten zu können.

---

## Eidesstattliche Erklärung

**Amine Özdemir, Matrikelnr.: 77209818149**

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

I owned the **Account feature (registration, login/logout with access control, settings, account deletion)** together with the **start page, welcome page, and master data (degree programs and modules)**.

My responsibilities included the Benutzer table, registration restricted to HWR student email addresses, login and logout with sessions, the shared access control (@login_required) used by all other features, the settings page (change name, change password), deleting an account including all related data across features, the tables studiengang and modul with example data, and the profile API.

### Step-by-step walkthrough

*Will be added once the feature is fully implemented.*

### Proof of ownership

| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| Set up shared Flask app (app.py) and requirements.txt | [d18ee3f](https://github.com/sophialenz46/Yuni/commit/d18ee3f) | Lecture notebook: Full-stack web development |
| Create start page skeleton (templates/Startseite.html) with header and navigation | [bf04ae1](https://github.com/sophialenz46/Yuni/commit/bf04ae1) | Lecture notebook: HTML + CSS |
| Implement start page (GET /) with registration/login box and feature cards, based on the shared base.html | [c984b63](https://github.com/sophialenz46/Yuni/commit/c984b63), [0d9e16b](https://github.com/sophialenz46/Yuni/commit/0d9e16b), [0982d62](https://github.com/sophialenz46/Yuni/commit/0982d62), [5a64cfe](https://github.com/sophialenz46/Yuni/commit/5a64cfe) | Lecture notebook: HTML + CSS, User Interfaces,<br>W3Schools: CSS Flexbox |
| Align start page with team conventions and link the registration button | [3cf60fc](https://github.com/sophialenz46/Yuni/commit/3cf60fc), [0e02cf0](https://github.com/sophialenz46/Yuni/commit/0e02cf0) | Lecture notebook: HTML + CSS |
| Create database tables studiengang and modul | [3be5bac](https://github.com/sophialenz46/Yuni/commit/3be5bac), [39e6fef](https://github.com/sophialenz46/Yuni/commit/39e6fef) | Lecture notebook: SQLAlchemy |
| Create database table Benutzer (originally named user, renamed by Gizem Söylemez on 01.12.) with first and last name, unique benutzername and email and a foreign key to studiengang | [3288376](https://github.com/sophialenz46/Yuni/commit/3288376), [c5f6c95](https://github.com/sophialenz46/Yuni/commit/c5f6c95), [3c21ae7](https://github.com/sophialenz46/Yuni/commit/3c21ae7), [e73b66c](https://github.com/sophialenz46/Yuni/commit/e73b66c) | Lecture notebook: SQLAlchemy |
| Implement welcome page (GET /willkommen) with greeting by first name and links to the three main features | [e652602](https://github.com/sophialenz46/Yuni/commit/e652602), [1e45dc7](https://github.com/sophialenz46/Yuni/commit/1e45dc7), [f3f37af](https://github.com/sophialenz46/Yuni/commit/f3f37af), [a8cc732](https://github.com/sophialenz46/Yuni/commit/a8cc732) | Lecture notebook: User Interfaces, HTML + CSS |
| Implement registration page (GET /registrieren) | [888f1c0](https://github.com/sophialenz46/Yuni/commit/888f1c0), [1c8887e](https://github.com/sophialenz46/Yuni/commit/1c8887e), [8a2c1e4](https://github.com/sophialenz46/Yuni/commit/8a2c1e4), [febaa67](https://github.com/sophialenz46/Yuni/commit/febaa67), [dc3665f](https://github.com/sophialenz46/Yuni/commit/dc3665f), [9171b78](https://github.com/sophialenz46/Yuni/commit/9171b78), [03e8c8a](https://github.com/sophialenz46/Yuni/commit/03e8c8a) | W3Schools: HTML Forms, CSS Box Sizing, CSS Flexbox |
| Implement login page (GET /anmelden) and link it from the start and registration pages | [11e2498](https://github.com/sophialenz46/Yuni/commit/11e2498), [b5e65df](https://github.com/sophialenz46/Yuni/commit/b5e65df), [c160646](https://github.com/sophialenz46/Yuni/commit/c160646), [7c3689d](https://github.com/sophialenz46/Yuni/commit/7c3689d), [2d0e9dc](https://github.com/sophialenz46/Yuni/commit/2d0e9dc), [dc4f005](https://github.com/sophialenz46/Yuni/commit/dc4f005) | W3Schools: HTML Forms, CSS Box Sizing, CSS Flexbox |
| Add profile header (initials, name, username, email, university and program, buttons for settings and logout) to the profile page, with placeholders until login is implemented | [b31a9f9](https://github.com/sophialenz46/Yuni/commit/b31a9f9), [7803695](https://github.com/sophialenz46/Yuni/commit/7803695) | Lecture notebook: HTML + CSS |
| Implement settings page (GET /einstellungen) with forms to change name and password and to delete the account, linked from the profile header | [f7d919e](https://github.com/sophialenz46/Yuni/commit/f7d919e), [f065aa9](https://github.com/sophialenz46/Yuni/commit/f065aa9), [c9227f9](https://github.com/sophialenz46/Yuni/commit/c9227f9), [c3c8661](https://github.com/sophialenz46/Yuni/commit/c3c8661) | Lecture notebook: HTML + CSS, W3Schools: HTML Forms |


---

## Portfolio Ownership

I owned Portfolio **D** in our **4-person** team.

| Portfolio Task | Concrete Tasks at Yuni | Proof |
| :-- | :-- | :-- |
| **Product Rules** | | |
| Identify shared product rules | Make important rules explicit: registration only with HWR student email, guests only see the start, login and registration pages, the university is fixed to HWR Berlin, only the creator may hide or delete an offer, only active offers are visible, no contact button on one's own offer, each favorite exists only once, deleting an account removes all of the person's data. | 03.12.: Wrote down the shared product rules on a new [Product Rules](../03-product-rules.md) page and linked it in the documentation ([489bf97](https://github.com/sophialenz46/Yuni/commit/489bf97), [8e7448c](https://github.com/sophialenz46/Yuni/commit/8e7448c)); sent them to the team for confirmation | 
| Integrate domain behavior | Ensure that vertical features do not implement contradictory or duplicated rules: login checks only via @login_required, favorite logic in one place only. | 28.11.: Found that a change by another team member to the user table broke the app (duplicate nullable), fixed it (3c21ae7) and informed the team<br>29.11.: Found that the new tutoring routes referenced non-existing templates (TemplateNotFound) and reported it to Seynabou (6ffb1f1)<br>29.11.: Pointed out that the corrected template names differ in upper/lower case from the file names (f58fa2e)<br>29.11.: Noticed that the committed database still had the old modul schema after Seynabou changed the model and informed the team<br>02.12.: Reminded the team of the agreed rule to use db.String without a length in db.py (as in the lecture), since SQLite does not enforce it |
| Align HTML and API behavior | Ensure that human-facing pages and API endpoints enforce the same rules: /api/angebote returns the same (only active) offers as the search page with the same filters; guests receive 401 from the API instead of a redirect. | |
| **Documentation Quality** | | |
| Maintain documentation structure | Ensure that all required Markdown pages are present, linked, and published via GitHub Pages. | 03.12.: Updated the design decision overview with all ten design decisions and their leads ([d95fb72](https://github.com/sophialenz46/Yuni/commit/d95fb72))|
| Coordinate documentation quality | Check consistent terminology, readable Markdown, correct diagrams (ERM), and valid code references in the documentation. | 22.11.: Reported that contribution pages on branch html+css had lost their .md extension |
| Review design decisions | Ensure that every team member has at least two design decisions in the mandatory format with evidence of how the options were evaluated. | 28.11.: Discussed the planned design decisions of all team members in a team call (not yet final) |
| Verify contribution documentation | Ensure that all four contribution pages cover all mandatory sections and that every claim is backed by proof such as git commits. | |
| **Repository Delivery** | | |
| Coordinate release identification | Ensure that the submission commit contains the latest integrated work of all four features, including documentation. | |
| Verify README instructions | Test the README on Windows and macOS: clone, install, initialize the database, start the app, log in with a demo account, and complete the happy path within 10 minutes. | |
 
---
## Design Decisions that I led

- [08: User roles and guest access](../design-decisions/dd-08.md)
- [09: Unit for sizes in CSS - px, em or rem](../design-decisions/dd-09.md)
- [10: Page after login - welcome page or feature overview](../design-decisions/dd-10.md)

---
## AI Directory
| # | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :-- | :-- | :-- | :-- |
| 01 | ChatGPT |VS Code help and language check of my contribution page | `docs/contributors/Amine-Özdemir.md` (Proof of ownership, Portfolio Ownership)|Asked ChatGPT to check the English grammar and wording of my Proof of ownership and Portfolio tables, and afterwards whether any errors remained in the Markdown; I reviewed the suggestions and applied changes myself. [ChatGPT conversation](https://chatgpt.com/share/6b11809a-b0a4-83ed-a8bf-6079a64e2d8b)
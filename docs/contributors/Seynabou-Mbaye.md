# Seynabou Mbaye

## Meta-Goals

### Target grade

Meine angestrebte Note liegt im Bereich von 1,0 bis 1,3.

### Personal goals

In diesem Modul möchte ich meine bisherigen Kenntnisse in Python weiterentwickeln und lernen, diese gezielt bei der Entwicklung von Webanwendungen anzuwenden. Zusätzlich möchte ich meine Fähigkeiten im Umgang mit Git und GitHub verbessern, um die Versionsverwaltung und die Zusammenarbeit an gemeinsamen Projekten sicherer zu beherrschen. Diese Erfahrungen sollen mir helfen, sowohl bei zukünftigen Studienprojekten als auch im späteren Berufsleben effektiv in Entwicklungsteams mitzuarbeiten.

---

## Eidesstattliche Erklärung

**[Seynabou Mbaye, Matrikelnr.: 77204233346]**

Ich erkläre an Eides statt:

Diese Arbeit habe ich selbständig und eigenhändig erstellt. Die den benutzten Quellen wörtlich oder inhaltlich entnommenen Stellen habe ich als solche kenntlich gemacht. Diese Erklärung gilt für jeglichen als Projektergebnis eingereichten Inhalt, einschließlich Quellcode, Texte und Illustrationen.

KI-Systeme (z.B. LLM-basierte Werkzeuge) habe ich ausschließlich als Hilfsmittel gemäß der Vorgaben im Modul eingesetzt. Insbesondere habe ich zu keiner Zeit und in keiner Weise agentische Systeme ("Agentic AI") genutzt. Jegliche Nutzung habe ich vollständig und gemäß der geltenden Regeln und Vorgaben an HWR Berlin und Fachbereich 1 dokumentiert. 

Mir ist bewusst, dass folgendes als Täuschungsversuch gewertet wird und zu einer Beurteilung der Modulleistung mit "nicht ausreichend" führt:

- Die wörtliche oder nahezu wörtliche Wiedergabe von fremden Inhalten - einschließlich KI-generierte Inhalte - ohne Quellenangabe;
- Die nicht vollständige Offenlegung genutzter KI-Systeme;
- Jegliche Nutzung von Agentic AI.

Mir ist weiterhin bewusst, dass ich, sofern ich zur Erstellung dieser Arbeit KI-basierte Hilfsmittel verwendet habe, die Verantwortung für eventuell durch die KI generierte fehlerhafte oder verzerrte Inhalte, fehlerhafte Referenzen, Verstöße gegen das Datenschutz- und Urheberrecht oder Plagiate trage.

## Vertical Feature Ownership

I owned the Tutoring feature (offering, searching, managing, and contacting).

My responsibilities included implementing the creation of tutoring offers, the search with filters, and the contact via email. I also managed the related database table (angebot) and provided the tutoring API (/api/angebote) with its filter logic.

### Step-by-step walkthrough

Will be added once the feature is fully implemented.

### Proof of ownership

| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| Implement the form to create a tutoring offer (GET, POST) with validation and flash messages | HTML form: [b57e575](https://github.com/sophialenz46/Yuni/commit/b57e575), [f2cddb3](https://github.com/sophialenz46/Yuni/commit/f2cddb3), [21ee034](https://github.com/sophialenz46/Yuni/commit/21ee034), [cb019e7](https://github.com/sophialenz46/Yuni/commit/cb019e7), [d82a076](https://github.com/sophialenz46/Yuni/commit/d82a076)<br>GET route: [8ce8f0f](https://github.com/sophialenz46/Yuni/commit/8ce8f0f), [6ffb1f1](https://github.com/sophialenz46/Yuni/commit/6ffb1f1), [f58fa2e](https://github.com/sophialenz46/Yuni/commit/f58fa2e)<br>POST, validation, flash messages: *in progress* | Flask Documentation |
| Implement tutoring search page showing only active offers | Search page: [9de25fa](https://github.com/sophialenz46/Yuni/commit/9de25fa), [3d8ac09](https://github.com/sophialenz46/Yuni/commit/3d8ac09), [ffecf1e](https://github.com/sophialenz46/Yuni/commit/ffecf1e)<br>GET route: [8ce8f0f](https://github.com/sophialenz46/Yuni/commit/8ce8f0f), [6ffb1f1](https://github.com/sophialenz46/Yuni/commit/6ffb1f1), [f58fa2e](https://github.com/sophialenz46/Yuni/commit/f58fa2e)<br>Showing only active offers: *in progress* | Flask Documentation |
| Implement filter logic (e.g., degree program, module) as one shared function for search page and API | Filter form: [91c2f92](https://github.com/sophialenz46/Yuni/commit/91c2f92), [a9a8ec3](https://github.com/sophialenz46/Yuni/commit/a9a8ec3), [730032a](https://github.com/sophialenz46/Yuni/commit/730032a), [de487d5](https://github.com/sophialenz46/Yuni/commit/de487d5), [0f8fcde](https://github.com/sophialenz46/Yuni/commit/0f8fcde)<br>Shared filter function: *in progress* | Python Documentation |
| Implement offer detail view with contact via email | Contact via email: [e9de115](https://github.com/sophialenz46/Yuni/commit/e9de115), [c21ee2a](https://github.com/sophialenz46/Yuni/commit/c21ee2a) (email address loaded from the database)<br>Detail view: *in progress* | Flask Documentation |
| Hide the contact button on a user's own offers | Prepared (commented out) in [c21ee2a](https://github.com/sophialenz46/Yuni/commit/c21ee2a); *in progress* – depends on the login | Jinja2 Documentation |
| Evaluate contact options for tutors (email vs. internal chat) on a separate test branch and document the decision | Test branch [`dd.02-kontakt-email`](https://github.com/sophialenz46/Yuni/tree/dd.02-kontakt-email): [1e2f020](https://github.com/sophialenz46/Yuni/commit/1e2f020), [c42fa2a](https://github.com/sophialenz46/Yuni/commit/c42fa2a)<br>Documentation in [DD-02](../design-decisions/dd-02.md): [653dee5](https://github.com/sophialenz46/Yuni/commit/653dee5), [1876c5f](https://github.com/sophialenz46/Yuni/commit/1876c5f), [32fd9b0](https://github.com/sophialenz46/Yuni/commit/32fd9b0), [616fea0](https://github.com/sophialenz46/Yuni/commit/616fea0), [8aafe39](https://github.com/sophialenz46/Yuni/commit/8aafe39), [12e04c1](https://github.com/sophialenz46/Yuni/commit/12e04c1)<br>Product rule updated: [6eb451a](https://github.com/sophialenz46/Yuni/commit/6eb451a) | [fswd-app (branch `sqlalchemy`)](https://github.com/hwrberlin/fswd-app/tree/sqlalchemy) |
| Implement empty states and confirmation feedback for the tutoring pages | Empty state on the search page: [c21ee2a](https://github.com/sophialenz46/Yuni/commit/c21ee2a)<br>Confirmation feedback: *in progress* | Jinja2 Documentation |
| Create database table angebot with relationships to user, studiengang, and modul | [c59eabe](https://github.com/sophialenz46/Yuni/commit/c59eabe), [aeed0ac](https://github.com/sophialenz46/Yuni/commit/aeed0ac), [70d06d4](https://github.com/sophialenz46/Yuni/commit/70d06d4), [cb019e7](https://github.com/sophialenz46/Yuni/commit/cb019e7) | SQLite Documentation |
| Implement tutoring API (GET /api/angebote) with the same filters as the search page, JSON responses, and authentication (401 for guests) | *in progress* | Flask Documentation |
| Translate tutoring pages from German to English | [ada4481](https://github.com/sophialenz46/Yuni/commit/ada4481), [56ede2a](https://github.com/sophialenz46/Yuni/commit/56ede2a), [034d920](https://github.com/sophialenz46/Yuni/commit/034d920) | |
| Create and style separate CSS files for both tutoring pages | [10ec563](https://github.com/sophialenz46/Yuni/commit/10ec563), [8e0f118](https://github.com/sophialenz46/Yuni/commit/8e0f118), [9512080](https://github.com/sophialenz46/Yuni/commit/9512080), [6113c67](https://github.com/sophialenz46/Yuni/commit/6113c67), [596b1a8](https://github.com/sophialenz46/Yuni/commit/596b1a8), [034d920](https://github.com/sophialenz46/Yuni/commit/034d920), [730032a](https://github.com/sophialenz46/Yuni/commit/730032a) | |
| Adjust search page to the shared base.html (remove own footer, fix endblock) | [7212b66](https://github.com/sophialenz46/Yuni/commit/7212b66), [67a91fc](https://github.com/sophialenz46/Yuni/commit/67a91fc), [fa321be](https://github.com/sophialenz46/Yuni/commit/fa321be) | |
| Clean up tutoring pages and rename CSS classes | [21b7fe9](https://github.com/sophialenz46/Yuni/commit/21b7fe9), [cee23a1](https://github.com/sophialenz46/Yuni/commit/cee23a1), [af60843](https://github.com/sophialenz46/Yuni/commit/af60843), [0f8fcde](https://github.com/sophialenz46/Yuni/commit/0f8fcde) | |
| Add comments to tutoring HTML and CSS files | [b46b3aa](https://github.com/sophialenz46/Yuni/commit/b46b3aa), [5756045](https://github.com/sophialenz46/Yuni/commit/5756045) | AI Directory entry 02 |
| Align search page with the UI design | [7bd816e](https://github.com/sophialenz46/Yuni/commit/7bd816e) | |
| Implement tutoring search page showing only active offers | Search page: [9de25fa](https://github.com/sophialenz46/Yuni/commit/9de25fa), [3d8ac09](https://github.com/sophialenz46/Yuni/commit/3d8ac09), [ffecf1e](https://github.com/sophialenz46/Yuni/commit/ffecf1e)<br>GET route: [8ce8f0f](https://github.com/sophialenz46/Yuni/commit/8ce8f0f), [6ffb1f1](https://github.com/sophialenz46/Yuni/commit/6ffb1f1), [f58fa2e](https://github.com/sophialenz46/Yuni/commit/f58fa2e)<br>Loading active offers from the database: [c21ee2a](https://github.com/sophialenz46/Yuni/commit/c21ee2a) | Flask Documentation, [fswd-app (branch `sqlalchemy`)](https://github.com/hwrberlin/fswd-app/tree/sqlalchemy) |




---
## Portfolio Ownership

I owned Portfolio A in our 4-person team.

| Portfolio Task | Concrete Tasks at Yuni | Proof |
|---|---|---|
| **App Scope** | | |
| Maintain the value proposition | Update the value proposition according to current project decisions, such as contact via email and hiding or deleting tutoring offers, and ensure consistency with the implemented application. | *open* |
| Control project scope | Prioritize the main user journeys (searching for and offering tutoring). Postpone additional features, such as English-language support and tutoring requests, until the core functionality works. | Scope decision on tutoring requests started in [DD-04](../design-decisions/dd-04.md): [b70e704](https://github.com/sophialenz46/Yuni/commit/b70e704), [4f21b59](https://github.com/sophialenz46/Yuni/commit/4f21b59); decision section *in progress* |
| | | *02.11.:* Target group limited to students of HWR Berlin to keep the project scope manageable (following the lecturer's oral feedback). |
| | | *23.11.:* Translation feature (German/English) (*Decision - in progress*), following the lecturer's feedback on the expected workload; see [DD-07](../design-decisions/dd-07.md). |
| | | *05.12.:* Choosing email only as a Contakt Option for students. Limiting Studentconakt to Email and outside of Yuni to keep the project scope manageable. see [DD-02](../design-decisions/dd-02.md). |
| Maintain feedback response | Document and evaluate feedback from peer reviews and the lecturer, including feedback about the guest role. Record whether feedback was accepted or rejected and explain the decisions. | |
| | | *02.11. – Verbal feedback:* Verify that users register with a university email address. → **Accepted.** Implementation *in progress*. |
| | | *02.11. – Verbal feedback:* Define a sorting criterion for tutoring offers (e.g. ascending order by rating or price). → *In progress*. |
| | | *02.11. – Verbal feedback:* Use dropdown menus in the “Offer Tutoring” form, e.g. for filtering modules. → **Accepted.** Documented in [DD-03](../design-decisions/dd-03.md) (*in progress*). |
| | | *02.11. – Verbal feedback:* The community forum might not be used; the underlying user needs must be validated. → **Accepted.** We conducted a survey (08.11.): 27.5% selected the community forum as the most useful feature. Therefore, the forum was retained. See [Target Users + Problems](../product-discovery/02-users-problems.md). |
| | | *02.11. – Verbal feedback:* Remove the Guides screen if it is not essential to our users' needs. → **Rejected.** The survey revealed an information need regarding internships (42.5%), exam preparation (40.0%) and bachelor's theses (35.0%). Based on these results, the Guides screen remains an important part of Yuni. |
| | | *02.11. – Verbal feedback:* Document that our identified needs are based on our own experiences and a survey of fellow students. → **Accepted.** Survey conducted and documented: [4390ead](https://github.com/sophialenz46/Yuni/commit/4390ead), [1417cfe](https://github.com/sophialenz46/Yuni/commit/1417cfe). |
| | | *02.11. – Question to Mr. Eck:* Should users be able to select multiple universities? → **Decision:** Initially limited to HWR Berlin to keep the project scope manageable (see *Control project scope*). |
| | | *07.11. – Written feedback on the assignment (result: failed):* Contributor pages must have the file extension “.md”. → **Accepted and fixed:** [8e34040](https://github.com/sophialenz46/Yuni/commit/8e34040), [0519098](https://github.com/sophialenz46/Yuni/commit/0519098), [0e61928](https://github.com/sophialenz46/Yuni/commit/0e61928), [6ab95ba](https://github.com/sophialenz46/Yuni/commit/6ab95ba). |
| | | *07.11. – Written feedback:* The Value Proposition suggests extensive research, but the Product Discovery section contains no evidence of such research. → **Accepted.** Survey conducted with 47 HWR students on 08.11. and uploaded as raw material: [4390ead](https://github.com/sophialenz46/Yuni/commit/4390ead). |
| | | *07.11. – Written feedback:* “Study Guides” and “Community” appear to overlap in some aspects. → **Accepted.** The distinction in the Value Proposition was clarified (Guides = structured information, Community = interactive exchange): [c9028e7](https://github.com/sophialenz46/Yuni/commit/c9028e7), [7fbd139](https://github.com/sophialenz46/Yuni/commit/7fbd139). |
| | | *07.11. – Written feedback:* Why does the supply side have to take the initiative first? Why not the demand side (“I am looking for ...”) or both? → Evaluated in [DD-04](../design-decisions/dd-04.md) (*in progress*). |
| | | *10.11. – Re-submission:* Passed. |
| | | *16.11. – Question to Mr. Eck:* Which user roles are meant? → Roles are anonymous visitors and logged-in students; the application's features should only be usable when logged in. → Whether an additional admin role is needed and which pages guests may access: *in progress*. |
| | | *16.11. – Question to Mr. Eck:* Is it acceptable to handle contact and payment outside the app? → **Accepted** on condition that both alternatives are tested in a separate branch and the decision is documented. → Documented in [DD-02](../design-decisions/dd-02.md); implemention on separate branch [`dd.02-kontakt-email`](https://github.com/sophialenz46/Yuni/tree/dd.02-kontakt-email) lead to the decision to handle contact outside of YUNI (only Email). |
| | | *23.11. – Proposal to Mr. Eck:* Add a translation feature (German/English) for exchange students. → **Feedback:** This could involve a considerable amount of work. → **Accepted:** evaluated in [DD-07](../design-decisions/dd-07.md) (*in progress*). See *Control project scope*. |
| | | *30.11. – Question to Mr. Eck:* How detailed do Design Decisions need to be? → At least two own design decisions per person; only real product or technical decisions, no "pseudo" decisions (e.g., using Flask, which is given). **Accepted:** DD-02, DD-03 and DD-04 are being revised: [98b948c](https://github.com/sophialenz46/Yuni/commit/98b948c), [386e03b](https://github.com/sophialenz46/Yuni/commit/386e03b), [e25ea1a](https://github.com/sophialenz46/Yuni/commit/e25ea1a). |
| | | *30.11. – Question to Mr. Eck:* Are we allowed to use Google Fonts? → **Feedback:** Allowed. → **Accepted:** Implementation *in progress*. |
| | | *07.12. – Question to Mr. Eck regarding Design Decision 01 – SQL vs. SQLAlchemy:* Can we include the decision between SQL and SQLAlchemy as its own Design Decision even though it is already included as an example in the project template? **Feedback:** Can be included as its own Design Decision. → **Accepted:** [01: How to access the database - SQL or SQLAlchemy](../design-decisions/dd-01.md)|
| | | *07.12. – Question to Mr. Eck regarding Design Decision 02:* Theoretical Analysis & Test Branches: Is it sufficient to consider implementation approaches and their pros/cons theoretically, or do they also need practical testing on separate branches? → **Accepted with adjustment:** Generally fine, but the decision process must be visible (what was examined and how the conclusion was reached, including links to sources). → **Accepted:** adding a new option and testing on additional branch [`dd.02-kontakt-teams`](https://github.com/sophialenz46/Yuni/tree/dd.02-kontakt-teams).|
| | | *07.12. – Question to Mr. Eck:* Test Branches: How should we handle test branches whose implementation is not adopted after a Design Decision—keep or delete them? **Feedback:** Keep branches: Do not delete them; instead document in the README what was done in the branch and why it is no longer needed.  → **Accepted:** testing branches are not deletet; Read me updaten *in process* |
| **API** | | |
| Define the API purpose | Justify for /api/angebote, /api/forum, /api/guides, and /api/profil who would use each endpoint in a machine-facing way. | *open* |
| Integrate API behavior | Ensure a uniform JSON format, status codes (200, 401, 404), and error responses across all four endpoints. | *open – no API endpoints exist yet* |
| Verify API readiness | Document example calls for success and failure cases and test them in the submission version. | *open – depends on endpoints* |


---

## Design Decisions that I led

- [02: How to contact tutors - email, internal chat, or both](../design-decisions/dd-02.md)
- [03: Search and filtering of tutoring offers by degree program and module](../design-decisions/dd-03.md)
- [04: Scope of the tutoring functionality - offers only or also requests](../design-decisions/dd-04.md)

---


## AI Directory

| # | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :-- | :-- | :-- | :-- |
| 01 | Google Gemini ([Shared Conversation](https://share.gemini.google/zsTte9OSWPoG)) | Revision and enhancement of the Yuni platform screens previously created with Proto.io; generation of HTML code; development of a virtual, interactive web app; implementation and adjustment of UI elements and features. | HTML code and UI screens for the Yuni web app: Start screen, registration, welcome screen, searching for tutoring, offering tutoring, community, study guides, my profile, favorites, logout, and settings. | **Prompts used and methodology:** **1.** Überarbeitung der vorhandenen Screens: Anpassung der Beschriftung „Nachhilfe finden“ zu „Nachhilfe finden und suchen“, Vereinheitlichung der Header-Formatierung, Umstellung der Filteroptionen auf Dropdowns, Ergänzung von „(60 Minuten)“ beim Stundenpreis, Gestaltung eines Umschalters zwischen WhatsApp-Gruppen und Forum sowie Ergänzung eines „PDF herunterladen“-Links bei Studien-Guides. **2.** Erstellung einer vollständigen interaktiven Web-App im Querformat für Yuni mit den Farben Korallenrot (#FA8785), Soft-Rosa (#FFBFC4), Weiß und Dunkelgrau. Ergänzung eines personalisierten Welcome Screens nach der Registrierung bzw. Anmeldung, eines Logout-Buttons und Einstellungen im Profil sowie einer Favoritenfunktion für Nachhilfeangebote und Forum-Beiträge über Herzsymbole. Dabei sollte das restliche Design unverändert bleiben. **3.** Anpassung der Hochschulauswahl auf der Seite „Nachhilfe suchen“, sodass ausschließlich die HWR als Hochschule angegeben wird und das entsprechende Dropdown entfernt wird. **4.** Wiederherstellung der vorherigen Version der Web-App mit ausschließlicher Änderung der Hochschulauswahl auf der Nachhilfe suchen-Seite. **Link to the Gemini-Conversation:** https://share.gemini.google/zsTte9OSWPoG |
|02|ChatGBT ([Shared Conversation](https://chatgpt.com/share/6b0def63-95f8-83ed-b685-5afa666f7029))|Organizing HTML and CSS classes by adding comments. | Generation of comments. |**Prompts used and methodology:** ** 1.**der link unseres Repositorys ist: [https://github.com/sophialenz46/Yuni.git](https://github.com/sophialenz46/Yuni.git) ich möchte mehr Ordnung reinbringen und deshalb folgende klassen mit kommentaren versehen:style_nachhilfeAnbieten.css, style_nachhilfeSuchen.css, Nachhilfe_anbieten.html, Nachhilfe_suchen.html **2.** ja bitte mache das so, ändere aber inhaltlich nichts an dem code. **3.** ich hatte 2 commits die ich noch nicht gepushet hatte. bitte hole den neuen Stand des repositorys und kommentiere nochmal. **Link to the ChatCBT-Conversation:** https://chatgpt.com/share/6b0def63-95f8-83ed-b685-5afa666f7029|
| 03 | ChatGBT ([Shared Conversation](https://chatgpt.com/share/6b101759-3d74-83eb-a8cb-0e8c1cfe860b)) | Translation of the feedback entries in the Portfolio Ownership table; adjustment to the specified requirements, using the "Jane-Dane" example | Translation from German to English, while maintaining the Markdown format | **Prompts used and methodology:** **1.** Die Folgende Tabelle ist auf deutsch, die Vorlage sieht jedoch englisch vor. Bitte übersetze die Tabelle und behalte das Markdown format bei. **2.** ich habe unser Gespräch in mein KI-Verzeichnis eingetragen, welches ebenfalls eine Markdown tabelle ist. bitte gib mir eine ausgabe von meinem promt, der nicht meine bisherige Tabelle kaputtmacht **Link to the ChatCBT-Conversation:** https://chatgpt.com/share/6b101759-3d74-83eb-a8cb-0e8c1cfe860b |
| 04 | ChatGBT ([Shared Conversation](https://chatgpt.com/share/6b13fc7f-4ce4-83ed-ada6-b3c90b9d80fe)) | Translation of the regarded options in [02: How to contact tutors](../design-decisions/dd-02.md) entries | Adding symbols, Translation from German to English, while maintaining the Markdown format | **Prompts used and methodology:** **1.** Bitte füg in meine Tabelle folgende symbole ein: ✔️❌. Das ist meine Tabelle, behalte das markdown format ein: **2.** Bitte übersetzte diese Tabelle inhaltsgemäß von deutsch zu englisch . Ändere nichts an dem Inhalt. Bitte behalte auch das Markdown format bei: **Link to the ChatCBT-Conversation:** https://chatgpt.com/share/6b13fc7f-4ce4-83ed-ada6-b3c90b9d80fe |
| 05 | ChatGBT ([Shared Conversation](https://chatgpt.com/share/6b1489ee-c260-83eb-9e0b-988b5e6d1b80)) | Translation of the HTML-pages nachhilfe_suchen.html and nachhilfe_anbieten.html to match the design decision: [07: Language of the Application](../design-decisions/dd-07.md) | Translation from English to German | **Prompts used and methodology:** **1.** Wir möchten unsere Applikation einheitlich auf deutsch machen, ich habe sie bis jetzt aber auf englisch gemacht. bitte übersetzte es auf deutsch und behalte den inhalt bei: **2.** das selbe hier: **Link to the ChatCBT-Conversation:** https://chatgpt.com/share/6b1489ee-c260-83eb-9e0b-988b5e6d1b80 |


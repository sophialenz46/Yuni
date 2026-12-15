# Sophia Lenz

## Meta-Goals

### Target grade

My target grade is between 1.0 and 1.3.

### Personal goals

As part of this module, I aim to develop and expand my knowledge of the Python programming language. I also want to learn how to make well-informed and goal-oriented design decisions. Another objective is to become proficient in using GitHub so that I can use it independently and confidently in my future professional career. Furthermore, I would like to gain a deeper understanding of website backend development and learn how the underlying technical processes work.

---

## Eidesstattliche Erklärung

**[Sophia Lenz, Matrikelnr.: 77204989208]**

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

I was responsible for the design and implementation of the **Community feature (Forum + WhatsApp Groups)** in Yuni.

My responsibilities included developing the Community navigation, implementing functionality for browsing and sharing WhatsApp group links, and enabling students to create forum posts and reply to existing discussions. I also implemented search and category filtering to help students find relevant content.

On the backend, I managed the related database tables (`beitrag`, `antwort`, `gruppe`) and developed two authenticated REST API endpoints for retrieving forum posts and WhatsApp group links. This included implementing JSON responses, query parameters, input validation, and consistent error handling.

### Step-by-step walkthrough

**Preparation**

1. Start the app with `flask run` and open `http://127.0.0.1:5000/insert/sample` to load the sample data.
2. Log in with the demo account: `demo@stud.hwr-berlin.de` / `demo1234`.
3. Click "Community" in the navigation to access "Forum" and "WhatsApp-Gruppen".

**1. Create and answer forum questions**

1. Click "Forum". Under "Aktuelle Beiträge", posts are displayed newest first, including their category, reply count and relative creation time.
2. Search for posts using "Beiträge suchen..." or filter them using "Nach Kategorie filtern:".
3. Under "Stelle deine Frage", enter a question, select a category and click "Frage stellen". The new post appears in the overview.
4. Click on a question to open its detail page, which displays the author, category and existing replies.
5. Enter a reply under "Deine Antwort" and click "Antworten". Return via "Zurück zum Forum" and verify that the reply count has increased.

**2. Search and share WhatsApp groups**

1. Click "WhatsApp-Gruppen". Each group displays its name, category and invitation link.
2. Search using one or multiple keywords in "Gruppen suchen..." or filter the groups by category.
3. Click "Gruppe beitreten" to open the invitation link outside of Yuni.
4. Under "WhatsApp-Gruppe teilen", enter a group name, provide an invitation link, select a category and click "Gruppe teilen". The new group appears in the overview.
5. Invalid or duplicate WhatsApp invitation links are rejected with an error message.

**3. Manage own contributions**

1. Click "Mein Profil" to view your own forum posts ("Meine Beiträge"), replies ("Meine Antworten") and shared WhatsApp groups.
2. Click "Beitrag ansehen" to open the corresponding forum discussion.
3. Click "Löschen" on one of your contributions and confirm the deletion. Users can only delete their own contributions.

**4. Community APIs (`GET /api/forum/` and `GET /api/gruppenlinks/`)**

1. While logged in, open `http://127.0.0.1:5000/api/forum/` or `http://127.0.0.1:5000/api/gruppenlinks/`. Both endpoints return JSON in the form `{"anzahl": …, "eintraege": [ … ]}`.
2. Test keyword search and category filtering, e.g., `/api/forum/?q=Prüfungen` or `/api/gruppenlinks/?kategorie=1`.
3. An invalid category (`?kategorie=abc`) returns status `400`; without login (e.g., in a private window), both endpoints return status `401` in the shared error format `{"title": …, "status": …, "detail": …}`.

Both endpoints are described in [`static/api/openapi.yaml`](../../static/api/openapi.yaml) and the [API documentation](../05-api.md).

### Proof of ownership

| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| Implement Community page and navigation between WhatsApp Groups and Forum |[248de89](https://github.com/sophialenz46/Yuni/commit/248de89e21aa75c22a98c2eb94f63812552732b9), [9ac187f](https://github.com/sophialenz46/Yuni/commit/9ac187fabea8b1f14cef37ec776e6c1f6a29128a), [ae663d3](https://github.com/sophialenz46/Yuni/commit/ae663d38c7d3faa41cec0c3870f13ea422b28057) | HTML & CSS Documentation, [Quackit – CSS Colors](https://www.quackit.com/css/color/), [MDN – Structuring Content](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content), [HWR Berlin – HTML & CSS Notebook](https://hwrberlin.github.io/fswd/html-css.html) |
| Implement WhatsApp group overview (`GET /community/gruppen`) | [6fe8939](https://github.com/sophialenz46/Yuni/commit/6fe8939), [7403a6f](https://github.com/sophialenz46/Yuni/commit/7403a6f)| Flask Documentation, [HWR – SQLAlchemy Notebook (Section 7)](https://hwrberlin.github.io/fswd/sqlalchemy.html) |
| Implement WhatsApp group sharing (`GET`, `POST /community/gruppen/teilen`) | [f982ee0](https://github.com/sophialenz46/Yuni/commit/f982ee0), [bf79df8](https://github.com/sophialenz46/Yuni/commit/bf79df8)| Flask Documentation, [HWR – User Interfaces Notebook](https://hwrberlin.github.io/fswd/user-interfaces.html), [HWR – SQLAlchemy Notebook](https://hwrberlin.github.io/fswd/sqlalchemy.html) |
| Implement validation of WhatsApp invitation links and prevent duplicates |[6eeb84a](https://github.com/sophialenz46/Yuni/commit/6eeb84a), [34e7c2c](https://github.com/sophialenz46/Yuni/commit/34e7c2c), [4e26124](https://github.com/sophialenz46/Yuni/commit/4e26124c47eb1a0000ba7ab8023eb8ce9c0f34ef)| Flask Documentation, [HWR – User Interfaces Notebook](https://hwrberlin.github.io/fswd/user-interfaces.html), [HWR – SQLAlchemy Notebook](https://hwrberlin.github.io/fswd/sqlalchemy.html)|
| Implement Forum overview (`GET /community/forum`) with categories and newest posts first |[f917cc0](https://github.com/sophialenz46/Yuni/commit/f917cc0)| Flask Documentation |
| Implement reply counts and relative timestamps for forum posts | [318b3c2](https://github.com/sophialenz46/Yuni/commit/318b3c2812e54d3fe451ec515bbbb16d7dd888df) | [Python Documentation – datetime](https://docs.python.org/3/library/datetime.html), [HWR – SQLAlchemy Notebook (Section 5.2)](https://hwrberlin.github.io/fswd/sqlalchemy.html#the-todo-and-list-classes) |
| Implement creating forum questions (`GET`, `POST` `/community/forum/frage`) | [eb80a5d](https://github.com/sophialenz46/Yuni/commit/eb80a5d) | [Flask Documentation](https://flask.palletsprojects.com/en/stable/), [HWR – User Interfaces Notebook](https://hwrberlin.github.io/fswd/user-interfaces.html), [HWR – SQLAlchemy Notebook (Section7)](https://hwrberlin.github.io/fswd/sqlalchemy.html) |
| Implement individual forum post pages (`GET /community/forum/<id>`) | [581e2c2](https://github.com/sophialenz46/Yuni/commit/581e2c24f3a164cfd0496ca410713a3e07fac0dc) | [HWR – Full-stack web development (Sections 2.1, 4.2–4.3)](https://hwrberlin.github.io/fswd/fswd-intro.html), [HWR – SQLAlchemy Notebook (Sections 7–8)](https://hwrberlin.github.io/fswd/sqlalchemy.html) |
| Implement forum replies (`POST /community/forum/<id>/antwort`) | [969b958](https://github.com/sophialenz46/Yuni/commit/969b9582ff4572ba8a9f2304862e4fe0e6acd0f2) | [HWR – Full-stack web development](https://hwrberlin.github.io/fswd/fswd-intro.html), [HWR – SQLAlchemy Notebook (Section 7)](https://hwrberlin.github.io/fswd/sqlalchemy.html) |
| Create database tables `Beitrag`, `Antwort`, and `Kategorie` with relationships to users, degree programs, and modules | [1729b96](https://github.com/sophialenz46/Yuni/commit/1729b96ea1e7ce95b8846edcb5c8d1f8e82f120a) | SQLAlchemy Documentation, [HWR – SQLAlchemy (Abschnitte 4 ff.)](https://hwrberlin.github.io/fswd/sqlalchemy.html) |
| Create and integrate example data for community categories, forum posts, replies, and WhatsApp group links using a shared demo user |[2783d76](https://github.com/sophialenz46/Yuni/commit/2783d76a69e2520e5029ebfbe11b3fddc4ed5906), [59691f4](https://github.com/sophialenz46/Yuni/commit/59691f43ff97cb96db0c3f592707f435da1e1e2b) | SQLAlchemy Documentation, [HWR – SQLAlchemy Notebook](https://hwrberlin.github.io/fswd/sqlalchemy.html) |
| Implement display of own forum posts, replies and WhatsApp group links in the user profile (`GET /profil`) | [527a107](https://github.com/sophialenz46/Yuni/commit/527a107), [408f57e](https://github.com/sophialenz46/Yuni/commit/408f57e), [a346f52](https://github.com/sophialenz46/Yuni/commit/a346f52) | HTML & CSS Documentation, Flask Documentation, HWR – SQLAlchemy Notebook |
| Add login protection to all community routes using `@login_required` | [c5ef4ab](https://github.com/sophialenz46/Yuni/commit/c5ef4ab421354875eb704c03c36bc01cb981a296) | Flask Documentation, internal team documentation [DD-08](../design-decisions/dd-08.md) |
| Implement keyword search for forum posts and extend WhatsApp group search to support multiple keywords | [c18120c](https://github.com/sophialenz46/Yuni/commit/c18120c593cefb526513f34f13071faa78f213de) | Python Documentation, Flask Documentation |
| Extend the existing favorite functionality implemented by [Gizem Söylemez](../contributors/Gizem-Söylemez.md) by adding favorite buttons to the community pages and improving favorite management in the user profile | [b11ed35](https://github.com/sophialenz46/Yuni/commit/b11ed35e0aed5ce3e27fd8dde2f39e42944f6ac0) | Flask Documentation, Jinja Documentation |
| Implement deletion of own forum posts, replies and WhatsApp group links|[92ab3df](https://github.com/sophialenz46/Yuni/commit/92ab3dfce20729d943402f4d1f691af46afb9d19), [386c334](https://github.com/sophialenz46/Yuni/commit/386c3347b62002d2186114881fe4691590fe9346), [0500804](https://github.com/sophialenz46/Yuni/commit/05008046a74272bdaee516f36b29f608ee65224d)  | HWR – Flask Notebook, HWR – SQLAlchemy Notebook|
| Implement Forum API (`GET /api/forum`) with JSON responses and authentication | [9a7b0c3](https://github.com/sophialenz46/Yuni/commit/9a7b0c39e9f55d8202ae4bcbee27f4c1dc1570c9), [488e8f9](https://github.com/sophialenz46/Yuni/commit/488e8f944dac422050b68b9d8cd277297ec3710d), [1b67fa2](https://github.com/sophialenz46/Yuni/commit/1b67fa2837827af52d3ddd5ac546f8aad386718a) | Flask Documentation |
| Implement WhatsApp group links API (`GET /api/gruppenlinks`) with JSON responses and authentication | [ab96a55](https://github.com/sophialenz46/Yuni/commit/ab96a5574b3561268acf8c2162285856a9b516c5), [4e94939](https://github.com/sophialenz46/Yuni/commit/4e9493933cc9cfb3c70a34e22e8bf56b4949e628), [51bf283](https://github.com/sophialenz46/Yuni/commit/51bf283145058496003bedca890875dcaf18be79) | Flask Documentation |
| Document Forum and WhatsApp group links APIs, including OpenAPI specifications, example requests and error responses | [f4b2231](https://github.com/sophialenz46/Yuni/commit/f4b22319c82da304dd2e7c1e249ceceeb69a038f), [bf309a8](https://github.com/sophialenz46/Yuni/commit/bf309a8cd5e912c34ffd7f66f519d256361ed5b9), [9ee7215](https://github.com/sophialenz46/Yuni/commit/9ee7215ce2427e371c03bb543075103eda4d63db) , [d249321](https://github.com/sophialenz46/Yuni/commit/d2493218701cd173f869c909f80712953bc98037), [ba54846](https://github.com/sophialenz46/Yuni/commit/ba5484681be0f1087172e7e127f8a5c80eaf9423) , [4395881](https://github.com/sophialenz46/Yuni/commit/4395881eab241c5a24f1e34d4e5d9193a4d2d130)| Flask Documentation |

---

## Portfolio Ownership

I owned Portfolio **B** in our **4-person** team.

| Portfolio Task | Concrete Tasks at Yuni | Proof |
| :-- | :-- | :-- |
| **Discovery Process** | | |
| Plan discovery activities | Define and justify the research questions, the target group (students at HWR), and the research method.|[d91ce4a](https://github.com/sophialenz46/Yuni/commit/d91ce4ac5f97e12a23d090667af6e2a6071d3074)|
| Maintain discovery evidence| Store the survey and its results as raw material in the evidence folder and keep evidence clearly separated from assumptions.|[587ebaa](https://github.com/sophialenz46/Yuni/commit/587ebaa5b9061666a0f668c5e39ede69f5d247cf) |
| Identify discovery gaps | Check which statements in the value proposition and happy paths are not supported by the survey and note open questions for further investigation.| [cea1171](https://github.com/sophialenz46/Yuni/commit/cea117172567ebccf466dbfc1c4868605ea8b7fa)|
| **App Scope** | | |
| Synthesize discovery findings | Translate survey results into Demand Side, Supply Side, and the three core application features. |[8f72e89](https://github.com/sophialenz46/Yuni/commit/8f72e89), [ab0b0b3](https://github.com/sophialenz46/Yuni/commit/ab0b0b3)|
| **Data Integration** | | |
| Integrate the data model | Combine all database entities and association tables from the individual vertical features into one consistent Entity-Relationship Diagram (ERD) with uniform naming conventions. | [77ec260](https://github.com/sophialenz46/Yuni/commit/77ec26044409d45ecc775cc0d72c55c74f65625c), [15541b8](https://github.com/sophialenz46/Yuni/commit/15541b8bcea8cfce9cb5e255e1f3917ca588e80e), [f3dd6f2](https://github.com/sophialenz46/Yuni/commit/f3dd6f262ff089f4df1b87bb079a547e3ee6d252), [4e00428](https://github.com/sophialenz46/Yuni/commit/4e00428dee8a41734ed18ba5fdd24ef8a8328e0a), [d8e7aa1](https://github.com/sophialenz46/Yuni/commit/d8e7aa1bc5ae1fc9e4b9b0a9ba3312087ef46896), [3fc0433](https://github.com/sophialenz46/Yuni/commit/3fc0433dcd3e1fbd74e9dd2c2733dcc2d3473a94), [7f74a91](https://github.com/sophialenz46/Yuni/commit/7f74a9120fdf98c14621bf7967cc42fd88694d2a), [271980c](https://github.com/sophialenz46/Yuni/commit/271980ce8d4431b540a3f92cb11b04a00447e580) |
| Coordinate data constraints | Ensure primary keys, foreign keys, uniqueness constraints, and deletion rules. This includes unique email addresses and usernames, preventing duplicate favorites and WhatsApp group links, and ensuring correct data deletion when an account is deleted. |[200c083](https://github.com/sophialenz46/Yuni/commit/200c083d6fc5d3a30b6e5959dd78f869ebce6c1d), [7081fb0](https://github.com/sophialenz46/Yuni/commit/7081fb0904e305ad6a3c8d03ff4db777fe95f8c2), [4a05ed6](https://github.com/sophialenz46/Yuni/commit/4a05ed6c10105683651bb60520df376ac1021f65)|
| Review schema changes | Ensure database changes from different vertical features do not introduce duplicate concepts or inconsistent relationships. Shared tables such as `studiengang` and `modul` must be reused across features. Ensure consistent naming conventions and relationships throughout the database schema. | [752079b](https://github.com/sophialenz46/Yuni/commit/752079b7ffc0e21ba4a0f9811723cb89ea11c541), [4b450c8](https://github.com/sophialenz46/Yuni/commit/4b450c8), [44e3129](https://github.com/sophialenz46/Yuni/commit/44e312947fbad3670873130b93c0db6db3b23bd6), [fad0f8d](https://github.com/sophialenz46/Yuni/commit/fad0f8da95e3f4d037a269f6f84c1dde7fc919cd), [271980c](https://github.com/sophialenz46/Yuni/commit/271980ce8d4431b540a3f92cb11b04a00447e580), [4a05ed6](https://github.com/sophialenz46/Yuni/commit/4a05ed6c10105683651bb60520df376ac1021f65) |
| Verify database readiness | Verify that database initialization works, the SQLite database contains functional example data, and the documented ERD matches the actual implementation. |**Completed:** Successfully verified database initialization, sample data, database integrity and foreign key consistency. Confirmed that the implemented data model matches the documented ERD. Removed obsolete, empty tables from the local SQLite database while preserving all existing data. Verified the functionality of all vertical features.|

---
## Design Decisions that I led

- [01: How to access the database - SQL or SQLAlchemy](../design-decisions/dd-01.md)
- [05: Community communication - internal forum or real-time chat](../design-decisions/dd-05.md)
- [06: Management of user-generated content – delete or hide](../design-decisions/dd-06.md)
- [11: CSS organization – centralized, page-based or feature-based stylesheets](https://github.com/sophialenz46/Yuni/blob/main/docs/design-decisions/dd-11.md)


---
## AI Directory

| # | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :-- | :-- | :-- | :-- |
| 01 | ChatGPT | CSS Styling | `static/css/style_community.css` | Used AI to assist with analyzing the CSS code, identifying potential errors, and determining why the community forum page was no longer being displayed. [ChatGPT conversation](https://chatgpt.com/share/6b101365-fe20-83eb-9ca1-803ef1c7a119)<br><br>**Prompt:** CSS-Datei: community.css (siehe eingefügten Code). Frage: Ich habe versucht, in der Profilbox einen grünen Hintergrund für die Fragen einzufügen. Allerdings funktioniert die Darstellung nicht wie gewünscht. Seit meiner Änderung wird außerdem das Forum nicht mehr angezeigt.|
| 02 | ChatGPT | Image Generation | `docs/product-discovery/`, `docs/assets/images/` | Used AI to generate two images for the product discovery documentation. [ChatGPT conversation](https://chatgpt.com/share/6b131ef9-88b0-83ed-9112-95d1be7d0322)<br><br>**Prompt:** Erstelle zwei Bilder anhand der vorgegebenen Vorlagen: eine Value Proposition Canvas basierend auf den Sticky Notes und ein Persona-Profil der Zielgruppe anhand der Yuni-Umfrage. Verwende ausschließlich die bereitgestellten Informationen und gestalte beide Bilder möglichst simpel und inhaltlich korrekt. |
| 03 | ChatGPT | Comparing the latest version of the `db.py` file with the existing Entity-Relationship Diagram (ERD) | `02-data-model.md`| Used AI to assist with comparing the latest version of the `db.py` file with the existing Entity-Relationship Diagram (ERD), identifying changes made by team members, and determining which changes were not yet reflected in the ERD, without requesting code suggestions or modifications. [ChatGPT conversation](https://chatgpt.com/share/6b1d4a8a-4814-83eb-8852-a9cf2e3bca6c) <br><br>**Prompt:** Das ist die aktuellste Version meiner db.py, dadurch das meine Kommilitonen vieles verändert haben nach meinem letzten ERD stand weiss ich nicht mehr was alles verändert wurde. Kannst du für mich einmal überprüfen, welche Veränderungen in der aktuellen db.py noch nicht im ERD vorhanden sind. Aber bitte nur die Veränderungen nennen zwischen dem db.py und meinem aktuellen ERD, keinen Code Vorschlage oder ähnliches.|
| 04 | ChatGPT | Used AI to create a table and and formatting links in markdown format | `dd-11.md`| Used AI to assist with creating a table and formatting links in Markdown for the project documentation. [ChatGPT conversation](https://chatgpt.com/share/6b1f1b7b-658c-83eb-b39e-4f765eebaa1c) <br><br>**Prompt:** Can you convert my notes on the advantages and disadvantages of different CSS organization approaches into a Markdown table and format the provided GitHub commit links and references as Markdown links?|
| 05 | ChatGPT | Used AI to generate the Persona and Value Proposition Canvas picture in English | `Target Users + Problems`, `Solution Elements`| Used AI to translate the text in the picture Persona and Value Proposition Canvas to match the documentation language. [ChatGPT conversation](https://chatgpt.com/share/6b1fd1f1-2838-83eb-9577-b67c894ff177) <br><br>**Prompt:** Übersetze mir diese beiden Bilder einmal auf Englisch. Das Design der Bilder sowie der Inhalt sollen dabei identisch bleiben.|
| 06 | ChatGPT |Used AI to translate my existing documents and texts from German into English and to generate English versions of the Persona and Value Proposition Canvas visuals. | `Product Discovery`, `Design Decisions`, `Read me/docs`| Used AI to translate the text in the picture Persona and Value Proposition Canvas to match the documentation language. [ChatGPT conversation](https://chatgpt.com/share/6b20680b-5978-83eb-a06f-0125c9adefe9) <br><br>**Prompt:** Übersetze für mich folgenden Text ins englische: [.....]|

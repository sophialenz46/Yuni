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
| Maintain the central user journey | Ensure that all vertical features form one coherent flow: start page, registration and login, welcome page, tutoring search, study guides and profile. | [a724484](https://github.com/sophialenz46/Yuni/commit/a724484), [1ce6a4c](https://github.com/sophialenz46/Yuni/commit/1ce6a4c), [17dcd35](https://github.com/sophialenz46/Yuni/commit/17dcd35), [6dfb39c](https://github.com/sophialenz46/Yuni/commit/6dfb39c), [3e23c24](https://github.com/sophialenz46/Yuni/commit/3e23c24), [93e5f9a](https://github.com/sophialenz46/Yuni/commit/93e5f9a), [fc9ef15](https://github.com/sophialenz46/Yuni/commit/fc9ef15)|
|Integrate navigation and page structure | Provide a shared base template (base.html) with navigation and footer, make all pages extend it and keep page headers consistent and keep colors, fonts, headings, links and shadows in central CSS rules (`colors.css`, `style.css`) instead of repeating them per page.|[9e96476](https://github.com/sophialenz46/Yuni/commit/9e96476), [475e679](https://github.com/sophialenz46/Yuni/commit/475e679), [6086b5e](https://github.com/sophialenz46/Yuni/commit/6086b5e), [7d85b19](https://github.com/sophialenz46/Yuni/commit/7d85b19), [1f20e03](https://github.com/sophialenz46/Yuni/commit/1f20e03), [cc0566a](https://github.com/sophialenz46/Yuni/commit/cc0566a), [b7c1de5](https://github.com/sophialenz46/Yuni/commit/b7c1de5), [32b2fa8](https://github.com/sophialenz46/Yuni/commit/32b2fa8), [5191eec](https://github.com/sophialenz46/Yuni/commit/5191eec), [17f7586](https://github.com/sophialenz46/Yuni/commit/17f7586), [e3f2e1e](https://github.com/sophialenz46/Yuni/commit/e3f2e1e), [edd9aa1](https://github.com/sophialenz46/Yuni/commit/edd9aa1), [9f3de65](https://github.com/sophialenz46/Yuni/commit/9f3de65), [e3f90b3](https://github.com/sophialenz46/Yuni/commit/e3f90b3), [577133c](https://github.com/sophialenz46/Yuni/commit/577133c), [9d785be](https://github.com/sophialenz46/Yuni/commit/9d785be), [eb37706](https://github.com/sophialenz46/Yuni/commit/eb37706), [a36d99e](https://github.com/sophialenz46/Yuni/commit/a36d99e), [0f86630](https://github.com/sophialenz46/Yuni/commit/0f86630), [787effa](https://github.com/sophialenz46/Yuni/commit/787effa), [b11e409](https://github.com/sophialenz46/Yuni/commit/b11e409), [40e4970](https://github.com/sophialenz46/Yuni/commit/40e4970), [a723a2a](https://github.com/sophialenz46/Yuni/commit/a723a2a); [DD-13](../design-decisions/dd-13.md)|
|Integrate forms and feedback|Ensure consistent labels, success and error messages and empty states in all forms and lists.|[3d3b915](https://github.com/sophialenz46/Yuni/commit/3d3b915), [b195900](https://github.com/sophialenz46/Yuni/commit/b195900), [2dc39dd](https://github.com/sophialenz46/Yuni/commit/2dc39dd)|
|Maintain UI terminology| Ensure one term per concept in app and documentation (e.g "Studien-Guides", informal "du", German page language). | [817751f](https://github.com/sophialenz46/Yuni/commit/817751f), [2d33ed8](https://github.com/sophialenz46/Yuni/commit/2d33ed8), [36fdb91](https://github.com/sophialenz46/Yuni/commit/36fdb91), [6169994](https://github.com/sophialenz46/Yuni/commit/6169994), [7dce582](https://github.com/sophialenz46/Yuni/commit/7dce582), [207a648](https://github.com/sophialenz46/Yuni/commit/207a648); [DD-07](../design-decisions/dd-07.md) |
|**Design + Code**|||
|Enforce software-design boundaries|Ensure compliance with the mandatory structure: no JavaScript except Bootstrap's, only Flask, Jinja2 and SQLite.|*15.12.:* Final check: only Flask, Jinja2 and SQLite and no JavaScript |
|Integrate cross-cutting code conventions| Agree on shared conventions: naming of route functions, consistent CSS units, static files via url_for, @login_required for access control,abort(403) for actions on other users data, 404 for unknown IDs.|[c39203a](https://github.com/sophialenz46/Yuni/commit/c39203a), [67f14b3](https://github.com/sophialenz46/Yuni/commit/67f14b3), [7700a88](https://github.com/sophialenz46/Yuni/commit/7700a88), [c9e68ea](https://github.com/sophialenz46/Yuni/commit/c9e68ea), [4a94234](https://github.com/sophialenz46/Yuni/commit/4a94234), [aea464a](https://github.com/sophialenz46/Yuni/commit/aea464a), [8e4aedd](https://github.com/sophialenz46/Yuni/commit/8e4aedd)|
|Monitor code integration|Keep main runnable while all members commit directly to main; detect and resolve any (merge-) conflicts.|_**18.11.:**_ I proposed working rules for committing directly to main in our team meeting: 1. pull before starting work, 2. announce changes to shared files (app.py, db.py, requirements.txt, base.html, style.css) beforehand and confirm once pushed, 3. start the app and check that all pages load before every push, 4. always keep commit messages clear and understandable.|

---

## Design Decisions that I led

- [07: Language of application](../design-decisions/dd-07.md)
- [13: Shared design rules - central variables and rules or values per page](../design-decisions/dd-13.md)

---

## AI Directory
| # | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :-- | :-- | :-- | :-- |
| 01 | ChatGPT | Help with Git: renaming template files that only differ in upper and lower case | `templates/*.html` ([7700a88](https://github.com/sophialenz46/Yuni/commit/7700a88), [c9e68ea](https://github.com/sophialenz46/Yuni/commit/c9e68ea)) | I renamed the templates to lower case to follow our naming rule, but Git did not show any change. The AI explained that macOS and Git ignore changes that only affect upper and lower case and suggested renaming the files with `git mv`. I ran the commands myself, checked the result with `git status` and committed the changes. [ChatGPT conversation](https://chatgpt.com/share/6b214750-f864-83eb-9a2a-eea3f9f19818)<br><br>**Prompt:** Hallo ich habe ein Projekt bei VS Code mit html templates und arbeite mit meiner gruppe auch bei GitHub, ich habe grad die template namen geändert, also nur die gross und Kleinschreibung, aber es wird mir nicht als change angezeigt, was ich comitten kann und dadurch gibt es im repository keine Änderung |
| 02 | ChatGPT | Help with embedding the logo as an image in the navigation | `templates/base.html`, `static/css/style.css` ([577133c](https://github.com/sophialenz46/Yuni/commit/577133c)) | I had already linked the logo file with `url_for('static', …)` and tried several times to show it in the navigation, but it was not displayed. ChatGPT pointed out that my path was correct, but that an image needs the `<img>` element instead of only an `<a>` element, and suggested a link to the start page with `href="/"` and an `alt` text. I added the `<img>` element inside my link and the text "Yuni", and wrote the CSS for the logo myself (`nav h1 a`, `nav h1 a:hover`, `nav h1 img`). [ChatGPT conversation](https://chatgpt.com/share/6b214974-e9ac-83ed-9e4e-a0ca826e9587)<br><br>**Prompt:** Ich möchte mit flask ein bild für ein logo in mein html einbinden. ich kenne es bisher nur über eine andere art wie mit einem Pfad /static/... etc ich habe es grad versucht aber es wirkt nicht und ich weiss nicht wieso was könnte falsch sein: `<h1> <a href="{{ url_for('static', filename='images/logo.svg')}}" >Yuni </a> </h1>` |
| 03 | ChatGPT | General Python question: two attributes with the same name in one class | `db.py` ([b7f22a9](https://github.com/sophialenz46/Yuni/commit/b7f22a9), [22dbb3e](https://github.com/sophialenz46/Yuni/commit/22dbb3e)) | While adding the relationships between the tables, I was not sure what happens if two different attributes in a Python class have the same name. ChatGPT confirmed with general examples that the second definition overwrites the first. In the class `Benutzer`, the names `angebote`, `beitraege` and `gruppen_links` were already used for the content a user created. Relationships with the same names for the favorites would have overwritten them, so I chose my own names (`favoriten_angebote`, `favoriten_beitraege`, `favoriten_gruppen_links`). [ChatGPT conversation](https://chatgpt.com/share/6b214c0c-ed14-83eb-892c-58507a758c7a)<br><br>**Prompt:** Was passiert wenn in einer Python Klasse zweimal zwei eigentlich unterschiedliche Attribute mit dem selben Namen definiert werden? Gilt dann nur das zweite also überschreibt das zweite das erste dann sozusagen ? |
| 04 | ChatGPT | Check of my idea for the data structure of the study guide bullet points | `db.py` ([d4efba8](https://github.com/sophialenz46/Yuni/commit/d4efba8)) | The PDF versions of the guides show bullet points under each heading, but my table `GuideAbschnitt` only stored one text block. My idea was a third table `GuidePunkt`, and I asked ChatGPT whether this would be correct, explicitly without help with the code. ChatGPT confirmed the 1:n structure Guide → GuideAbschnitt → GuidePunkt. [ChatGPT conversation](https://chatgpt.com/share/6b214d0d-80c4-83eb-9bcf-41fe80b224ce)<br><br>**Prompt:** diese Tabellen sind für studienguides gedacht für meine Web App ich hab aber noch pdf Versionen davon und in den pdf Versionen sind es halt richtig stich punkte in den abschnitten also unter den Überschriften ist nicht ein Riesen text block, sondern es sind stichpunkte, wie kann ich das machen dass die abschnitte halt nicht als text block sondern in einzelnen stichpunkten angezeigt werden, ich habe überlegt eine weitere tabelle zu erstellen aber bin mir nicht sicher, ob das richtig wäre, zb guidepunkt wäre diese Überlegung korrekt, erstmal keine Hilfe beim code |
| 05 | ChatGPT | General explanation: why the order matters when deleting data in related tables | `db.py` (deletion order in the sample data, [654f1f1](https://github.com/sophialenz46/Yuni/commit/654f1f1)) | After adding the third guide table `GuidePunkt`, I did not fully understand why the order of deleting matters. ChatGPT explained with a general example (users, orders, order items) that tables with a foreign key depend on their parent table and that you delete from the inner level to the outer level ("child first, parent last"). I applied this principle myself to the guide tables and wrote the deletion order in the sample data (`GuidePunkt` → `GuideAbschnitt` → `Guide`). [ChatGPT conversation](https://chatgpt.com/share/6b214e7b-e418-83eb-8451-9ffcef6b1c68)<br><br>**Prompt:** wieso ist es wenn man zb mit sql alchemy arbeitet und Tabellen löscht so wichtig sachen nach Reihenfolge zu löschen ist es sehr schlimm wenn man keine Reihenfolge einhält ? | 
| 06 | ChatGPT | Proofreading of my study guide texts "Praktikum" and "Bachelor- und Masterarbeit" | `static/pdf/praktikum_guide.pdf`, `static/pdf/bachelor_masterarbeit_guide.pdf` ([7eda19e](https://github.com/sophialenz46/Yuni/commit/7eda19e)), `beispieldaten.py` ([eba003e](https://github.com/sophialenz46/Yuni/commit/eba003e), [dc75c48](https://github.com/sophialenz46/Yuni/commit/dc75c48)) | I wrote the content of the guides myself from my own research and experience as an HWR student and also asked other students. I asked ChatGPT to check the texts for spelling and grammar mistakes and for sentences that sound bad. I corrected the spelling mistakes and took over some of the suggested wordings, partly adapted; most of the texts and the casual student style stayed as I wrote them. ChatGPT did not add any content. [ChatGPT conversation](https://chatgpt.com/share/6b215100-4e74-83ed-ac25-d74fd02881fc)<br><br>**Prompt 1:** Sind in diesem Text Grammatik oder Rechtschreib Fehler oder Dinge die als Leser sehr schlecht klingen: [text of the guide "Praktikum"]<br>**Prompt 2:** [text of the guide "Bachelor- und Masterarbeit"] |
| 07 | ChatGPT | General Python question: how to avoid a circular import | `db.py`, `beispieldaten.py` ([1611581](https://github.com/sophialenz46/Yuni/commit/1611581)) | When I moved the sample data from `db.py` into the new file `beispieldaten.py`, both files needed each other: `beispieldaten.py` imports the models from `db.py`, and `insert_sample()` in `db.py` calls the functions in `beispieldaten.py`. I asked ChatGPT in general what can be done against a circular import. From the options it explained with general examples, I chose to import `beispieldaten` inside the function `insert_sample()` and wrote the import myself. [ChatGPT conversation](https://chatgpt.com/share/6b2152a4-ecac-83eb-8b27-9ea1014f2296)<br><br>**Prompt:** was kann man machen wenn bei einem Python projekt sich zwei dateien gegenseitig importieren das nennt man ja Zirkelimport oder, was kann ich dagegen tun |
| 08 | ChatGPT | Brainstorming: using my form on a page that is rendered by another blueprint without a circular import | `forms.py`, `angebote.py` (later moved to `nachhilfe.py`), `konto.py` ([fb0aa0f](https://github.com/sophialenz46/Yuni/commit/fb0aa0f), [97e0a1f](https://github.com/sophialenz46/Yuni/commit/97e0a1f)) | The section "Meine Angebote" is on the profile page, which is rendered by the route of another blueprint (`konto.py`), but my delete form had to be sent to my own route. Importing my form class from my file into `konto.py` would have created a circular import. ChatGPT first suggested other solutions (a plain HTML form with `csrf_token()` or a context processor). My own idea was to move the form class into a shared `forms.py`, like in the lecture example, and to pass the form with `form=form`; ChatGPT confirmed this approach. I created `forms.py`, moved my existing form class `AngebotVerwaltenForm` from `angebote.py` into it and changed the routes myself. [ChatGPT conversation](https://chatgpt.com/share/6b2155e4-a210-83ed-b9c8-015e17ce5747)<br><br>**Prompt 1:** ich habe eine flask app mit blueprints und flask wtf, auf einer seite die von der route eines anderen blueprints gerendert wird möchte ich aber ein Formular mit `{{ form.method(value='DELETE') }}` an meine eigene route schicken. die fremde route übergibt aber kein Formular objekt und wenn sie aber meine Formular klasse importieren würde dann würde ein Zirkelimport entstehen. kannst du mir helfen zu brainstormen<br>**Prompt 2:** ich hatte eher überlegt forms.py als eigene datei zu machen und dann dass dann zb die route des anderen Blue Prints ein forms objekt aus meiner klasse an ihr template übergibt weil ich weiss zb dass form=form funktioniert so kannte ich es bisher halt |
| 09 | ChatGPT | Python / Flask – code comprehension: explanation of a code line from Miguel Grinberg's Flask Mega-Tutorial, which I used as help and inspiration for the favorites | `nachhilfe.py` (favorites route, [b004a66](https://github.com/sophialenz46/Yuni/commit/b004a66)) | Explanation of Python code in connection with Flask and SQLAlchemy: how database queries with `User.query`, `filter_by()` and `first()` work, and how user data is retrieved and checked. For the favorites I used the follow/unfollow pattern of Grinberg's Flask Mega-Tutorial, Part VIII as help and inspiration. I did not understand the line `user = User.query.filter_by(username=username).first()` in the `follow` route and did not want to take it over without understanding it, so I asked ChatGPT to explain it. ChatGPT explained step by step that it looks up a user by name in the database and returns the first result or `None`. I then read the Flask-SQLAlchemy documentation (Legacy Query Interface), which says that the query interface is legacy and recommends `session.execute(select(...))`. Because I already have the ID of the offer, I did not take over the line and used `db.session.get(Angebot, id)` instead, like in the lecture. At the end I asked ChatGPT for a summary of the chat, which I used for the description of this entry. [ChatGPT conversation](https://chatgpt.com/share/6b215bde-7940-83ed-a7bf-8156ea7005d4)<br><br>**Prompt 1:** was bedeutet diese zeile, was macht die ? : `user = User.query.filter_by(username=username).first()`<br>**Prompt 2:** kannst du mir bitte eine zusammen Fassung von unserem chat erstellen ich möchte das für mein ki directory nutzen |
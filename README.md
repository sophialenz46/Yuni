<picture>
  <source media="(prefers-color-scheme: dark)" srcset="static/images/yuni-logo-white.png">
  <source media="(prefers-color-scheme: light)" srcset="static/images/yuni-logo-black.png">
  <img src="static/images/yuni-logo-black.png" alt="Yuni Logo" width="250">
</picture>

Yuni is a web platform for students that simplifies everyday academic life and promotes interaction between students.
The platform provides a community area, tutoring offers and study guides for students.

## Features

- Registration only with an HWR student email address, login and logout, settings (name, username, password) and account deletion
- Tutoring: create, search and filter tutoring offers, contact tutors by email, hide or delete own offers
- Study guides for the phases of academic life
- Community: forum with questions and answers, shared WhatsApp group links
- Profile with own offers, posts, answers, group links and favorites
- JSON API for tutoring offers, forum posts, group links, study guides and the own profile

## Tech Stack

- **Frontend:** Jinja2 templates, HTML, CSS
- **Backend:** Python, Flask 3.1, Flask-WTF / WTForms, Werkzeug (password hashing)
- **Database:** SQLite with Flask-SQLAlchemy

## Contributors

- [Amine Özdemir](./docs/contributors/Amine-Özdemir.md)
- [Gizem Söylemez](./docs/contributors/Gizem-Söylemez.md)
- [Seynabou Mbaye](./docs/contributors/Seynabou-Mbaye.md)
- [Sophia Lenz](./docs/contributors/Sophia-Lenz.md)

## Installation and Launch of the Web Application

**Requirements:** Python 3.10 or newer and Git.

1. Clone the repository and open the project folder:
   ```bash
   git clone https://github.com/sophialenz46/Yuni.git
   cd Yuni
   ```
2. Create and activate a virtual environment:

   | macOS | Windows (CMD) | Windows (PowerShell) |
   | :-- | :-- | :-- |
   | `python3 -m venv venv` | `python -m venv venv` | `python -m venv venv` |
   | `source venv/bin/activate` | `venv\Scripts\activate` | `venv\Scripts\Activate.ps1` |

   The terminal now shows `(venv)` at the beginning of the line.
3. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```
4. Initialize the database:
   ```bash
   flask init-db
   ```
5. Start the app:
   ```bash
   flask run
   ```
6. Open http://127.0.0.1:5000/insert/sample in the browser to load the sample data. The page shows "Database flushed and populated with some sample data."
7. Open http://127.0.0.1:5000/ to use Yuni.

To stop the app, press `Ctrl + C` in the terminal.

### Demo accounts

| Name | Email | Password |
| :-- | :-- | :-- |
| Max Mustermann | `demo@stud.hwr-berlin.de` | `demo1234` |
| Maxeline Musterline | `maxeline.musterline@stud.hwr-berlin.de` | `maxeline1234` |

## Usage (Happy Path)

The happy path follows the demand-side and supply-side happy paths from the [value proposition](docs/01-value-proposition.md#happy-paths) and also shows the study guides, the community and the settings. It takes about 7 to 9 minutes.

**1. Start page:** 

1. Open http://127.0.0.1:5000/ without being logged in.
2. The start page shows "Uni for you. With Yuni."
3. Click "Schon registriert? Anmelden".

**2. Log in:** 

1. Enter the demo account `demo@stud.hwr-berlin.de` / `demo1234`.
2. Click "ANMELDEN".
3. The welcome page greets you with "Willkommen, Max".

To try the registration instead, click "Registrieren" on the start page and use any email address ending with `@stud.hwr-berlin.de`.

**3. Find tutoring:** 

1. Click "Nachhilfe suchen".
2. Choose "Informatik" under "Studiengang" and "Programmierung" under "Modul".
3. Click "Suchen". The offer "Python für Anfänger" by Maxeline Musterline is shown.
4. Open "Kontakt": the tutor's email address and the link "E-Mail senden" appear.

**4. Offer tutoring:** 

1. Click "Nachhilfe anbieten".
2. Enter a title, choose a module (e.g. "Datenbanken"), a learning format and a price per hour (e.g. 15) and add a description.
3. Click "Angebot erstellen".
4. You are redirected to the search page and see "Dein Nachhilfeangebot wurde erstellt." Your offer is shown at the top.

**5. Study guides:** 

1. Click "Studien-Guides".
2. Click "Guide ansehen →" on the "Ersti-Guide". The guide is shown with its sections.

**6. Community:** 

1. Click "Community".
2. Under "Stelle deine Frage", enter a question and choose a category.
3. Click "Frage stellen". You see "Deine Frage wurde erfolgreich erstellt." and the question appears under "Aktuelle Beiträge".
4. Click "WhatsApp-Gruppen" to see the shared group links.

**7. Profile:** 

1. Click "Mein Profil". Your offer is listed under "Meine Angebote" and your question under "Meine Beiträge".
2. Click "Ausblenden" on your offer. You see "Dein Angebot wurde ausgeblendet."
3. Click "Nachhilfe suchen": your offer is no longer listed.

**8. Settings:** 

1. Click "Mein Profil" and then "Einstellungen".
2. Under "Name ändern", change the last name and click "NAME SPEICHERN".
3. You see "Dein Name wurde geändert." Click "Mein Profil": the new name is shown in the profile header.

**9. Log out**

1. Click "Abmelden" in the profile header.
2. You are back on the start page and see "Du wurdest abgemeldet."

## Project Structure

```
Yuni/
├── docs/             # Project documentation
├── instance/         # SQLite database
├── static/           # CSS files, images, guide PDFs and the OpenAPI file
├── templates/        # HTML templates
├── app.py            # Main application
├── api.py            # API helper functions
├── beispieldaten.py  # Sample data for the database
├── community.py      # Community area
├── db.py             # Database integration
├── forms.py          # Form definitions and validation
├── guides.py         # Study guides area
├── konto.py          # User account management
├── nachhilfe.py      # Tutoring area
├── requirements.txt  # Required Python packages
├── .gitignore        # Files excluded from Git
├── LICENSE           # MIT license
└── README.md         # Project overview and setup instructions
```

## Documentation

The detailed project documentation is available in the [docs](./docs) directory.

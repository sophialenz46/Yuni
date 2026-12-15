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

The happy path follows the demand-side and supply-side happy paths from the [value proposition](docs/01-value-proposition.md#happy-paths) and also shows the study guides and the community. It takes about 5 to 7 minutes.

1. **Start page:** Open http://127.0.0.1:5000/ without being logged in. The start page shows "Uni for you. With Yuni." Click "Schon registriert? Anmelden".
2. **Log in:** Log in with the demo account `demo@stud.hwr-berlin.de` / `demo1234` and click "ANMELDEN". The welcome page greets you with "Willkommen, Max". (To try the registration instead, click "Registrieren" on the start page and use any email address ending with `@stud.hwr-berlin.de`.)
3. **Find tutoring:** Click "Nachhilfe suchen". Choose "Informatik" under "Studiengang" and "Programmierung" under "Modul" and click "Suchen". The offer "Python für Anfänger" by Maxeline Musterline is shown. Open "Kontakt": the tutor's email address and the link "E-Mail senden" appear.
4. **Offer tutoring:** Click "Nachhilfe anbieten". Enter a title, choose a module (e.g. "Datenbanken"), a learning format and a price per hour (e.g. 15), add a description and click "Angebot erstellen". You are redirected to the search page and see "Dein Nachhilfeangebot wurde erstellt." Your offer is shown at the top.
5. **Study guides:** Click "Studien-Guides" and then "Guide ansehen →" on the "Ersti-Guide". The guide is shown with its sections.
6. **Community:** Click "Community". Under "Stelle deine Frage", enter a question, choose a category and click "Frage stellen". You see "Deine Frage wurde erfolgreich erstellt." and the question appears under "Aktuelle Beiträge". Click "WhatsApp-Gruppen" to see the shared group links.
7. **Profile:** Click "Mein Profil". Your offer is listed under "Meine Angebote" and your question under "Meine Beiträge". Click "Ausblenden" on your offer: you see "Dein Angebot wurde ausgeblendet." When you open "Nachhilfe suchen" again, the offer is no longer listed.
8. **Log out:** Click "Mein Profil" and then "Abmelden". You are back on the start page and see "Du wurdest abgemeldet."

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

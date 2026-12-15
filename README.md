> [!WARNING]
> Test-Branch – serves exclusively as evidence for DD-07.

# Test-Branch: DD-07 – Language of the application

This branch is maintained by [Gizem Söylemez](https://github.com/sophialenz46/Yuni/blob/main/docs/contributors/Gizem-Söylemez.md) and uses a test on one page to estimate the effort for the Design Decision [DD-07: Language of the application](https://github.com/sophialenz46/Yuni/blob/main/docs/design-decisions/dd-07.md). The team decided early to keep Yuni in German only; this test supports that decision with concrete numbers.

The test was carried out on this branch only; `main` and the project database were not changed. 

## Test Setup

- Chose the study guides overview (`studienguides.html`) as test page
- Stored its 5 fixed texts with their English translation in a Python dictionary (German text -> English text)
- Added a function `uebersetzen(text, sprache)` that returns the English text if English is selected, otherwise the German text
- Added a language selection as a GET form, the route reads the language with `request.args.get('lang', 'de')`
- Passed the language and the function to the template with `render_template`

## Tested option: Translation with a Python dictionary

The translations are stored as key-value pairs in a Python dictionary. If no translation exists, the original text is shown.

| Test | Result |
|---|---|
| German page (`/guides`) | All texts German |
| English selected (`/guides?lang=en`) | The 5 fixed texts are English | 
| Unknown language (`/guides?lang=xy`) | All texts German | 
| Guide cards (phase, title, description) | Stay German because they come from the database | 

## Effort for the whole application 

| | Count |
|---|---|
| Fixed texts on the test page | 5 |
| Templates in Yuni | 15 |
| Flash messages in the Python files | about 59 |

The test page alone has 5 fixed texts. With 15 templates and about 59 flash messages, a second language would mean translating and maintaining a multiple of these texts. A complete solution would also need a language switch in the navigation (`base.html`) and the language stored in the `session`, so that it is kept on every page.

The dictionary covers texts that are fixed in the code. Content stored in the database needs a different approach: user-generated content (forum posts, replies, tutoring offers, group names) is only created at runtime and fixed content such as the guides would need changes to the data model. This would be possible but a large additional effort for Yuni. 

## Options not tested 

| Option | Reason |
|---|---|
| Flask-Babel (gettext) | Extension for Flask but it needs an additional package (`pip install Flask-Babel`). Like the dictionary, it only translates texts marked in the code, so content in the database would still stay German |
| One template per language | Every page would exist once per language. The number of templates grows with every language (languages x templates) and the maintenance effort is high. A change to one version outdates the other language version. For Yuni, this would mean 15 additional templates for English. |
| Automatic translation (e.g. Google Translate widget) | Needs JavaScript, which is prohibited in this module | 

## Sources

**Tested Option**
- [easy_i18n](https://github.com/ALawating-Rex/easy_i18n/blob/master/easy_i18n/i18n/en.json)
- [Python dictionaries](https://docs.python.org/3/tutorial/datastructures.html)
- [Python built in types](https://docs.python.org/3/builtins/stdtypes.html)
- [Python - Json (conversion table)](https://docs.python.org/3/library/json.html)
- [Flask - Quickstart (Request Object, Rendering Templates)](https://flask.palletsprojects.com/en/stable/quickstart/)
- [Centus - Python i18n Internationalization and Localization Tutorial](https://centus.com/blog/python-localization)
- [SimpleLocalize - What is a translation key?](https://simplelocalize.io/blog/posts/what-is-translation-key/)

**Research for options not tested**
***One template per language***
- [USENIX - Internationalizing Mailman (Templates)](https://www.usenix.org/legacy/event/usenix03/tech/freenix03/full_papers/warsaw/warsaw_html/node9.html)
- [CodeNote.net - Disadvantages and advantages of template files for language](https://codenote.net/en/posts/i18n-language-files-vs-template-files-tradeoffs/)

***Database content***
- [Lokalise - A developer's guide to translating dynamic content](https://lokalise.com/blog/a-developers-guide-to-translating-dynamic-content/)
- [Redgate - Best practices for Multi-Language Database Design](https://www.red-gate.com/blog/multi-language-database-design/)
- [SQLite User Forum](https://sqlite.org/forum/info/547d889f77238a36da02651ccc6d84f4be2aa7d888216a5deeedcbe5858ed766)

***Flask-Babel***
- [Flask-Babel](https://python-babel.github.io/flask-babel/)
- [Babel Command-Line Interface](https://babel.pocoo.org/en/latest/cmdline.html)

## Commit References

- [Add a dictionary and translation function for the guides overview](https://github.com/sophialenz46/Yuni/commit/67e027ba262ca67a1e0c90c2c5cc6e98efdb2987)
- [Add language selection and translated texts to the guide overview](https://github.com/sophialenz46/Yuni/commit/d1324d87a8b9a7fa157b30994fc4054c0679a07b)

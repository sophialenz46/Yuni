> [!WARNING]
> Test branch – serves exclusively as evidence for DD-05.

# Test-Branch: DD-05 – Community communication – internal forum or real-time chat

This branch is maintained by [Sophia Lenz](https://github.com/sophialenz46/Yuni/blob/main/docs/contributors/Sophia-Lenz.md) and used to investigate the different options of the Design Decision [DD-05: Community communication – internal forum or real-time chat](https://github.com/sophialenz46/Yuni/blob/main/docs/design-decisions/dd-05.md).

The experiments were conducted without modifying the main branch or the original project database.

## Test Environment Setup

- Set up a separate SQLite database (yuni_dd05_test.sqlite)
- Removed irrelevant sample data
- Added a second demo user
- Verified sample data and their relationships

The experiments were conducted using Flask, SQLAlchemy, and HTML templates.

## Option 1: Internal Forum

A forum prototype was implemented using the existing data models and the `test_forum.html` template.

| Test | Result |
|---|---|
| Display existing posts and replies | Successful |
| Create and save posts | Successful |
| Create and save replies | Successful |
| Associate replies with their corresponding posts | Successful |
| Display categories, authors, and timestamps | Successful |

## Option 2: Real-time Chat

The data model was extended with the `Chatnachricht` model, and a new `test_chat.html` template was created.

Automatic page refresh was implemented using HTML Meta Refresh at 20-second intervals.

```html
<meta http-equiv="refresh" content="20">
```

| Test | Result |
|---|---|
| Create and save messages | Successful |
| Display messages in chronological order | Successful |
| Automatically refresh the page | Successful |
| Exchange messages between two browser windows | Successful |
| Preserve unsent messages during page refresh | Failed |

Unsent messages were lost when the page refreshed automatically. The tested implementation enables near-real-time communication but does not provide true real-time communication.

## Sources

- [HWR – Full-stack web development (Sections 2.1 and 4.1–4.4)](https://hwrberlin.github.io/fswd/fswd-intro.html) – Flask routing and Jinja templates.
- [HWR – SQLAlchemy Notebook (Sections 4–7)](https://hwrberlin.github.io/fswd/sqlalchemy.html) – Database configuration, data models, relationships, sample data and CRUD operations.
- [HWR – User Interfaces Notebook (Sections 2.1–2.2)](https://hwrberlin.github.io/fswd/user-interfaces.html) – Form handling and input validation.
- [MDN Web Docs – HTML Meta Refresh](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta) – Automatic page refresh for the chat prototype.

## Commit References

- [Revise DD-05](https://github.com/sophialenz46/Yuni/commit/5547be2ff51d577fdaba2f0c2bb753d980a24519)
- [Configure a separate test database for DD-05](https://github.com/sophialenz46/Yuni/commit/e57e1017eaba1ad7a7bd8833f43457a9905b3dd6)
- [Remove irrelevant sample data for DD-05](https://github.com/sophialenz46/Yuni/commit/e242535da23b564fe1bf8ca5c894a966d2e4156b)
- [Add relevant test data for DD-05](https://github.com/sophialenz46/Yuni/commit/2218f95e0feea61234e7f5aeae85625b7892a76a)
- [DD-05: Implement test forum with database integration](https://github.com/sophialenz46/Yuni/commit/213a29b2f0bc7600569da28a56b27df5dfcbad4f)
- [DD-05: Test internal forum](https://github.com/sophialenz46/Yuni/commit/b33ac28c0551337be5815e9bd9666287d7fe6d86)
- [Extend data model to include chat messages](https://github.com/sophialenz46/Yuni/commit/351a6bee94f67e41f0d30510a97c416a03e9e65d)
- [Implement and test real-time chat](https://github.com/sophialenz46/Yuni/commit/41198e4c665295b4d762b50daea1c9a05bb54124)
- [Document test procedure and results](https://github.com/sophialenz46/Yuni/commit/09e31da733211a60293b5afdcf0aeda6795a639e)

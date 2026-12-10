> [!IMPORTANT]
> Test branch – serves exclusively as proof for DD-05.

# Test Branch: DD-05 – Community communication – internal forum or real-time chat

This branch is used to investigate the different options of the Design Decision [DD-05: Community communication – internal forum or real-time chat](https://github.com/sophialenz46/Yuni/blob/main/docs/design-decisions/dd-05.md).

The experiments were conducted without modifying the main branch or the original project database.

## Test Environment Preparation

- Configured a separate SQLite database (`yuni_dd05_test.sqlite`)
- Removed irrelevant sample data
- Added a second demo user
- Verified the sample data and its relationships

The experiments were conducted using Flask, SQLAlchemy and HTML templates.

## Option 1: Internal Forum

A forum prototype was implemented using the existing database models and the template `test_forum.html`.

| Test | Result |
|---|---|
| Display existing posts and replies | Successful |
| Create and store posts | Successful |
| Create and store replies | Successful |
| Assign replies to corresponding posts | Successful |
| Display categories, authors and timestamps | Successful |

## Option 2: Real-time Chat

The database model was extended with the `Chatnachricht` table, and the template `test_chat.html` was created.

Automatic page refresh was implemented using HTML Meta Refresh with an interval of 20 seconds.

```html
<meta http-equiv="refresh" content="20">
```

| Test | Result |
|---|---|
| Create and store messages | Successful |
| Display messages chronologically | Successful |
| Automatically refresh the page | Successful |
| Exchange messages between two browser windows | Successful |
| Preserve unsubmitted messages during refresh | Failed |

Unsubmitted messages were lost during automatic page refresh. The tested implementation enables near-real-time communication rather than actual real-time communication.

## Additional Source

- [MDN Web Docs – HTML Meta Refresh](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/http-equiv)
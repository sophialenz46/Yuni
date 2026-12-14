> [!WARNING]
> **Outdated test branch**

# Test-Branch: DD-02 – Contact via Email (Option 1)

This branch is maintained by [Seynabou Mbaye](https://github.com/sophialenz46/Yuni/blob/main/docs/contributors/Seynabou-Mbaye.md) and used to investigate **Option 1 "Email only"** of the Design Decision [DD-02: How to contact tutors](https://github.com/sophialenz46/Yuni/blob/main/docs/design-decisions/dd-02.md).

The experiment was conducted without modifying the main branch. After the decision for this option, it was integrated into `main` without the test data ([c21ee2a](https://github.com/sophialenz46/Yuni/commit/c21ee2a)).


## Test Environment Setup

- Added sample tutoring offers and their tutors to the database
- Loaded the offers in the route `nachhilfe_suchen` with SQLAlchemy instead of hardcoded sample tutors in the template

The experiment was conducted using Flask, SQLAlchemy, and Jinja templates.


## Option 1: Email only

The contact button on the search page was given a `mailto:` link that contains the email address of the respective tutor.

| Test | Result |
|---|---|
| Load tutoring offers from the database | Successful |
| Display offers dynamically with a Jinja loop | Successful |
| Open the email program with the tutor's address as recipient | Successful, if a mail app is configured |
| Open an email without a configured mail app | Failed – Windows only asks the user to choose an app |

Manually tested on 05.12.2026. The `mailto:` link only works if an email application is configured on the device. This is a barrier for students who only use webmail (e.g. their HWR mailbox in the browser). To soften this, the tutor's email address is also displayed as text so it can be copied (see *Decision* in DD-02).

## Sources

- [HWR – SQLAlchemy Notebook](https://hwrberlin.github.io/fswd/sqlalchemy.html) – Data models, sample data and queries.
- [HWR – Full-stack web development](https://hwrberlin.github.io/fswd/fswd-intro.html) – Flask routing and Jinja templates.

## Commit References

- [Store test data in the database](https://github.com/sophialenz46/Yuni/commit/1e2f020fc0b244897bdca0b008cd61a65d9053d5)
- [Add test tutor, load offers from the database and link the email address](https://github.com/sophialenz46/Yuni/commit/c42fa2a2a77bd6252ba0f33de87721e00d53d7e9)
- [Add README to the test branch](https://github.com/sophialenz46/Yuni/commit/407586171d5944bfc49a869fa30499fcf619851a)
- [Translate README](https://github.com/sophialenz46/Yuni/commit/a3168a037e88bc42ac3a68984a021b0e296558f7)

> [!WARNING]
> **Outdated test branch**

# Test-Branch: DD-02 – Contact via Microsoft Teams (Option 4: Link to an external chat)

This branch is maintained by [Seynabou Mbaye](https://github.com/sophialenz46/Yuni/blob/main/docs/contributors/Seynabou-Mbaye.md) and used to investigate **Option 4 "Link to an external chat (Microsoft Teams)"** of the Design Decision [DD-02: How to contact tutors](https://github.com/sophialenz46/Yuni/blob/main/docs/design-decisions/dd-02.md).

The goal was to test whether students can chat with a tutor **without us having to program a chat ourselves**. Since HWR Berlin provides Microsoft Teams to all students, a link was tested that should directly open a Teams chat with the tutor.

The experiment was conducted without modifying the main branch. The option was not adopted, so this branch will not be merged.


## Test Environment Setup

- Added a test tutor and a tutoring offer to `insert_sample()`; existing offers are deleted first so the function can be run repeatedly
- For the test, the email address of the test tutor was replaced locally (not committed) with my real HWR addresses

The experiment was conducted using Flask, SQLAlchemy, and Jinja templates.

## Option 4: Link to an external chat (Microsoft Teams)

The contact area on the search page got a second link that opens a Teams chat via deep link (`https://teams.microsoft.com/l/chat/0/0?users=...`) using the tutor's email address.

| Test | Result |
|---|---|
| Open Teams via the link | Successful |
| Address format `...@stud.hwr-berlin.de` (stored in Yuni) | Failed – only the Teams login name `s_<username>@hwr-berlin.de` works |
| Chat with the tutor opens automatically | Failed – the chat has to be started manually in Teams |
| Notification for the recipient after a test message | Failed – no notification received |

Manually tested on 07.12.2026. Because the chat has to be started manually, the user still has to copy the email address and enter it as recipient, so the link does not save any work. The missing notification also increases the risk that a tutor overlooks a message. Option 4 was therefore not pursued further.


## Sources

- [HWR IT – Microsoft 365 for students](https://it.hwr-berlin.de/?p=16067) – Teams is available to all students of HWR Berlin.
- [HWR – Full-stack web development](https://hwrberlin.github.io/fswd/fswd-intro.html) – Flask routing and Jinja templates.


## Commit References

- [Create test tutor and offer](https://github.com/sophialenz46/Yuni/commit/c7a876a811c796380fb9fe28afeb2e6df07725ff)
- [Add Teams link in HTML and fix database error](https://github.com/sophialenz46/Yuni/commit/186fb413cf19227a4043ad6dfde51385bfcae46f)
- [Add README to the test branch](https://github.com/sophialenz46/Yuni/commit/f83f535869824d27da47143328d8ae83e232b138)
- [Adjust README](https://github.com/sophialenz46/Yuni/commit/d65bbd2d27a7dec0c141fcf9163ad1622ad05106)
- [Translate README](https://github.com/sophialenz46/Yuni/commit/bec71498dc519a5edaf1b850d0894c42beaaf57b)

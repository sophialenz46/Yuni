> [!WARNING]
> Test branch – serves exclusively as proof for DD-12.

# Test branch: DD-12 – Account deactivation in addition to account deletion

This branch was used to examine the option "Deletion and deactivation" of the design decision [DD-12: Account deactivation in addition to account deletion](https://github.com/sophialenz46/Yuni/blob/main/docs/design-decisions/dd-12.md).

The experiment was carried out without changing the main branch. The option "Only deletion" is implemented on the main branch.

## Implementation in the experiment

- Added the column `aktiv` (Boolean) to the table `Benutzer`
- New route `/einstellungen/deaktivieren`: check the password, set `aktiv = False`, log out
- New box „Konto deaktivieren“ (deactivate account) on the settings page; „Konto löschen“ (delete account) stays unchanged
- When logging in, a deactivated account is reactivated
- In the last step, deactivating also hides the person's own tutoring offers (`Angebot.aktiv = False`)

## Preparing the test environment

- Recreated the database with `flask init-db` and loaded the sample data via `/insert/sample`
- Created a tutoring offer with the demo account (the sample data only contains forum posts, a reply and a group link for the demo account, but no offer)
- Registered a second account to check the pages from the perspective of another person

## Test 1: Deactivating and reactivating

| Test | Result |
|---|---|
| Deactivate the account on the settings page | Successful, the person is logged out |
| Log in again with the deactivated account | Successful, the account is reactivated („Willkommen zurück“ – welcome back) |


## Test 2: Visibility of content (without hiding the offers)

State up to commit `3fac203`. After the deactivation, the second person opens the pages.

| Test | Result |
|---|---|
| Tutoring offers of the deactivated account in the tutoring search | Still visible |
| Forum posts of the deactivated account | Still visible |


## Test 3: Hiding the offers on deactivation

State from commit `6ec68e1`.

| Test | Result |
|---|---|
| Tutoring offers of the deactivated account in the tutoring search | Hidden, since the search only shows offers with `aktiv = True` |
| Forum posts of the deactivated account | Still visible |
| After reactivating by logging in | Offers stay hidden |

Automatically showing all offers again on reactivation would not be correct: offers that the person had hidden on the profile page before would then become visible again as well, since both cases use the same column `aktiv`.


## Forum posts, replies and group links

The tutoring offers served as a representative case and showed that hiding works technically. For forum posts, replies and group links, the places in the code that would need the same filter on the status of the author were identified instead:

- at least 5 queries in `community.py` (forum overview, single post, writing a reply, group links)
- reply lists and reply counts in the forum templates


## Sources

- [Full-Stack Web Development – SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html)
- [Lecturer repository fswd-app](https://github.com/hwrberlin/fswd-app)

---

The evaluation and comparison of the options as well as the final decision are in DD-12 on the main branch.

This branch remains exclusively as proof and will not be merged into `main`.
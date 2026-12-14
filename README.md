> [!WARNING]
> Test-Branch – serves exclusively as evidence for DD-06.

# Test-Branch: DD-06 – Management and deletion of user-generated content

This branch is maintained by [Sophia Lenz](https://github.com/sophialenz46/Yuni/blob/main/docs/contributors/Sophia-Lenz.md) and is used to investigate the different options of the Design Decision [DD-06: Management and deletion of user-generated content](https://github.com/sophialenz46/Yuni/blob/main/docs/design-decisions/dd-06.md).

The experiments were conducted without modifying the main branch or the original project database.

## Test Environment Setup

- Set up a separate SQLite database (yuni_dd06_test.sqlite)
- Removed irrelevant sample data
- Added additional test data for posts, replies, group links, tutoring offers, and favorites
- Verified sample data and their relationships

The experiments were conducted using the Flask Shell and SQLAlchemy.

## Option 1: Permanent Deletion (Hard Delete)

The permanent deletion of content was tested using `db.session.delete()` and `db.session.commit()`.

| Test | Result |
|---|---|
| Delete a post with an existing reply | Failed (IntegrityError) |
| Delete an individual reply | Successful |
| Delete a WhatsApp group link | Successful |
| Delete a tutoring offer | Successful |
| Delete a post without replies | Successful |
| Delete a post using Cascade Delete | Successful, associated reply also deleted |

For the Cascade Delete experiment, the relationship between posts and replies was extended with `cascade='all, delete'.

## Option 2: Soft Deletion (Soft Delete)

The data model was extended with the Boolean attribute `geloescht`. The functionality was tested using a post as an example.

| Test | Result |
|---|---|
| Mark a post as deleted | Successful |
| Preserve associated replies | Successful |
| Filter out the deleted post| Successful |
| Restore the deleted post | Successful |
| Verify favorite relationships | Still present |

## Option 3: Content-specific Approach

This option is based on the Hard Delete and Soft Delete experiments. The combination of both strategies was derived from the existing test results and was not tested separately.

## Sources

- [Full-Stack Web Development – SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html)
- [SQLAlchemy Documentation – Cascade Delete](https://docs.sqlalchemy.org/en/20/orm/cascades.html#delete)

---

The evaluation and comparison of the options, as well as the final decision, are documented in DD-06 on the main branch.

This branch is retained exclusively as evidence (Proof) and will not be merged into`main`.

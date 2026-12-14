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

## Commit References

- [Define the problem statement for DD-06](https://github.com/sophialenz46/Yuni/commit/38ff58dbc466af0903eebf4aa62eb8d839499d31)
- [Remove irrelevant sample data for DD-06](https://github.com/sophialenz46/Yuni/commit/f07f78e9c386ca1c788e2448f2b937c6a81232a6)
- [Configure a separate test database for DD-06](https://github.com/sophialenz46/Yuni/commit/60488764131f4a563a0b3431833dccee06acd204)
- [Add relevant test data for DD-06](https://github.com/sophialenz46/Yuni/commit/870f6be9d3f55f589acaa19da301ee958afab20f)
- [Test cascade deletion of forum posts and replies](https://github.com/sophialenz46/Yuni/commit/cc164ea61e7946ab93de8319146666ab7015442a)
- [Implement and test soft deletion](https://github.com/sophialenz46/Yuni/commit/4cd05cdbddceb853daa39c5c1212eaf0cd778353)
- [Document the DD-06 test branch](https://github.com/sophialenz46/Yuni/commit/6769e73a74f88fd90346d61adb3321357d99a5f8)
  
---

The evaluation and comparison of the options, as well as the final decision, are documented in DD-06 on the main branch.
This branch is retained exclusively as evidence (Proof) and will not be merged into`main`.

[← Documentation Home](README.md)

# Product Rules

This page lists the product rules that apply across all features of Yuni. All features must follow these rules, so that they do not implement contradictory or duplicated rules.

---

## Access and Roles

- Yuni has two roles: guests and logged-in students. There is no admin role ([DD-08](design-decisions/dd-08.md)).
- Guests can only access the start page, the pages for login and registration, and the imprint (Impressum). All other pages require login ([DD-08](design-decisions/dd-08.md)).
- Only students with an HWR student email address (`@stud.hwr-berlin.de`) can register.
- The university is fixed to HWR Berlin.

## Account

- Username and email address must be unique.
- Every user has a first name and a last name.
- Passwords must have at least 8 characters.
- Users can change their first name, last name and password in the settings.
- Deleting an account removes all data of this person (offers, posts, favorites).

## Ownership

- Only the creator of an offer may delete it.
- Users do not see a contact button on their own offer.

## Search and Contact

- Tutoring offers can be filtered by degree program and module (still open, see [DD-03](design-decisions/dd-03.md)).
- Students contact tutors outside of Yuni by email (decided, see [DD-02](design-decisions/dd-02.md)).

## Duplicates

- Each favorite exists only once per user and item.
- Each group link exists only once.

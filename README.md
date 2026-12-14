> [!WARNING]
> Test branch – serves exclusively as proof for DD-04.

# Test-Branch: DD-04 – Scope of the tutoring functionality – offers only or also requests

This branch serves to explore the options of Design Decision [DD-04: Scope of the tutoring functionality – offers only or also requests](https://github.com/sophialenz46/Yuni/blob/main/docs/design-decisions/dd-04.md).

The experiments were carried out without modifying the main branch.

## Preparing the test environment

- Copied the "Find tutoring" and "Offer tutoring" pages as templates
- Renamed pages from "Search" to "Request" to avoid confusion with the search function
- Added sample requests for the demo user in `beispieldaten.py`

The experiments were carried out using Flask, Flask-WTF, SQLAlchemy, and HTML templates.

+ **Option 1: Tutoring offers only**
+ **Option 2: Tutoring offers and tutoring requests**

## Sources

- [Full-Stack Web Development – User interfaces with WTForms and Bootstrap](https://hwrberlin.github.io/fswd/user-interfaces.html)
- [Full-Stack Web Development – SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html)

## Commit evidence

- [Copy HTML pages as templates](https://github.com/sophialenz46/Yuni/commit/6c62ab28120c6a1a5525660639ffb74601fe6154)
- [Add new pages to navigation](https://github.com/sophialenz46/Yuni/commit/6b691ec434f46ab93c599fda58e9222f8cba8a3c)
- [Adapt HTML for new pages](https://github.com/sophialenz46/Yuni/commit/012b20b0e941b072fe982c91799f19e70c4a40a9)
- [Rename for clarity](https://github.com/sophialenz46/Yuni/commit/38544abffcf002e3caf8a49b6d1c39803465efd2)
- [Create Request table in DB](https://github.com/sophialenz46/Yuni/commit/055cd9c53385e2eac244502f0baf73123f5887e5)
- [Add new routes](https://github.com/sophialenz46/Yuni/commit/66a62a9002dcc9b5fd8f1c604e74caf9429d38f2)
- [Update HTML](https://github.com/sophialenz46/Yuni/commit/4a8ca00f87ded82562e6981456efe5d9d3ed3076)
- [Update navigation](https://github.com/sophialenz46/Yuni/commit/78477fbdd845cfe3a9f6216d0df214d002980dfd)
- [Redirect to "Create Request" on empty search result](https://github.com/sophialenz46/Yuni/commit/ff91bd817249534fd87b2ab0584c2d51d5b350fa)
- [Bug fix](https://github.com/sophialenz46/Yuni/commit/c1533adad40b3f7d113a3e64fc8305dde31acdf0)
- [Create sample requests](https://github.com/sophialenz46/Yuni/commit/8e13c4f849a718b050fa53a90b4d42961c021bcb)
- [Fix DB issue](https://github.com/sophialenz46/Yuni/commit/d4b3405d5bb58168b164a4e33e8d751c34d2e738)
- [Price -> max_preis and remove duplicate checkbox](https://github.com/sophialenz46/Yuni/commit/2dd5b9f2098f7c02e91b730f3aed4945a2059264)

---

The evaluation and comparison of the options, as well as the final decision, are located in DD-04 on the main branch.

This branch remains solely as proof and is not merged into `main`.

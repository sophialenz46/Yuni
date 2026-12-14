[← Documentation Home](README.md)

# Value Proposition

## Target Users and Their Problems
Our platform is aimed at students of the Berlin School of Economics and Law (HWR Berlin). It is intended to connect students with one another and make mutual support in everyday university life easier.

### Basis of Product Discovery
To investigate the needs and challenges of our target group, an anonymous online survey was conducted among 40 students at HWR Berlin. The results serve as the basis for the further development of our platform, Yuni.

The survey and its findings are documented in Product Discovery under [Target Users and Their Problems](product-discovery/02-users-problems.md).

### Demand Side: Students Seeking Support
The demand side includes students across all semesters—especially first-semester students—who need support with their studies. Right at the start of their degree, many students find it difficult to navigate everyday university life and to find suitable tutoring that matches the exact requirements of a module. The idea is that students in higher semesters offer tutoring in these modules. This creates an exchange among students from the same university.

### Supply Side: Students Offering Support
The supply side includes HWR students who have already gained experience in their studies and want to share their knowledge with others. These students can, for example, offer tutoring in modules, answer questions, or pass on helpful experiences and information. At the same time, the platform offers students an opportunity to earn money alongside their studies.

## Our Platform Solution
We are developing a central web platform by students for students of HWR Berlin. The platform connects students seeking support with students offering tutoring, knowledge, or experience. Our goal is to bring together tutoring matching, community, and study organization on a single platform.

Yuni is intended exclusively for students of HWR Berlin. Registration takes place using an HWR email address (`@stud.hwr-berlin.de`). Without logging in, only the landing page, login and registration as well as the imprint are accessible; all features are available only after logging in (see [DD-08](design-decisions/dd-08.md)).

**Our three core features include:**

**1. Offering and finding tutoring:** Students can publish tutoring offers and find suitable support via the search and filter function. The supply side creates tutoring offers, while the demand side actively searches for matching offers. To do so, students combine a free-text search with filters by category, degree program, module, learning format, and price (see [DD-03](design-decisions/dd-03.md)). Initial contact takes place via email outside of Yuni (see [DD-02](design-decisions/dd-02.md)). Tutors can later deactivate or delete their own offers (see [DD-06](design-decisions/dd-06.md)). Publishing one's own tutoring requests was tested and postponed for the time being; anyone who does not find a matching offer can ask in the WhatsApp groups of the community section (see [DD-04](design-decisions/dd-04.md)).

**2. Study Guides:** The platform provides PDF documents with helpful information and orientation aids for different phases of study. These are intended to help students—especially at the beginning of their studies—find their way in everyday university life. The guides can be viewed and downloaded directly on the platform.

**3. Community and Exchange:** Students can connect with one another via a community forum and an overview of relevant WhatsApp groups. In the forum, they can ask their own questions, share experiences, and reply to posts from other students. In addition, they can find suitable WhatsApp groups for their degree program or individual modules and share their own group links. Unlike the study guides, the focus here is on direct and interactive exchange between students.

### Solution for the Demand Side
Students seeking support get a central point of contact for their questions and needs.
Through tutoring matching, they can find suitable offers from other students and contact tutors by email. If they do not find a matching offer, they can ask in the WhatsApp groups of their degree program or module. In addition, study guides offer orientation on important topics of everyday university life. Through the community forum and WhatsApp groups, students can ask questions, share experiences, and make new connections.

### Solution for the Supply Side
Students who want to offer support get the opportunity to share their knowledge and experiences with others. Through tutoring matching, they can publish their own offers and be found by students looking for help. They can deactivate their offers at any time when they temporarily have no capacity, and later reactivate or permanently delete them. Tutoring creates an opportunity to support other students and, where applicable, earn money alongside their studies. Experienced students can also share their knowledge and answer questions via the community forum.

## Happy Paths
First-semester students look for orientation because they are new to the university. Experienced students share their experiences, creating an exchange among students from the same university. Added to this are tutoring offers from students who have already successfully completed modules, as well as demand from students taking an exam or graded coursework in those modules who have follow-up questions or need help.

### Demand-Side Happy Path
Starting situation: A first-semester student at HWR is having difficulties in a module and is looking for suitable tutoring.

1. The student opens the web platform, logs in with her HWR email address, and gets an overview of the available features on the welcome page.
2. She navigates to the "Find tutoring" section and finds a preselection of the newest offers. She filters the offers by her degree program and module.
3. She chooses an offer that fits her support needs.
4. Using the "Send Email" button, she contacts the tutor. Alternatively, she uses the email address listed on the platform to contact the tutor. Both students coordinate a time and further details via email.
5. The student takes part in the arranged tutoring and receives help with her academic difficulties.
6. The student finds suitable support through the platform and can address her academic difficulties in a targeted way.

### Supply-Side Happy Path
Starting situation: A student from a higher semester wants to pass on his knowledge in a specific module and offer tutoring.

1. The student opens the web platform, logs in with his HWR email address, and navigates to the "Offer tutoring" section.
2. He enters the title, description, learning format, and hourly price of his offer. His degree program is applied automatically and can be hidden on request.
3. He publishes his tutoring offer on the platform.
4. A student discovers the offer and contacts him by email. Both discuss the support needs and agree on a time.
5. The student helps the student understand the course material.
6. The student can pass on his knowledge, support other students, and potentially earn money through tutoring.
7. If he temporarily no longer has time, he deactivates his offer so that it no longer appears in search results.

# Initial Target Scope

## 1. Landing Page (before Login/Registration):
The landing page introduces the Yuni platform and its three core features: tutoring, study guides, and community. Students can register or log in here with their university email address.

![Yuni Startseite](./assets/images/ScreenStartseite.jpeg)

## 2. Welcome Page (after Login/Registration):
After logging in, students arrive at their personalized home page. From here, they can directly access the tutoring, study guides, and community sections.

![Yuni Startseite](./assets/images/ScreenWelcome.jpeg)

## 3. Find Tutoring:
Students can search for suitable tutoring offers and filter them by degree program, module, learning format, and price. Available offers are clearly displayed and can be favorited.

![Yuni Nachhilfe suchen](./assets/images/ScreenNachhilfeFinden.jpeg)

## 4. Offer Tutoring:
Students can also create and publish their own tutoring offers. To do so, they specify, among other things, the module, learning format, hourly price, and a description.

![Yuni Nachhilfe anbieten](./assets/images/ScreenNachhilfeAnbieten.jpeg)

## 5. Guides:
The guides offer structured information, checklists, and practical orientation aids for different phases of study. In contrast to the interactive community, the focus here is on __ready-made information materials__ that can be viewed and downloaded as PDFs.

![Yuni GuidesScreen](./assets/images/ScreenGuides.jpeg)

## 6. Community - Group Links:
In the community section, students can discover suitable WhatsApp groups for their degree program or individual modules. In addition, they can share their own group links and save interesting groups as favorites.

![Yuni CommunityScreen1](./assets/images/ScreenCommunity1.jpeg)

## 7. Community - Forum:
The community forum allows students to share questions and concerns and exchange ideas on study-related topics. Existing discussions can be viewed and interesting posts can be saved as favorites.

![Yuni CommunityScreen2](./assets/images/ScreenCommunity2.jpeg)

## 8. My Profile:
In their personal profile, students can view their account information, manage settings, and log out. In addition, saved tutoring offers and community posts are collected and displayed here.

![Yuni MeinProfil](./assets/images/ScreenMeinProfil.jpeg)

**Note:** The initial UI draft was created with Proto.io and subsequently revised with AI. See AI Directory Seynabou-Mbaye.md.


## Changes Since the Initial Target Scope

| Area | Initial Target Scope | Current Status | Reason |
|---|---|---|---|
| Access | Landing page with registration via university email | All features only after login; registration only with `@stud.hwr-berlin.de` | [DD-08](design-decisions/dd-08.md) |
| Tutoring – Contact | not defined | Contact via email outside of Yuni | [DD-02](design-decisions/dd-02.md) |
| Tutoring – Requests | not planned | tested and postponed for the time being | [DD-04](design-decisions/dd-04.md) |
| Tutoring – Own offers | not planned | deactivate (soft delete) and delete | [DD-06](design-decisions/dd-06.md) |
| Community | Forum and group links | Forum instead of real-time chat | [DD-05](design-decisions/dd-05.md) |
| Favorites | Favorite offers, groups, and posts | Implemented: offers, forum posts and WhatsApp group links can be marked with a star and are listed in the profile | [Gizem Söylemez](contributors/Gizem-Söylemez.md): [b004a66](https://github.com/sophialenz46/Yuni/commit/b004a66), [9ac4253](https://github.com/sophialenz46/Yuni/commit/9ac4253), [e689f37](https://github.com/sophialenz46/Yuni/commit/e689f37), [ba4e6f1](https://github.com/sophialenz46/Yuni/commit/ba4e6f1), [2dc39dd](https://github.com/sophialenz46/Yuni/commit/2dc39dd), [bcb39fe](https://github.com/sophialenz46/Yuni/commit/bcb39fe) |

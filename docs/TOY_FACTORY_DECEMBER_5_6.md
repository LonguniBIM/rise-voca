# Toy Factory: lessons on 5 and 6 December 2026

Content version: `2026.12.06.1`. Baseline: `22a7162b488bcd7f1b29fe52ff5c946b8a120ff8`.
Canonical lesson pack: `data/lesson-packs/2026-12-06-toy-factory.json`.

## Source inventory

| Date | Printed class | Lesson | Title | Core | Key | Distinct targets |
| --- | --- | --- | --- | --- | --- | --- |
| 05/12/2026 | RISE DBP_PK2_2606 | 11 | Body Parts of Animals | 11 | 9 | 20 |
| 06/12/2026 | Blank | 12 | Exploration: Make a Robot and Body Parts of Animals | 11 | 20 | 31 |

Both sheets specify Theme 5 - Toy Factory, song Hokey Pokey and home reading Toy Factory. They form the newest Monday-Sunday week, **30 November-6 December 2026**. The dates are transcribed as supplied, including the 6 December lesson provided on 5 December.

| Source file | Lesson | SHA-256 |
| --- | --- | --- |
| `2aOboRH94QhDCNWZLzHtMs5obgfDVPRO6Dyo30sa.webp` | 11 | `5d35c9486121847768b606bd5747b9a1ff15727da169139dc25a846607adffb5` |
| `2aOboRH94Qle5DvPES3TkxYyZID5gtZxGW7HSkKW.webp` | 12 | `e000bcab28a69a61506137b8f7a9bad6e1f243aa3124a0c4d8361c35d0febbb7` |

Original scans are not published. Lesson 12's exact printed title is `Exploration Make a robot and Body parts of animals`; the display normalizes capitalization and adds a colon after Exploration.

## Complete vocabulary coverage

Both Core lists contain, in order: **Head, Shoulders, Neck, Arms, Hands, Fingers, Foot, Feet, Legs, Knees, Toes**.

| Lesson | Key Words, in printed order |
| --- | --- |
| 11 | Animals, Deer, Beaver, Flamingo, Alligator, Body parts, Walk, Run, Jump |
| 12 | Robot, Toy factory, Clumsy, Fall apart, Put together, Stamp, Fold, Stretch, Shrug, Twist, Animals, Deer, Beaver, Flamingo, Alligator, Body parts, Touch, Walk, Run, Jump |

There are no within-column or cross-column duplicates. The two lessons add **51 lesson memberships** for **31 distinct words overall**. Lesson 12 happens to equal the distinct union of Lessons 10 and 11, but its own printed list and order are the authoring source. Raise, Bend, Fall down, Find and Frog are not added from earlier sheets.

Four new ready items are `animals`, `beaver`, `flamingo` and `alligator`. **Deer** already exists in the Weather Report theme, with the same animal meaning; its question, ID, emoji and review identity remain unchanged. Its source/topic memberships gain the new lessons. The other shared body-part and action meanings are also reused. Each lesson has independent sessions and completion.

The new questions each offer four distinct choices and one defensible answer. Animals uses dogs and cats as examples; Beaver uses a flat tail and dam-building; Flamingo uses a long-legged pink bird; Alligator uses a rounded snout and strong tail. The Alligator wording is supported by the [Smithsonian National Zoo description](https://nationalzoo.si.edu/animals/american-alligator). The Vietnamese label `cá sấu mõm rộng (alligator)` preserves the intended animal group without relabelling it as the crocodile emoji. These are app-authored learning clues, not quotations from the sheets.

## Blank class metadata and speaking fidelity

Lesson 11 prints **RISE DBP_PK2_2606**. Lesson 12's class cell is visibly blank. Its lesson and source records therefore retain `printedClass: ""`, and the UI displays **Original class: Not printed**. Its catalog `classId: "PK2_2606"` and `PK2` grouping are an explicit inference from the accompanying Lesson 11 and the continuing sequence. A nonblocking `TOY-L12-CLASS-BLANK` warning records the inference; fully legible vocabulary remains available. Older records that omit `printedClass` keep their existing display fallback.

Both sheets contain these six open questions:

1. What is this?
2. What are they?
3. Can you run?
4. How many ... do you have?
5. Show me your ...
6. Can you spell ...?

Their answer patterns remain **This is my ...**, **These/They are my ...**, **Yes, I can.**, **I have ... (2 shoulders)**, **These are my ... (legs)** and **(K-N-E-E-S)**. The body-part examples are not inserted into the open question prompts. Both home-reading instructions are fully visible: reread all chapters and review the robot's and animals' body parts. No cropped-reading warning is inherited from Lesson 10. Speaking, spelling, actions and reading remain parent-led and unscored.

## Illustrations

Animals uses **🐕🐈**, Beaver **🦫** and Flamingo **🦩**, all new device-local review candidates. Deer reuses **🦌**. All 276 previous picture records and their approval identities remain intact. The existing smaller multi-symbol layout now counts complete graphemes with feature-detected `Intl.Segmenter`, so the Animals pair fits the gallery while single emoji with variation selectors stay single. Letter/number rendering and the legacy fallback for browsers without Segmenter are unchanged.

Alligator has no bundled picture. The existing Mulberry, Material Design Icons and Game-icons catalogs were checked; crocodile and electrical alligator-clip pictures were rejected for this target. Three additional Openclipart originals were visually inspected: [299200](https://openclipart.org/detail/299200/alligator), [351553](https://openclipart.org/detail/351553/alligator) and [23282](https://openclipart.org/detail/23282/alligator). The unchanged files do not pass the current SVG element/DOCTYPE checks, and CC0/non-Git provenance is outside the current pinned importer contract. No third-party SVG is rewritten and no validation rule is relaxed. The word remains usable through its authored clue and Listen.

The catalog has **32 external SVG mappings/files and 18 missing picture mappings**. No new license, provider dependency or remote runtime image request is introduced.

## Verification and release

Release totals: **60 full lessons, 31 weeks, five themes, 280 active ready items, 1,175 lesson memberships and eight archived items**.

The source audit compares every previous lesson/source and every existing question/picture against the frozen baseline, allowing only additive source/topic memberships for reused items. Historical catalog composition through the November 29 pack stays identical. Verify all 20/31 literal targets, source roles, question choices, the explicit blank class display, old paused-session backup compatibility and independent lesson completion.

The existing CI runs source validation, all Node tests, deterministic build, publishing checks and all three real-origin browser suites. The December browser group covers native picture previews, phone/tablet source and quiz layouts, full session question coverage, one Animals result per lesson, independent pause/resume, and browser-close/offline-reopen preservation. Browser speech fixtures do not establish audible playback on physical devices.

Publish only the validated `dist` through the existing Pages workflow, then verify the deployed build and exact runtime bytes. Update installed apps with Save & pause, close all app windows and reopen online; do not clear site data.

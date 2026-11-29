# Toy Factory: lessons on 28 and 29 November 2026

Content version: `2026.11.29.1`. Baseline: `2d1df70d04e177fa6d52bb1cc41f13363e2fb779`.
Canonical lesson pack: `data/lesson-packs/2026-11-29-toy-factory.json`.

## Source inventory

| Date | Printed class | Lesson | Title | Core entries | Key entries | Distinct quiz targets |
| --- | --- | ---: | --- | ---: | ---: | ---: |
| 28/11/2026 | RISE DBP_PK2_2606 | 9 | Exploration: Legs, Knees, Toes, Foot/Feet, Walk, Jump, Run, Legs, Knees and Toes | 6 | 11 | 16 |
| 29/11/2026 | RISE DBP_PK2_2606 | 10 | Make a Robot | 11 | 14 | 25 |

Both sheets specify Theme 5 - Toy Factory, song Hokey Pokey and home reading Toy Factory. The new Monday-Sunday week is **23-29 November 2026** and appears first. The complete class label is preserved in `printedClass`; the established catalog key remains `PK2_2606` and display class `PK2`.

| Source file | Lesson | SHA-256 |
| --- | ---: | --- |
| `2aOboRF6QT5bCxJFriRieHDtfrbN7lo97BtOUalU.jpg` | 9 | `7e881b2298a6884fde9422d674eb9c869483544e69e77589162afcb6d07cd55f` |
| `2aOboRF6QT8QM76Y6fNTQXrSd0TwVJjdkucer1OK.jpg` | 10 | `665a9ab2863be4db9375d2f2faa4022549ece66fea28fd66746b75c7a91bcecc` |

Original scans are not published.

## Complete vocabulary coverage

| Lesson | Core Words, in source order | Key Words, in source order |
| --- | --- | --- |
| 9 | Legs, Knees, Toes, Run, Foot, Feet | Raise, Bend, Touch, Walk, Jump, Run, Robot, Clumsy, Fall down, Find, Frog |
| 10 | Head, Shoulders, Neck, Arms, Hands, Fingers, Foot, Feet, Legs, Knees, Toes | Robot, Toy factory, Clumsy, Fall apart, Put together, Stamp, Fold, Walk, Run, Jump, Touch, Stretch, Shrug, Twist |

Lesson 9 prints **Run in both columns**: 17 source entries represent 16 different targets. Both source lists are preserved, while the one Run target carries primary `role: "core"` and optional `roles: ["core", "key"]`. The parent list displays **Run (core + key)**. Its session contains one Run question, one answer history and one first-correct opportunity; the completion denominator remains 16.

Single-role target objects retain their existing shape. Duplicate entries within a single source column still reject. The catalog validator checks the optional role list, and the question pool carries both roles into the existing snapshot field. This needs no database/schema migration. Historical correction inputs and all prior catalog records remain unchanged.

Lesson 10 adds six items: `fall-apart`, `put-together`, `stamp`, `fold`, `shrug` and `twist`. Its other 19 items reuse existing meanings. Do not expand it to all earlier Toy Factory words: Raise, Bend, Fall down, Find and Frog are absent from its printed vocabulary. The two new lessons contain 30 distinct words overall and add 41 unique lesson memberships from 42 printed occurrences.

**Fall apart** means that the robot separates into parts. It is distinct from existing **Fall down** (the robot loses balance) and **Falling down** (leaves move to the ground). Body-action examples use Stamp with the feet, Fold with the arms, Shrug with the shoulders and Twist with the body. Stamp/Fold complements are contextual choices made for the authored questions; they are not explicitly printed on the sheet. Their Vietnamese meanings and source note make those choices visible.

## Speaking, title and reading fidelity

Lesson 9 keeps the title's repeated body-part wording. Display punctuation adds a colon after Exploration and a comma before Foot/Feet; the exact printed title remains in the source record. Both **These/They** and **They/These** answer orders, **I have 2 legs...** without parentheses, both **Yes, I can.** entries and **L-E-G-S** remain intact.

Lesson 10 keeps its questions, **2 shoulders** and **K-N-E-E-S**. Shoulders is now an actual Core target, so the earlier Lesson 8 shoulders warning does not apply. Speaking, actions and spelling remain parent-led and unscored.

Lesson 9's home-reading instruction reviews the opening chapters, upper body, feet and running/walking/jumping, as printed. Lesson 10's paragraph is slightly clipped at its edges; a nonblocking reading warning records this. Only its visible story is summarized: the reassembled robot moves, falls again and comes apart. All vocabulary is fully legible, and no clipped story text is reconstructed.

## Illustrations

- **Shrug** uses the reviewable native emoji `🤷`.
- **Stamp** uses the unchanged Mulberry `EN/stamp_,_to.svg`, showing a foot moving down. It uses the existing pinned revision, bundled CC BY-SA 4.0 notice and exact-byte validation.
- **Fall apart, Put together, Fold and Twist** retain explicit image gaps. The examined symbols depicted other actions or objects, such as deliberate breaking, joining a group, folded clothing or changing walking direction. These do not sufficiently match the selected robot/body-action meanings.

There are now **32 external SVG mappings/files** and **17 missing picture mappings**. All 270 prior illustration records and their approval identities remain unchanged. New candidates require device-local parent review. Pictures and notices are included in the offline pack; clues and Listen remain available when an exact picture is missing.

## Verification and release

Expected release totals: **58 full lessons, 30 weeks, five themes, 276 active ready items, 1,124 unique lesson memberships and eight archived items**.

The dual-role regression was exercised through public catalog/session APIs before changing production logic: the valid cross-column fixture originally failed as a duplicate target. The repaired behavior preserves both lists, generates 16 questions and scores one Run answer. Invalid role metadata and duplicates within one column remain rejected. Earlier catalogs are compared against a frozen pre-change baseline.

Run source validation, all Node tests, deterministic build and the publishing gate. The three browser suites include full L9/L10 sessions, literal source-role expectations, the single Run first-correct record, independent pause/resume, phone/tablet layout and offline history preservation. Their speech fixtures do not establish audible playback on physical devices.

Publish only validated `dist` via the existing Pages workflow, then verify the deployed build and runtime files. Update installed apps with Save & pause, close all app windows and reopen online; do not clear site data.

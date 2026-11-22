# Toy Factory: lessons on 21 and 22 November 2026

Content version: `2026.11.22.1`. Baseline: `36a462d50e4f513acbae546c00acd280712043c2`.
Canonical lesson pack: `data/lesson-packs/2026-11-22-toy-factory.json`.

## Source inventory

| Date | Printed class | Lesson | Title | Core | Key | Total |
| --- | --- | ---: | --- | ---: | ---: | ---: |
| 21/11/2026 | RISE DBP_PK2_2606 | 7 | Legs, Knees and Toes | 4 | 3 | 7 |
| 22/11/2026 | RISE DBP_PK2_2606 | 8 | Foot/Feet, Walk, Jump, Run, Legs, Knees and Toes | 5 | 11 | 16 |

Both sheets specify Theme 5 - Toy Factory, song Hokey Pokey and home reading Toy Factory. The new Monday-Sunday week is **16-22 November 2026**, shown first by the existing newest-first ordering.

| Source file | Lesson | SHA-256 |
| --- | ---: | --- |
| `2aOboRDh5dcbewMStpMmigXZzqll4erz1qOCnfdo.jpg` | 7 | `656a291cb9f5447127686df69842fe36d8042a61890375057845c4649c02fdb0` |
| `2aOboRDh5djwYaRM1eoVZiSjtkNI7xnji393ZYJc.jpg` | 8 | `bd79cff83b45f407aeb640976a7a5fcea8245002737accea4965ef4494129474` |

Source scans are not published. Each lesson and source record preserves the complete label in `printedClass`. The canonical class key remains `PK2_2606`, with display class `PK2` and lesson IDs `pk2-2606-t5-l7` / `pk2-2606-t5-l8`. The lesson details show `printedClass` when present and fall back to `classId` for older records. Existing source metadata is not rewritten.

## Vocabulary coverage

| Lesson | Core Words | Key Words |
| --- | --- | --- |
| 7 | Legs, Knees, Toes, Run | Raise, Bend, Touch |
| 8 | Foot, Feet, Legs, Knees, Toes | Walk, Jump, Run, Raise, Bend, Touch, Robot, Clumsy, Fall down, Find, Frog |

The Lesson 8 Key Words area has two columns: **Walk through Touch** on the left and **Robot through Frog** on the right. Both columns are Key Words. No vocabulary is inferred from the title or speaking examples.

Eight items are added: `legs`, `knees`, `toes`, `raise`, `bend`, `clumsy`, `fall-down` and `find`. Eight existing definitions are reused. The new **Fall down** target describes a robot/person losing balance and falling; the existing **Falling down** item describes leaves and retains its ID and authored question. Run retains its authored Weather topic while new lesson session snapshots receive the selected Toy Factory topic.

Every Lesson 7 target also occurs in Lesson 8. Both lessons still require their own complete sessions; completing one does not complete the other. Each authored question has four choices and one correct answer. Speaking and spelling are unscored parent-led practice.

## Source wording and reading

Lesson 7 retains the combined action prompt about raising legs, bending knees and touching toes, the answer pattern `2 legs`, and `L-E-G-S`.

Lesson 8 prints **shoulders / 2 shoulders** in its speaking example, although Shoulders appears in neither vocabulary column. The source wording is retained and explained in a visible note with a nonblocking `TOY-L8-SHOULDERS-SPEAKING` warning. It is not changed to legs or knees, and Shoulders is not added to the 16 quiz targets. `What are these/they?` and `K-N-E-E-S` are also preserved. Only capitalization, spacing, line wrapping, ellipses and terminal punctuation are normalized.

Lesson 7 home reading describes finding the robot's toes, legs and knees. Lesson 8 describes putting all its parts back in place so it can move again. The app includes short English summaries, not full stories.

## New illustrations

- **Legs** uses two native leg emoji, `🦵🦵`, as a reviewable plural cue.
- **Raise** uses the unchanged Mulberry `raise_feet_,_to.svg`, showing legs moving upward.
- **Bend** uses the unchanged Mulberry `crouch_,_to.svg`, an example with both knees bent. Waist-bending symbols with straight knees were rejected.
- **Fall down** uses the unchanged Mulberry `fall_over_,_to.svg`, showing a person tipping forward.

The three SVGs use the existing source pin and CC BY-SA 4.0 notice. Their original bytes total **24,088 bytes**. They start as `needs-review`, carry full provenance and are bundled offline. All 262 earlier illustration records and their approval identities are preserved.

**Knees, Toes, Clumsy and Find** remain explicit image gaps. A single marked knee, a whole foot, a one-off fall or a searching icon does not sufficiently identify these respective targets. The examined Mulberry Find symbol did not show a found object. These items remain fully answerable through authored clues and Listen. Together with the nine earlier gaps, the current catalog has **13 missing picture mappings** and **31 external SVG mappings/files**.

## Preservation and release verification

The expected release contains **56 full lessons, 29 weeks, five themes, 270 active ready items, 1,083 lesson memberships and eight archived items**. The 54 earlier lessons, source records, 262 earlier authored questions, archived records and correction history remain unchanged. Existing session snapshots, backup compatibility, scoring, voice settings, storage namespace and database schema are preserved.

Run source validation, the full Node suite, deterministic build and the publishing-directory gate. Run all three existing browser suites in CI. The illustration suite now also checks the new week, exact L7/L8 Core/Key roles, printed class, source speaking note, full 7/16-target sessions, pause/resume and phone/tablet layout. Its existing offline close/reopen comparison covers the new sessions too. Browser tests use synthetic voices and do not assess physical-device audio.

Deploy only the validated `dist` through the Pages workflow, then verify the deployed build and every runtime file. Installed apps receive updates after Save & pause, closing all Rise_Voca windows and reopening online; do not clear site data.

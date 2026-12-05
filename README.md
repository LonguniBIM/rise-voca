# Rise_Voca

A four-choice English learning PWA for age five, with daily PK1 and PK2 lessons, weekly packs, native Unicode emoji, original CSS and licensed local SVG illustrations. Learner history stays on the device. No accounts, microphone, AI API, advertising, analytics, or cloud sync.

## Learn and resume

Open **My lessons**, choose a week and a lesson. Every full lesson includes all its Core Words and Key Words, including words repeated on other days. A shared vocabulary item never shares lesson completion. Display names follow `Class_Theme_Lesson`, for example `PK1_4 - Weather Report_6` or `PK2_5 - Toy Factory_1`; source classes `PK1_2603`, `PK2_2603` and `PK2_2606` remain separate.

Keep four choices, gentle retries, Hint, Listen, Skip, first-attempt stars, four-question breaks, Save & pause, Resume and Replay. Keyboard: 1-4/Numpad1-4 answers, Space listens, Ctrl alone shows a hint. Quick review supports multiple lessons and All / 5 / 10 / 15 / 20 / custom counts. Partial review does not complete a daily lesson.

## English Voice Settings

Open **Parent & Settings > English Voice Settings**. **Automatically read each clue** defaults to checked, including when older saved settings do not contain this preference. An explicit off setting survives reload. Each newly presented question receives at most one automatic request; wrong answers, hints, voice refreshes and ordinary re-renders do not replay it. Resume does not repeat a stored automatic request. Listen remains available for manual replay or when the browser blocks automatic speech.

Settings retain `speechLang`, `voiceURI`, `voiceName`, `voiceLang`, `speed`, and the new `autoReadClue` boolean in the existing IndexedDB settings record. Accents: Auto / en-GB / en-US / en-AU / en-CA / en-IE / en-NZ. Speeds: 0.75 / 0.9 / 1.0, synchronized with the quiz. Voices come from the device, never hard-coded names. Saved exact identity falls back through preferred accent, local English, other English and system default; offline prefers a local English pool without erasing the saved choice.

Automatic and manual listening requests are labelled in Session details. A request does not prove that sound played or that the child heard it. Test voice, settings and picture previews never create learning evidence. No speech recognition or pronunciation score is used. Real Safari/iPadOS/Android voices and audible offline playback still need physical-device checks.

## Latest weekly content: 2026.12.06.1

Toy Factory Lessons **11 and 12** cover **5 and 6 December 2026**, in the newest week **30/11/2026-06/12/2026**. **Body Parts of Animals** has **20 targets** (11 Core + 9 Key); **Exploration: Make a Robot and Body Parts of Animals** has **31 targets** (11 Core + 20 Key). Both retain their printed vocabulary order, open speaking prompts and home-reading instructions. Lesson 11 prints **RISE DBP_PK2_2606**; Lesson 12 leaves its class cell blank. The latter displays **Original class: Not printed**, with its `PK2_2606` catalog grouping explicitly identified as an inference from the accompanying sheet and lesson sequence.

The library now has **60 full lessons, 31 weekly packs, five themes and 280 active ready items**. Four new items are **Animals, Beaver, Flamingo and Alligator**; Deer and all other shared words reuse their existing meanings and picture identities. New native candidates show two animals, a beaver and a flamingo. Alligator uses its authored clue while an import-compatible illustration remains unavailable. See `docs/TOY_FACTORY_DECEMBER_5_6.md` for complete source coverage, sense choices and preservation checks. Earlier lessons, history, voice settings and picture approvals remain compatible.

## Earlier weekly content: 2026.11.29.1

Toy Factory Lessons **9 and 10** cover **28 and 29 November 2026**, in the newest week **23/11/2026-29/11/2026**, with printed class **RISE DBP_PK2_2606**. Lesson 9 has **16 distinct targets**: its six Core and eleven Key entries include Run in both columns. The app preserves **Run (core + key)** but asks and scores it once. Lesson 10, **Make a Robot**, has **25 targets** (11 Core + 14 Key) and adds **Fall apart, Put together, Stamp, Fold, Shrug and Twist**. Speaking, spelling and reading references remain parent-led and unscored.

That release had **58 full lessons, 30 weekly packs, five themes and 276 active ready items**. The new Stamp picture and Shrug emoji are reviewable candidates. See `docs/TOY_FACTORY_NOVEMBER_28_29.md` for exact coverage, source distinctions, image choices and preservation checks. Earlier lessons, history, voice settings and picture approvals remain compatible. Check CI and the deployed build marker for publication evidence.

## Earlier weekly content: 2026.11.22.1

Toy Factory Lessons **7 and 8** cover **21 and 22 November 2026**, in the newest week **16/11/2026-22/11/2026**. Both show the complete printed class **RISE DBP_PK2_2606**, while retaining the existing `PK2_2606` catalog key and `PK2` display names. Lesson 7 has **7 targets** (4 Core + 3 Key); Lesson 8 has **16 targets** (5 Core + 11 Key). Eight new items are **Legs, Knees, Toes, Raise, Bend, Clumsy, Fall down and Find**. In Lesson 8, Walk through Touch belong to Key Words; the shoulders/2 shoulders speaking example is preserved as an unscored source note, not an extra quiz target.

That release had **56 full lessons, 29 weekly packs, five themes and 270 active ready items**. It added three licensed SVG candidates for Raise, Bend and Fall down, plus a native plural Legs cue. See `docs/TOY_FACTORY_NOVEMBER_21_22.md` for source coverage, image choices and preservation details. Earlier lessons, saved sessions, voice settings and illustration approvals remain compatible.

## Earlier weekly content: 2026.11.15.1

Toy Factory Lessons **5 and 6** cover **14 and 15 November 2026**, in the newest week **09/11/2026-15/11/2026**. Both preserve the printed class **PK2_2606**. Lesson 5 has **9 targets** (5 Core + 4 Key); Lesson 6 has **19 targets** (11 Core + 8 Key). Five new items distinguish **Foot, Feet, One foot, Two feet and Body parts**. Run and the other shared words reuse their existing definitions, while each lesson keeps independent progress. Source speaking, spelling and home-reading references remain parent-led and unscored.

That release had **54 full lessons, 28 weekly packs, five themes and 262 active ready items**. See `docs/TOY_FACTORY_NOVEMBER_14_15.md` for source coverage and preservation details. It also added 28 licensed SVG picture mappings and a native Blueberry candidate. Earlier lessons, saved sessions, voice settings and existing emoji/CSS approval identities remain compatible.

## Earlier weekly content: 2026.11.08.1

Toy Factory Lessons **3 and 4** cover **7 and 8 November 2026**, in the newest week **02/11/2026-08/11/2026**. Both retain the printed source class **PK2_2606**. Lesson 3 includes six Core Words and fourteen Key Words (**20 targets**); Lesson 4 includes the same six Core Words and five Key Words (**11 targets**). Their words reuse existing definitions, with independent lesson progress.

That release had **52 full lessons, 27 weekly packs, five themes and 257 active ready items**. No new vocabulary records or illustration recipes are needed for these two sheets. Their source questions, answer patterns and home-reading references are available under **Words & parent-led speaking**. Earlier PK2_2603 lessons and saved history remain unchanged. See `docs/TOY_FACTORY_NOVEMBER_7_8.md` for the source inventory and verification contract; check CI and the deployed build marker for publication evidence.

## Earlier weekly content: 2026.11.01.1

Five lessons were added for **17 October-1 November 2026**: Weather Report Lessons 10-12 and Toy Factory Lessons 1-2. That release had **50 full lessons, 26 weekly packs, five themes and 257 active ready items**. The three Weather Report lessons contain 21, 23 and 23 targets; the two Toy Factory lessons contain nine and thirteen. Those Toy Factory sheets retain the printed **PK2_2603** class and added 18 vocabulary items. Existing words are reused while every lesson keeps independent progress.

See `docs/WEATHER_TOY_FACTORY.md` for that release's source inventory and verification contract. All five lessons include their own unscored speaking patterns and home-reading references. Eight emoji cues are candidates for parent review; ten targets use verbal clues without an exact illustration. Its Toy Factory week is **26/10/2026-01/11/2026**. Existing history, backups, voice settings and content identities remain compatible.

## Earlier weekly content: 2026.10.14.1

Two Weather Report lessons were added for 10 and 11 October in the week of **05/10/2026-11/10/2026**: Lesson 8 (Snowy Day, seven targets) and Lesson 9 (mixed weather and Snowy Day, fourteen targets). That release had **45 full lessons, 23 weekly packs, four themes and 239 active ready items**. Its six new vocabulary items were Snowy, Melt, Snowflake, Snowman, Ski and Snowball; all other required words reused existing records without sharing lesson completion.

See `docs/SNOWY_WEEK.md` for the source inventory, add-only checks and illustration status. The new sheets' sunny/windy speaking patterns are preserved as unscored reference with visible source notes; they are not silently corrected from another lesson. Five new emoji cues need parent review, and Snowball remains an answerable verbal clue without an exact attached picture. Existing source corrections, history, voice settings and newest-first weeks are unchanged. Check CI and the deployed build marker for release evidence.

## Earlier parent confirmations: content 2026.10.06.3

The parent-confirmed corrections at this release kept the same 43 lessons and 22 weekly packs. They resolved the nine partial lessons, corrected July 4 to Unit 2 - Ant Disaster / Lesson 5 / Number Song, and updated the requested speaking patterns. Its historical release gate requires 233 active ready items and all 43 lessons ready; the newer weekly counts are listed above.

Unit 1 Lessons 11 and 12 review all Key Words from Lessons 1-10, with the explicitly printed Bird retained. Unit 3 Lessons 10-12 review all Core Words from Lessons 1-9. Per-lesson repeated-word coverage is preserved. Earth means soil/ground; Penguin and Tree complete Unit 3 Lesson 8, and Pen ends Lesson 5.

**Turning green** and **Bloom** are now separate targets, superseding the earlier combined decision. The old combined item and resolved source-gap records are archived for provenance, never converted into learning credit for the new targets. **Light rain / Heavy rain** remain unchanged. Historical session snapshots and IDs are retained; an older solved session does not complete an expanded target list.

See `docs/PARENT_CONFIRMATIONS.md` for the exact decisions and preservation contract. `docs/ZIP43_IMPORT.md` and `data/import-audits/2026-10-06-zip43.json` describe the earlier add-only import, not current unresolved issues. Printed source metadata remains available separately from parent-corrected effective metadata. Original scans and full stories are not redistributed.

## Illustrations

Native emoji and original CSS remain in use where they clearly represent a word. **32 words now have licensed SVG pictures**, stored with the app for offline use: 29 mappings from Mulberry Symbols, two from Material Design Icons and one from Game-icons.net. Body parts shows three original symbols together. The November 29 addition illustrates Stamp as a foot action; Shrug uses a native emoji. The December 6 pack adds native candidates for Animals, Beaver and Flamingo and reuses Deer. All earlier picture recipes and the seven reference mappings are preserved.

Open **Parent & Settings > Review illustrations** to preview each candidate, inspect its meaning and source, and approve or reject it on this device. A new picture appears in lessons after approval. The Approve button waits until every SVG component loads successfully. Approval is specific to the word and exact picture; previews and review decisions never award learning credit. Emoji artwork can vary by device.

Eighteen words still have no selected picture meeting the semantic and import requirements: Customer, White oak, Milkweed, Trace, Queen, Pepperonis, Snowball, Shoulders, Stretch, Knees, Toes, Clumsy, Find, Fall apart, Put together, Fold, Twist and Alligator. Their authored clues remain usable. Alligator does not borrow the crocodile emoji; the reviewed external candidates were incompatible with the existing SVG/provenance checks. Earth uses an explicit soil/ground image, not a globe. Letter, numeral and solid-colour cards remain intrinsic stimuli. No font files or school scans are bundled.

See `docs/ILLUSTRATION_LIBRARIES.md` for accepted mappings, remaining gaps, source pins and authoring rules, and `THIRD_PARTY.md` for attribution and bundled licenses. Image files, notices and credits are included in the verified offline pack; lesson playback makes no third-party image requests. Image metadata exports contain local paths and provenance, not embedded image bytes.

## History, privacy and backups

Learning History provides Sessions, By topic, By word/item and complete attempt timelines. Filters combine dates, actually encountered topics/lessons and status. Times are based on the device clock and displayed in Asia/Ho_Chi_Minh. Paused/background time is excluded from estimated active learning time.

Session snapshots preserve original questions, option order, attempts, supports and exactly-once first-correct evidence across library updates. One tab writes at a time. The storage namespace, database version and existing history are not reset by this release. Legacy trigger-less Listen events remain valid.

**Back up all history** exports all sessions including unfinished ones, independent of report filters. Restore validates and atomically merges: identical sessions are ignored; conflicts reject the import without overwriting. CSV and single-session reports are not full backups. Library, image metadata, image reviews and voice preferences are separate exports. Phone and tablet do not synchronize automatically; browser eviction or clearing site data can erase local progress.

## Author, build and test

The original base catalogs remain in `data/library.json` and `data/illustrations.json`. New canonical inputs live in `data/lesson-packs/*.json`; `scripts/catalog.mjs` composes them and rejects duplicate IDs. The complete exportable runtime catalogs, week packs, icons, service worker and fingerprints are generated in `dist/`. Never hand-edit generated copies.

```sh
npm run validate
npm test
npm run build
node scripts/build.mjs --check
node scripts/check-pages.mjs
python -m pip install playwright==1.57.0
python -m playwright install chromium
python tests/browser.py --report test-results/browser.json
python tests/auto_browser.py --report test-results/automatic-clues.json
python tests/illustrations_browser.py --report test-results/illustrations.json
```

The application build needs Node.js 22+ and no npm dependencies. Browser tests use disposable profiles and synthetic voices. The optional `tests/dom_smoke.py` is explicitly mock-only and cannot establish persistence or offline behavior. Historical reports in `verification/` and `docs/DELIVERY_STATUS.md` describe the original handoff, not current CI status; consult the workflow run for each commit.

## Publish and update

In **Settings > Pages**, select **GitHub Actions**, not branch/Jekyll publishing. `.github/workflows/pages.yml` validates, builds, runs real-origin browser tests, publishes only `dist/`, and verifies deployed bytes. Generated `dist/` is no longer tracked: it is rebuilt for each deployment. Do not upload the source root as the website. Keep `.nojekyll` as a hosting marker, never an offline dependency.

Service-worker caches are scoped to this app. All required downloads must complete before offline readiness is claimed. Updates never clear IndexedDB or another app's cache. Save & pause, close all Rise_Voca windows and reopen to receive an update; do not clear site data. Install through Safari Share > Add to Home Screen on iOS, or the browser's installation menu on Android. Offline content does not guarantee offline speech.

See `docs/PAGES_DEPLOYMENT.md` for the original deployment repair and `THIRD_PARTY.md` for attribution boundaries.

"""Real-origin SVG review, lesson and offline checks using disposable profiles.

Uses fixture voices only; does not establish audible speech or physical-device use.
Run against an already-built dist with: python tests/illustrations_browser.py
"""
import argparse
import functools
import http.server
import json
import os
import tempfile
import threading
import time
from pathlib import Path
from urllib.parse import urlsplit

from playwright.sync_api import expect, sync_playwright
from browser import MOCK, READ, ROOT, VOICES


LESSONS = [
    {'id': 'pk2-2606-t5-l5', 'name': 'PK2_5 - Toy Factory_5', 'count': 9},
    {'id': 'pk2-2606-t5-l6', 'name': 'PK2_5 - Toy Factory_6', 'count': 19},
]
# Independent expectations transcribed from the November 21 and 22 sheets.
NOVEMBER_LESSONS = [
    {'id': 'pk2-2606-t5-l7', 'name': 'PK2_5 - Toy Factory_7', 'count': 7,
     'printed_class': 'RISE DBP_PK2_2606', 'number': 7,
     'core': [('legs', 'Legs'), ('knees', 'Knees'), ('toes', 'Toes'), ('run', 'Run')],
     'key': [('raise', 'Raise'), ('bend', 'Bend'), ('touch', 'Touch')],
     'references': ['How many (legs)', '(2 legs)', '(L-E-G-S)']},
    {'id': 'pk2-2606-t5-l8', 'name': 'PK2_5 - Toy Factory_8', 'count': 16,
     'printed_class': 'RISE DBP_PK2_2606', 'number': 8,
     'core': [('foot', 'Foot'), ('feet', 'Feet'), ('legs', 'Legs'),
              ('knees', 'Knees'), ('toes', 'Toes')],
     'key': [('walk', 'Walk'), ('jump', 'Jump'), ('run', 'Run'), ('raise', 'Raise'),
             ('bend', 'Bend'), ('touch', 'Touch'), ('robot', 'Robot'),
             ('clumsy', 'Clumsy'), ('fall-down', 'Fall down'), ('find', 'Find'), ('frog', 'Frog')],
     'references': ['What are these/they?', 'How many (shoulders)',
                    '(2 shoulders)', '(K-N-E-E-S)']},
]
# These unique target lists are literal source expectations, not a copy of the
# catalog's role-merging algorithm. Run is printed in both lists in Lesson 9.
NOVEMBER_29_LESSONS = [
    {'id': 'pk2-2606-t5-l9', 'name': 'PK2_5 - Toy Factory_9', 'count': 16,
     'printed_class': 'RISE DBP_PK2_2606', 'number': 9, 'screenshot_prefix': 'november29',
     'targets': [
         ('legs', 'Legs', ['core']), ('knees', 'Knees', ['core']), ('toes', 'Toes', ['core']),
         ('run', 'Run', ['core', 'key']), ('foot', 'Foot', ['core']), ('feet', 'Feet', ['core']),
         ('raise', 'Raise', ['key']), ('bend', 'Bend', ['key']), ('touch', 'Touch', ['key']),
         ('walk', 'Walk', ['key']), ('jump', 'Jump', ['key']), ('robot', 'Robot', ['key']),
         ('clumsy', 'Clumsy', ['key']), ('fall-down', 'Fall down', ['key']),
         ('find', 'Find', ['key']), ('frog', 'Frog', ['key'])],
     'source_core': ['Legs', 'Knees', 'Toes', 'Run', 'Foot', 'Feet'],
     'source_key': ['Raise', 'Bend', 'Touch', 'Walk', 'Jump', 'Run',
                    'Robot', 'Clumsy', 'Fall down', 'Find', 'Frog'],
     'references': ['28/11/2026', 'I have 2 legs', 'They/These are my', '(L-E-G-S)'],
     'yes_count': 2},
    {'id': 'pk2-2606-t5-l10', 'name': 'PK2_5 - Toy Factory_10', 'count': 25,
     'printed_class': 'RISE DBP_PK2_2606', 'number': 10, 'screenshot_prefix': 'november29',
     'targets': [
         ('head', 'Head', ['core']), ('shoulders', 'Shoulders', ['core']), ('neck', 'Neck', ['core']),
         ('arms', 'Arms', ['core']), ('hands', 'Hands', ['core']), ('fingers', 'Fingers', ['core']),
         ('foot', 'Foot', ['core']), ('feet', 'Feet', ['core']), ('legs', 'Legs', ['core']),
         ('knees', 'Knees', ['core']), ('toes', 'Toes', ['core']),
         ('robot', 'Robot', ['key']), ('toy-factory', 'Toy factory', ['key']),
         ('clumsy', 'Clumsy', ['key']), ('fall-apart', 'Fall apart', ['key']),
         ('put-together', 'Put together', ['key']), ('stamp', 'Stamp', ['key']), ('fold', 'Fold', ['key']),
         ('walk', 'Walk', ['key']), ('run', 'Run', ['key']), ('jump', 'Jump', ['key']),
         ('touch', 'Touch', ['key']), ('stretch', 'Stretch', ['key']),
         ('shrug', 'Shrug', ['key']), ('twist', 'Twist', ['key'])],
     'source_core': ['Head', 'Shoulders', 'Neck', 'Arms', 'Hands', 'Fingers',
                     'Foot', 'Feet', 'Legs', 'Knees', 'Toes'],
     'source_key': ['Robot', 'Toy factory', 'Clumsy', 'Fall apart', 'Put together', 'Stamp', 'Fold',
                    'Walk', 'Run', 'Jump', 'Touch', 'Stretch', 'Shrug', 'Twist'],
     'references': ['29/11/2026', 'Make a Robot', 'What are they?',
                    '(shoulders) do you have?', '(2 shoulders)', '(K-N-E-E-S)'],
     'yes_count': 1},
]
# Literal expectations from the December 5 and 6 sheets. Lesson 12 leaves its
# class cell empty; the PK2_2606 catalog grouping is not a printed source value.
DECEMBER_LESSONS = [
    {'id': 'pk2-2606-t5-l11', 'name': 'PK2_5 - Toy Factory_11', 'count': 20,
     'printed_class': 'RISE DBP_PK2_2606', 'source_printed_class': 'RISE DBP_PK2_2606',
     'number': 11, 'screenshot_prefix': 'december06', 'capture_tablet': True,
     'targets': [
         ('head', 'Head', ['core']), ('shoulders', 'Shoulders', ['core']), ('neck', 'Neck', ['core']),
         ('arms', 'Arms', ['core']), ('hands', 'Hands', ['core']), ('fingers', 'Fingers', ['core']),
         ('foot', 'Foot', ['core']), ('feet', 'Feet', ['core']), ('legs', 'Legs', ['core']),
         ('knees', 'Knees', ['core']), ('toes', 'Toes', ['core']),
         ('animals', 'Animals', ['key']), ('deer', 'Deer', ['key']), ('beaver', 'Beaver', ['key']),
         ('flamingo', 'Flamingo', ['key']), ('alligator', 'Alligator', ['key']),
         ('body-parts', 'Body parts', ['key']), ('walk', 'Walk', ['key']),
         ('run', 'Run', ['key']), ('jump', 'Jump', ['key'])],
     'source_core': ['Head', 'Shoulders', 'Neck', 'Arms', 'Hands', 'Fingers',
                     'Foot', 'Feet', 'Legs', 'Knees', 'Toes'],
     'source_key': ['Animals', 'Deer', 'Beaver', 'Flamingo', 'Alligator',
                    'Body parts', 'Walk', 'Run', 'Jump'],
     'source_questions': ['What is this?', 'What are they?', 'Can you run?',
                          'How many ... do you have?', 'Show me your ...', 'Can you spell ...?'],
     'source_answers': ['This is my ...', 'These/They are my ...', 'Yes, I can.',
                        'I have ... (2 shoulders)', 'These are my ... (legs)', '(K-N-E-E-S)'],
     'references': ['05/12/2026', 'Body Parts of Animals', 'How many ... do you have?',
                    'Show me your ...', 'Can you spell ...?', '(2 shoulders)', '(K-N-E-E-S)'],
     'yes_count': 1, 'animals_index': 11},
    {'id': 'pk2-2606-t5-l12', 'name': 'PK2_5 - Toy Factory_12', 'count': 31,
     'printed_class': 'Not printed', 'source_printed_class': '',
     'number': 12, 'screenshot_prefix': 'december06', 'capture_tablet': True,
     'targets': [
         ('head', 'Head', ['core']), ('shoulders', 'Shoulders', ['core']), ('neck', 'Neck', ['core']),
         ('arms', 'Arms', ['core']), ('hands', 'Hands', ['core']), ('fingers', 'Fingers', ['core']),
         ('foot', 'Foot', ['core']), ('feet', 'Feet', ['core']), ('legs', 'Legs', ['core']),
         ('knees', 'Knees', ['core']), ('toes', 'Toes', ['core']),
         ('robot', 'Robot', ['key']), ('toy-factory', 'Toy factory', ['key']),
         ('clumsy', 'Clumsy', ['key']), ('fall-apart', 'Fall apart', ['key']),
         ('put-together', 'Put together', ['key']), ('stamp', 'Stamp', ['key']), ('fold', 'Fold', ['key']),
         ('stretch', 'Stretch', ['key']), ('shrug', 'Shrug', ['key']), ('twist', 'Twist', ['key']),
         ('animals', 'Animals', ['key']), ('deer', 'Deer', ['key']), ('beaver', 'Beaver', ['key']),
         ('flamingo', 'Flamingo', ['key']), ('alligator', 'Alligator', ['key']),
         ('body-parts', 'Body parts', ['key']), ('touch', 'Touch', ['key']),
         ('walk', 'Walk', ['key']), ('run', 'Run', ['key']), ('jump', 'Jump', ['key'])],
     'source_core': ['Head', 'Shoulders', 'Neck', 'Arms', 'Hands', 'Fingers',
                     'Foot', 'Feet', 'Legs', 'Knees', 'Toes'],
     'source_key': ['Robot', 'Toy factory', 'Clumsy', 'Fall apart', 'Put together', 'Stamp', 'Fold',
                    'Stretch', 'Shrug', 'Twist', 'Animals', 'Deer', 'Beaver', 'Flamingo', 'Alligator',
                    'Body parts', 'Touch', 'Walk', 'Run', 'Jump'],
     'source_questions': ['What is this?', 'What are they?', 'Can you run?',
                          'How many ... do you have?', 'Show me your ...', 'Can you spell ...?'],
     'source_answers': ['This is my ...', 'These/They are my ...', 'Yes, I can.',
                        'I have ... (2 shoulders)', 'These are my ... (legs)', '(K-N-E-E-S)'],
     'references': ['06/12/2026', 'Exploration: Make a Robot and Body Parts of Animals',
                    'How many ... do you have?', 'Show me your ...', 'Can you spell ...?',
                    '(2 shoulders)', '(K-N-E-E-S)'],
     'yes_count': 1, 'animals_index': 21},
]
# Independent target lists from the six December Theme 6 lesson sheets.
THEME6_CORE = [('eyes', 'Eyes'), ('nose', 'Nose'), ('mouth', 'Mouth')]
THEME6_KEY = [('left', 'Left'), ('right', 'Right'), ('smell', 'Smell'), ('talk', 'Talk')]
THEME6_CORE2 = [('ears', 'Ears'), ('face', 'Face'), ('hair', 'Hair')]
THEME6_KEY2 = [('big', 'Big'), ('small', 'Small'), ('long', 'Long'), ('short', 'Short'), ('comb', 'Comb')]
THEME6_CORE4 = THEME6_CORE + THEME6_CORE2
THEME6_KEY4 = [('photo', 'Photo'), ('boy', 'Boy'), ('girl', 'Girl'),
               ('rabbit', 'Rabbit'), ('cat', 'Cat'), ('cow', 'Cow')]
THEME6_CORE5 = [('see', 'See'), ('talk-eat', 'Talk/Eat'), ('smell', 'Smell'), ('hear', 'Hear')]
THEME6_KEY5 = [('dog', 'Dog'), ('telephone', 'Telephone'), ('apple', 'Apple'), ('dark', 'Dark'),
               ('boy', 'Boy'), ('girl', 'Girl'), ('flower', 'Flower'), ('bee', 'Bee'),
               ('spider', 'Spider'), ('pig', 'Pig'), ('table', 'Table'), ('hamburger', 'Hamburger')]
THEME6_LESSONS = [
    {'id': 'pk2-2606-t6-l1', 'number': 1, 'count': 7, 'core': THEME6_CORE, 'key': THEME6_KEY,
     'references': ['12/12/2026', 'Eyes, Nose and Mouth', 'I have two eyes, the left eye and the right eye.']},
    {'id': 'pk2-2606-t6-l2', 'number': 2, 'count': 8, 'core': THEME6_CORE2, 'key': THEME6_KEY2,
     'references': ['13/12/2026', 'Ears, Face and Hair', 'These are my ears.']},
    {'id': 'pk2-2606-t6-l3', 'number': 3, 'count': 15, 'core': THEME6_CORE + THEME6_CORE2,
     'key': THEME6_KEY + THEME6_KEY2,
     'references': ['19/12/2026', 'Exploration: Eyes, Nose, Mouth, Ears, Face and Hair', 'This is my face.']},
    {'id': 'pk2-2606-t6-l4', 'number': 4, 'count': 12, 'core': THEME6_CORE4, 'key': THEME6_KEY4,
     'references': ['20/12/2026', 'Eyes, Nose, Mouth, Ears, Face and Hair', 'These are my ears/eyes.']},
    {'id': 'pk2-2606-t6-l5', 'number': 5, 'count': 16, 'core': THEME6_CORE5, 'key': THEME6_KEY5,
     'references': ['26/12/2026', 'See, Talk/Eat, Smell and Hear', 'My eyes can see.']},
    {'id': 'pk2-2606-t6-l6', 'number': 6, 'count': 26, 'core': THEME6_CORE4 + THEME6_CORE5,
     'key': THEME6_KEY4 + [('dog', 'Dog'), ('telephone', 'Telephone'), ('apple', 'Apple'),
                            ('dark', 'Dark'), ('flower', 'Flower'), ('bee', 'Bee'),
                            ('spider', 'Spider'), ('pig', 'Pig'), ('table', 'Table'),
                            ('hamburger', 'Hamburger')],
     'references': ['27/12/2026', 'Exploration: Eyes, Nose, Mouth, Ears, Face, Hair, See, Talk/Eat, Smell, and Hear',
                    'My mouth can talk/eat.']},
]
for lesson in THEME6_LESSONS:
    lesson.update(name=f"PK2_6 - All About Me_{lesson['number']}", topic_id='all-about-me',
                  printed_class='RISE DBP_PK2_2606', screenshot_prefix='theme6')

INSTALL_STATES = """(() => {
  window.__illustrationInstallStates = [];
  const register = navigator.serviceWorker.register.bind(navigator.serviceWorker);
  const observe = worker => {
    if (!worker) return;
    const record = () => window.__illustrationInstallStates.push(worker.state);
    record();
    worker.addEventListener('statechange', record);
  };
  navigator.serviceWorker.register = (...args) => register(...args).then(reg => {
    observe(reg.installing);
    reg.addEventListener('updatefound', () => observe(reg.installing));
    return reg;
  });
})()"""
HAS_READY_MARKER = """async () => {
  for (const name of await caches.keys()) {
    const cache = await caches.open(name);
    if ((await cache.keys()).some(r => r.url.endsWith('__offline_ready__'))) return true;
  }
  return false;
}"""


def run(report):
    report = Path(report)
    report.parent.mkdir(parents=True, exist_ok=True)
    checks, errors, external_requests, fault_requests = [], [], [], []

    def ok(name):
        checks.append({'name': name, 'status': 'PASS'})
        print('PASS', name, flush=True)

    def state(page):
        return page.evaluate(READ)

    def meta(snapshot, key):
        return next((r['value'] for r in snapshot['meta'] if r['id'] == key), {})

    def saved(page, predicate, description):
        deadline = time.monotonic() + 8
        while time.monotonic() < deadline:
            snapshot = state(page)
            if predicate(snapshot):
                return snapshot
            page.wait_for_timeout(50)
        raise AssertionError('Timed out waiting for ' + description)

    def session(snapshot, lesson):
        matches = [s for s in snapshot['sessions'] if s['lessonIds'] == [lesson['id']]]
        assert len(matches) == 1, (lesson['id'], len(matches))
        return matches[0]

    def nav(page, label):
        page.get_by_role('button', name=label, exact=True).click()

    def no_overflow(page, label):
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), label

    def loaded_images(container, record, base):
        assets = [record, *record.get('additionalAssets', [])]
        images = container.locator('img.scene-image')
        expect(images).to_have_count(len(assets))
        for index, asset in enumerate(assets):
            image = images.nth(index)
            expect(image).to_be_visible()
            expect(image).to_have_js_property('complete', True, timeout=15000)
            size = image.evaluate('(e) => ({width:e.naturalWidth,height:e.naturalHeight,src:e.src})')
            assert size['width'] > 0 and size['height'] > 0, (record['itemId'], size)
            assert size['src'] == base + asset['assetPath'], size

    try:
        library = json.loads((ROOT / 'dist/data/library.json').read_text())
        registry = json.loads((ROOT / 'dist/data/illustrations.json').read_text())
        build = json.loads((ROOT / 'dist/BUILD_INFO.json').read_text())
        manifest = json.loads((ROOT / 'dist/offline-manifest.json').read_text())
        items = {item['id']: item for item in library['items']}
        pictures = [r for r in registry['records'] if r['kind'] == 'svg']
        assert pictures, 'The built catalog has no SVG candidates'
        assert all(r['status'] == 'needs-review' for r in pictures)
        by_item = {r['itemId']: r for r in pictures}
        head, jump = by_item['head'], by_item['jump']
        asset_paths = {a['assetPath'] for r in pictures for a in [r, *r.get('additionalAssets', [])]}
        assert asset_paths <= {entry['path'] for entry in manifest['files']}, 'SVG missing from offline pack'

        class Handler(http.server.SimpleHTTPRequestHandler):
            svg_fault = None

            def log_message(self, *_args):
                pass

            def end_headers(self):
                # Fault profiles must fetch the bytes again after a browser restart.
                # The real service worker still explicitly stores its verified responses.
                if urlsplit(self.path).path.endswith('.svg'):
                    self.send_header('Cache-Control', 'no-store')
                super().end_headers()

            def do_GET(self):
                path = urlsplit(self.path).path
                if self.svg_fault and path == '/rise-voca/' + head['assetPath']:
                    fault_requests.append({'mode': self.svg_fault, 'path': path})
                    body = (b'not an SVG image' if self.svg_fault == 'decode-error' else
                            b'<svg xmlns="http://www.w3.org/2000/svg" width="2" height="2">'
                            b'<rect width="2" height="2" fill="red"/></svg>')
                    self.send_response(200)
                    self.send_header('Content-Type', 'image/svg+xml')
                    self.send_header('Content-Length', str(len(body)))
                    self.end_headers()
                    self.wfile.write(body)
                    return
                super().do_GET()

        with tempfile.TemporaryDirectory(prefix='rise-illustrations-') as folder:
            temporary = Path(folder)
            (temporary / 'rise-voca').symlink_to(ROOT / 'dist', target_is_directory=True)
            server = http.server.ThreadingHTTPServer(
                ('127.0.0.1', 0), functools.partial(Handler, directory=str(temporary)))
            threading.Thread(target=server.serve_forever, daemon=True).start()
            base = f'http://127.0.0.1:{server.server_port}/rise-voca/'

            def attach(context):
                context.add_init_script(MOCK)
                context.on('page', lambda p: p.on('pageerror', lambda e: errors.append(str(e))))
                for page in context.pages:
                    page.on('pageerror', lambda e: errors.append(str(e)))
                context.on('request', lambda r: external_requests.append(r.url)
                           if urlsplit(r.url).scheme in ('http', 'https')
                           and urlsplit(r.url).netloc != urlsplit(base).netloc else None)

            def open_home(page):
                page.goto(base)
                expect(page.get_by_role('heading', name='Ready for a little adventure?', exact=True)).to_be_visible()
                expect(page.get_by_role('button', name="Let's learn", exact=True).first).to_be_enabled(timeout=25000)
                page.evaluate('(voices) => __setVoices(voices)', VOICES)

            def quiet_settings(page):
                nav(page, 'Parent & Settings')
                page.locator('#auto-read-clue').uncheck()
                saved(page, lambda s: meta(s, 'settings').get('autoReadClue') is False, 'saved voice setting')
                expect(page.get_by_role('heading', name='Review illustrations', exact=True)).to_be_visible()

            def gallery_card(page, record):
                word = items[record['itemId']]['word']
                search = page.locator('#image-search')
                search.fill(word)
                search.dispatch_event('change')
                gallery = page.locator('#illustration-review')
                card = gallery.locator('.image-card').filter(
                    has=page.get_by_role('heading', name=word, exact=True))
                # Short words can match more than one page of meanings.
                for _ in range((len(registry['records']) + 11) // 12):
                    if card.count():
                        break
                    next_page = gallery.get_by_role('button', name='Next', exact=True)
                    if not next_page.is_enabled():
                        break
                    label = gallery.locator('.pagination .help')
                    previous = label.inner_text()
                    next_page.click()
                    expect(label).not_to_have_text(previous)
                expect(card).to_have_count(1)
                return card

            def review(page, record, decision):
                card = gallery_card(page, record)
                card.get_by_role('button', name='Approve' if decision == 'approved' else 'Reject', exact=True).click()
                key = record['itemId'] + '|' + record['identity']
                saved(page, lambda s: meta(s, 'image-reviews').get(key, {}).get('decision') == decision,
                      record['itemId'] + ' review')
                expect(card.locator('.tag')).to_have_text(decision)
                expect(page.locator('#image-search')).to_have_value(items[record['itemId']]['word'])

            def play(page, lesson):
                card = page.locator('.lesson').filter(has=page.get_by_text(lesson['name'], exact=True))
                expect(card.locator('.tag.green')).to_have_text(str(lesson['count']) + ' learning targets')
                card.locator('summary').click()
                expect(card).to_contain_text('Original class: ' + lesson.get('printed_class', 'PK2_2606'))
                expect(card.locator('.vocab-list span')).to_have_count(lesson['count'])
                expected_targets = lesson.get('targets') or [
                    (item, word, [role]) for role in ('core', 'key') for item, word in lesson.get(role, [])]
                if expected_targets:
                    expect(card.locator('.vocab-list span')).to_have_text(
                        [word + ' (' + ' + '.join(roles) + ')' for _, word, roles in expected_targets])
                    for reference in lesson['references']:
                        expect(card).to_contain_text(reference)
                    if 'source_core' in lesson:
                        source = next(l for l in library['lessons'] if l['id'] == lesson['id'])
                        assert source['sourceCoreWords'] == lesson['source_core']
                        assert source['sourceKeyWords'] == lesson['source_key']
                        assert all(w['code'] != 'TOY-L8-SHOULDERS-SPEAKING'
                                   for w in source.get('sourceWarnings', []))
                        expect(card.get_by_text('Yes, I can.', exact=True)).to_have_count(lesson['yes_count'])
                        if 'source_printed_class' in lesson:
                            assert source['printedClass'] == lesson['source_printed_class']
                            assert source['classId'] == 'PK2_2606'
                            assert source['sourceQuestions'] == lesson['source_questions']
                            assert source['sourceAnswers'] == lesson['source_answers']
                            assert all(w['code'] != 'TOY-L10-READING-CROP'
                                       for w in source.get('sourceWarnings', []))
                            if not lesson['source_printed_class']:
                                expect(card).not_to_contain_text('Original class: RISE DBP_PK2_2606')
                                expect(card).not_to_contain_text('Original class: PK2_2606')
                    no_overflow(page, 'source card: ' + lesson['id'])
                    card.screenshot(path=str(report.parent / (
                        lesson.get('screenshot_prefix', 'november22') + '-lesson'
                        + str(lesson['number']) + '-source-phone.png')))
                    if lesson.get('capture_tablet'):
                        page.set_viewport_size({'width': 768, 'height': 1024})
                        no_overflow(page, 'tablet source card: ' + lesson['id'])
                        card.screenshot(path=str(report.parent / (
                            lesson['screenshot_prefix'] + '-lesson' + str(lesson['number'])
                            + '-source-tablet.png')))
                        page.set_viewport_size({'width': 390, 'height': 844})
                card.get_by_role('button', name="Let's learn", exact=True).click()
                expect(page.locator('.answer')).to_have_count(4)
                current = session(state(page), lesson)
                assert len(current['questions']) == lesson['count']
                assert all(len(q['question']['options']) == 4 for q in current['questions'])
                if expected_targets:
                    assert [(q['question']['itemId'], q['question']['word'], q['question']['roles'])
                            for q in current['questions']] == [
                                (item, word, roles) for item, word, roles in expected_targets]
                    assert all(q['question']['lessonIds'] == [lesson['id']]
                               and q['question']['topicId'] == lesson.get('topic_id', 'toy-factory')
                               and q['attempts'] == [] and q['firstCorrect'] is None
                               for q in current['questions'])
                return current

            def resume(page, lesson):
                row = page.locator('.row.between').filter(has_text=lesson['name'] + ' - ')
                expect(row.get_by_role('button', name='Resume', exact=True)).to_be_enabled(timeout=25000)
                row.get_by_role('button', name='Resume', exact=True).click()
                expect(page.locator('.answer')).to_have_count(4)

            def pause(page):
                nav(page, 'Save & pause')
                expect(page.get_by_role('heading', name='Ready for a little adventure?', exact=True)).to_be_visible()

            def fallback(page, clue):
                expect(page.locator('.quiz-shell .scene-note')).to_contain_text('Listen to the clue.')
                expect(page.locator('.quiz-shell img.scene-image')).to_have_count(0)
                expect(page.locator('#question-text')).to_have_text(clue)
                expect(page.locator('.answer')).to_have_count(4)
                expect(page.locator('#listen')).to_be_enabled()

            context, page = None, None
            try:
                with sync_playwright() as playwright:
                    launch = {'headless': True, 'args': ['--no-sandbox']}
                    if os.getenv('CHROMIUM_PATH'):
                        launch['executable_path'] = os.environ['CHROMIUM_PATH']

                    def profile(name, **options):
                        ctx = playwright.chromium.launch_persistent_context(
                            str(temporary / name), viewport={'width': 390, 'height': 844}, **launch, **options)
                        attach(ctx)
                        return ctx

                    try:
                        context = profile('reviewed')
                        page = context.pages[0]
                        open_home(page)
                        quiet_settings(page)
                        for record in pictures:
                            card = gallery_card(page, record)
                            expect(card.locator('.tag')).to_have_text('needs-review')
                            loaded_images(card, record, base)
                            expect(card.get_by_role('button', name='Approve', exact=True)).to_be_enabled()
                            expect(card).to_contain_text(record['attribution'])
                            links = card.locator('a').evaluate_all('(links) => links.map(a => a.href)')
                            for asset in [record, *record.get('additionalAssets', [])]:
                                assert asset['sourceUrl'] in links and asset['licenseUrl'] in links
                            no_overflow(page, 'gallery: ' + record['itemId'])
                            if record['itemId'] == 'body-parts':
                                card.screenshot(path=str(report.parent / 'illustrations-body-parts-phone.png'))
                        assert state(page)['sessions'] == []
                        ok(f'all {len(pictures)} SVG previews decode, expose credits and create no learning history')

                        nav(page, 'My lessons')
                        weeks = sorted(json.loads((ROOT / 'dist/data/weeks/index.json').read_text()),
                                       key=lambda week: week['start'], reverse=True)
                        expect(page.locator('.week-heading')).to_have_count(len(weeks))
                        for i, week in enumerate(weeks):
                            expect(page.locator('.week-heading').nth(i)).to_contain_text(week['label'])
                        assert page.locator('#week-filter option').evaluate_all(
                            '(options) => options.map(option => option.value)') == [
                                'all', *[week['id'] for week in weeks]]
                        for week_id, ids in [('week-2026-12-07', [l['id'] for l in THEME6_LESSONS[:2]]),
                                             ('week-2026-12-14', ['pk2-2606-t6-l3', 'pk2-2606-t6-l4']),
                                             ('week-2026-12-21', ['pk2-2606-t6-l5', 'pk2-2606-t6-l6'])]:
                            assert [i for i in next(w for w in weeks if w['id'] == week_id)['lessonIds']
                                    if i.startswith('pk2-2606-t6-')] == ids
                        ok('all weekly headings and filters are newest-first, including all three Theme 6 weeks')
                        expect(page.locator('#toast')).to_be_hidden(timeout=10000)
                        for lesson in NOVEMBER_LESSONS:
                            previous = {s['id']: s['questions'] for s in state(page)['sessions']}
                            current = play(page, lesson)
                            for width, height in [(390, 844), (768, 1024)]:
                                page.set_viewport_size({'width': width, 'height': height})
                                no_overflow(page, (lesson['id'], width))
                                expect(page.locator('.answer')).to_have_count(4)
                                if width == 390:
                                    page.locator('.quiz-shell').screenshot(path=str(report.parent / (
                                        'november22-lesson' + str(lesson['number']) + '-quiz-phone.png')))
                            page.set_viewport_size({'width': 390, 'height': 844})
                            pause(page)
                            resume(page, lesson)
                            resumed = saved(page, lambda s: not session(s, lesson)['paused'],
                                            'resumed ' + lesson['id'])
                            assert session(resumed, lesson)['id'] == current['id']
                            assert session(resumed, lesson)['questions'] == current['questions']
                            pause(page)
                            assert all(s['questions'] == previous[s['id']] for s in state(page)['sessions']
                                       if s['id'] in previous)
                        ok('November 21/22 lessons keep 7/16 targets, source roles/class, speaking exceptions and independent resume')

                        for lesson in NOVEMBER_29_LESSONS:
                            previous = {s['id']: s['questions'] for s in state(page)['sessions']}
                            current = play(page, lesson)
                            if lesson['number'] == 9:
                                # Reach the one Run question through normal user actions.
                                for index in range(3):
                                    nav(page, 'Skip for now')
                                    advanced = saved(page, lambda s: session(s, lesson)['index'] == index + 1,
                                                     'next L9 target')
                                    current = session(advanced, lesson)
                                assert current['questions'][3]['question']['itemId'] == 'run'
                                assert current['questions'][3]['question']['roles'] == ['core', 'key']
                                expect(page.locator('#question-text')).to_have_text(items['run']['question']['question'])
                            for width, height in [(390, 844), (768, 1024)]:
                                page.set_viewport_size({'width': width, 'height': height})
                                no_overflow(page, (lesson['id'], width))
                                expect(page.locator('.answer')).to_have_count(4)
                                if width == 390:
                                    page.locator('.quiz-shell').screenshot(path=str(report.parent / (
                                        'november29-lesson' + str(lesson['number']) + '-quiz-phone.png')))
                            page.set_viewport_size({'width': 390, 'height': 844})
                            if lesson['number'] == 9:
                                correct = current['questions'][3]['question']['correctOptionId']
                                page.locator('[data-option-id=' + json.dumps(correct) + ']').click()
                                scored = saved(page, lambda s: session(s, lesson)['questions'][3]['firstCorrect'] is not None,
                                               'one first-correct record for dual-role Run')
                                current = session(scored, lesson)
                                assert sum(q['question']['itemId'] == 'run' for q in current['questions']) == 1
                                assert sum(q['firstCorrect'] is not None for q in current['questions']) == 1
                                assert len(current['questions'][3]['attempts']) == 1
                                expect(page.locator('.feedback.success')).to_be_visible()
                                expect(page.locator('.answer:enabled')).to_have_count(0)
                            pause(page)
                            resume(page, lesson)
                            resumed = saved(page, lambda s: not session(s, lesson)['paused'],
                                            'resumed ' + lesson['id'])
                            assert session(resumed, lesson)['id'] == current['id']
                            assert session(resumed, lesson)['questions'] == current['questions']
                            pause(page)
                            assert all(s['questions'] == previous[s['id']] for s in state(page)['sessions']
                                       if s['id'] in previous)
                        ok('November 28/29 lessons keep 16/25 targets, both Run roles, one Run score and independent resume')

                        nav(page, 'Parent & Settings')
                        before_native_preview = state(page)
                        for item_id, glyphs in [('animals', '🐕🐈'), ('beaver', '🦫'), ('flamingo', '🦩')]:
                            record = next(r for r in registry['records'] if r['itemId'] == item_id)
                            assert record['kind'] == 'emoji' and record['visual'] == glyphs
                            card = gallery_card(page, record)
                            expect(card.locator('.tag')).to_have_text('needs-review')
                            visual = card.locator('.scene-main')
                            expect(visual).to_have_text(glyphs)
                            if item_id == 'animals':
                                expect(card.locator('.scene-main.multiple')).to_have_text(glyphs)
                            for width, height in [(390, 844), (768, 1024)]:
                                page.set_viewport_size({'width': width, 'height': height})
                                no_overflow(page, ('native preview', item_id, width))
                                bounds = visual.evaluate('''node => ({
                                    width: node.scrollWidth, height: node.scrollHeight,
                                    ringWidth: node.parentElement.clientWidth,
                                    ringHeight: node.parentElement.clientHeight
                                })''')
                                assert bounds['width'] <= bounds['ringWidth'], (item_id, width, bounds)
                                assert bounds['height'] <= bounds['ringHeight'], (item_id, width, bounds)
                                if item_id == 'animals' and width == 390:
                                    card.screenshot(path=str(report.parent / 'december06-animals-gallery-phone.png'),
                                                    animations='disabled')
                            page.set_viewport_size({'width': 390, 'height': 844})
                        cloudy = next(r for r in registry['records'] if r['itemId'] == 'cloudy')
                        assert cloudy['kind'] == 'emoji' and cloudy['visual'] == '☁️'
                        cloud_card = gallery_card(page, cloudy)
                        expect(cloud_card.locator('.scene-main:not(.multiple)')).to_have_text('☁️')
                        after_native_preview = state(page)
                        assert after_native_preview['sessions'] == before_native_preview['sessions']
                        assert meta(after_native_preview, 'image-reviews') == meta(before_native_preview, 'image-reviews')
                        nav(page, 'My lessons')

                        for lesson in DECEMBER_LESSONS:
                            previous = {s['id']: s['questions'] for s in state(page)['sessions']}
                            current = play(page, lesson)
                            # Reach the new category through the ordinary quiz flow, including
                            # round breaks. Repeated vocabulary must remain a separate lesson.
                            for index in range(lesson['animals_index']):
                                nav(page, 'Skip for now')
                                advanced = saved(page, lambda s: session(s, lesson)['index'] == index + 1,
                                                 'next December target')
                                current = session(advanced, lesson)
                                if current['phase'] == 'break':
                                    page.get_by_role('button', name='Continue to round ', exact=False).click()
                                expect(page.locator('.answer')).to_have_count(4)
                            animal_question = current['questions'][lesson['animals_index']]
                            assert animal_question['question']['itemId'] == 'animals'
                            fallback(page, items['animals']['question']['question'])
                            for width, height in [(390, 844), (768, 1024)]:
                                page.set_viewport_size({'width': width, 'height': height})
                                no_overflow(page, (lesson['id'], width))
                                expect(page.locator('.answer')).to_have_count(4)
                                suffix = 'phone' if width == 390 else 'tablet'
                                page.locator('.quiz-shell').screenshot(path=str(report.parent / (
                                    'december06-lesson' + str(lesson['number']) + '-quiz-' + suffix + '.png')))
                            page.set_viewport_size({'width': 390, 'height': 844})
                            correct = animal_question['question']['correctOptionId']
                            page.locator('[data-option-id=' + json.dumps(correct) + ']').click()
                            scored = saved(page, lambda s: session(s, lesson)['questions'][
                                lesson['animals_index']]['firstCorrect'] is not None,
                                'separate Animals result for ' + lesson['id'])
                            current = session(scored, lesson)
                            assert sum(q['firstCorrect'] is not None for q in current['questions']) == 1
                            assert len(current['questions'][lesson['animals_index']]['attempts']) == 1
                            expect(page.locator('.answer:enabled')).to_have_count(0)
                            pause(page)
                            resume(page, lesson)
                            resumed = saved(page, lambda s: not session(s, lesson)['paused'],
                                            'resumed ' + lesson['id'])
                            assert session(resumed, lesson)['id'] == current['id']
                            assert session(resumed, lesson)['questions'] == current['questions']
                            pause(page)
                            assert all(s['questions'] == previous[s['id']] for s in state(page)['sessions']
                                       if s['id'] in previous)
                        ok('December 5/6 lessons keep 20/31 targets, native previews, literal source/class metadata and independent scoring/resume')

                        for lesson in THEME6_LESSONS:
                            previous = {s['id']: s['questions'] for s in state(page)['sessions']}
                            current = play(page, lesson)
                            for width, height in [(390, 844), (768, 1024)]:
                                page.set_viewport_size({'width': width, 'height': height})
                                no_overflow(page, (lesson['id'], width))
                                expect(page.locator('.answer')).to_have_count(4)
                            page.set_viewport_size({'width': 390, 'height': 844})
                            correct = current['questions'][0]['question']['correctOptionId']
                            page.locator('[data-option-id=' + json.dumps(correct) + ']').click()
                            scored = saved(page, lambda s: session(s, lesson)['questions'][0]['firstCorrect'] is not None,
                                           'separate Theme 6 result')
                            current = session(scored, lesson)
                            expect(page.locator('.feedback.success')).to_be_visible()
                            pause(page)
                            resume(page, lesson)
                            resumed = saved(page, lambda s: not session(s, lesson)['paused'], 'Theme 6 resume')
                            assert session(resumed, lesson)['id'] == current['id']
                            assert session(resumed, lesson)['questions'] == current['questions']
                            pause(page)
                            assert all(s['questions'] == previous[s['id']] for s in state(page)['sessions']
                                       if s['id'] in previous)
                        ok('Theme 6 lessons retain 7/8/15/12/16/26 targets, source text, independent scoring and resume')

                        play(page, LESSONS[0])
                        current = session(state(page), LESSONS[0])
                        jump_index = next(i for i, q in enumerate(current['questions'])
                                          if q['question']['itemId'] == 'jump')
                        for index in range(jump_index):
                            nav(page, 'Skip for now')
                            advanced = saved(page, lambda s: session(s, LESSONS[0])['index'] == index + 1,
                                             'next L5 target')
                            current = session(advanced, LESSONS[0])
                            if current['phase'] == 'break':
                                page.get_by_role('button', name='Continue to round ', exact=False).click()
                            expect(page.locator('#question-text')).to_have_text(
                                current['questions'][index + 1]['question']['question'])
                            expect(page.locator('.answer')).to_have_count(4)
                        fallback(page, items['jump']['question']['question'])
                        pause(page)
                        current = play(page, LESSONS[1])
                        assert current['questions'][0]['question']['itemId'] == 'head'
                        fallback(page, items['head']['question']['question'])
                        head_question = current['questions'][0]
                        ok('new PK2_2606 lessons keep 9/19 targets, four choices and unapproved context clues')

                        nav(page, 'Parent & Settings')
                        expect(page.locator('#illustration-review')).to_be_visible()
                        before_review = state(page)['sessions']
                        review(page, head, 'approved')
                        review(page, jump, 'rejected')
                        assert state(page)['sessions'] == before_review
                        card = gallery_card(page, head)
                        loaded_images(card, head, base)
                        for width, height in [(360, 800), (390, 844), (768, 1024), (1024, 768)]:
                            page.set_viewport_size({'width': width, 'height': height})
                            no_overflow(page, ('gallery', width))
                        page.set_viewport_size({'width': 390, 'height': 844})
                        page.locator('#illustration-review').screenshot(path=str(report.parent / 'illustrations-gallery-phone.png'))
                        ok('approve/reject preserves the search and leaves existing session evidence unchanged')

                        nav(page, 'My lessons')
                        resume(page, LESSONS[1])
                        loaded_images(page.locator('.quiz-shell'), head, base)
                        expect(page.locator('.quiz-shell .scene-note')).to_have_count(0)
                        expect(page.locator('#question-text')).to_have_text(items['head']['question']['question'])
                        assert session(state(page), LESSONS[1])['questions'][0] == head_question
                        for width, height in [(360, 800), (390, 844), (768, 1024), (1024, 768)]:
                            page.set_viewport_size({'width': width, 'height': height})
                            no_overflow(page, ('approved SVG quiz', width))
                            expect(page.locator('.answer')).to_have_count(4)
                            if width in (390, 768):
                                suffix = 'phone' if width == 390 else 'tablet'
                                page.locator('.quiz-shell').screenshot(path=str(report.parent / ('illustrations-lesson-' + suffix + '.png')))
                        ok('approval replaces the active question fallback with a decoded SVG at phone/tablet sizes')

                        correct = head_question['question']['correctOptionId']
                        page.locator('[data-option-id=' + json.dumps(correct) + ']').click()
                        saved(page, lambda s: session(s, LESSONS[1])['questions'][0]['firstCorrect'] is not None,
                              'real correct-answer evidence')
                        expect(page.locator('.feedback.success')).to_be_visible()
                        pause(page)
                        expect(page.locator('#offline-label')).to_contain_text('offline ready', timeout=45000)
                        assert page.evaluate('navigator.serviceWorker.controller !== null')
                        assert page.evaluate(HAS_READY_MARKER)
                        before_close = state(page)
                        context.close()
                        context = profile('reviewed')
                        context.set_offline(True)
                        page = context.pages[0]
                        open_home(page)
                        reopened = state(page)
                        assert reopened['sessions'] == before_close['sessions']
                        assert meta(reopened, 'image-reviews') == meta(before_close, 'image-reviews')
                        nav(page, 'Parent & Settings')
                        for record, decision in [(head, 'approved'), (jump, 'rejected')]:
                            card = gallery_card(page, record)
                            expect(card.locator('.tag')).to_have_text(decision)
                            loaded_images(card, record, base)
                        nav(page, 'My lessons')
                        resume(page, LESSONS[0])
                        fallback(page, items['jump']['question']['question'])
                        pause(page)
                        resume(page, LESSONS[1])
                        loaded_images(page.locator('.quiz-shell'), head, base)
                        assert session(state(page), LESSONS[1])['questions'] == session(before_close, LESSONS[1])['questions']
                        pause(page)
                        for lesson in DECEMBER_LESSONS:
                            resume(page, lesson)
                            assert session(state(page), lesson)['questions'] == session(before_close, lesson)['questions']
                            expect(page.locator('#question-text')).to_have_text(items['animals']['question']['question'])
                            expect(page.locator('.feedback.success')).to_be_visible()
                            expect(page.locator('.answer:enabled')).to_have_count(0)
                            pause(page)
                        nav(page, 'My lessons')
                        for lesson in THEME6_LESSONS:
                            resume(page, lesson)
                            assert session(state(page), lesson)['questions'] == session(before_close, lesson)['questions']
                            expect(page.locator('.feedback.success')).to_be_visible()
                            expect(page.locator('.answer:enabled')).to_have_count(0)
                            pause(page)
                        ok('all six Theme 6 lessons can resume offline without losing their saved answers')
                        ok('browser close and offline reopen retain SVG decisions, decoded pictures and first-correct history')
                        context.close()

                        # A distinct profile without a worker isolates a real SVG decode failure
                        # from the previously verified offline cache; source files stay untouched.
                        context = profile('decode-error', service_workers='block')
                        page = context.pages[0]
                        open_home(page)
                        quiet_settings(page)
                        review(page, head, 'approved')
                        before_failure = state(page)
                        assert before_failure['sessions'] == []
                        context.close()
                        Handler.svg_fault = 'decode-error'
                        context = profile('decode-error', service_workers='block')
                        page = context.pages[0]
                        open_home(page)
                        quiet_settings(page)
                        card = gallery_card(page, head)
                        expect(card.locator('.scene-note')).to_contain_text('Picture is unavailable.')
                        expect(card.locator('img.scene-image')).to_have_count(0)
                        expect(card.get_by_role('button', name='Approve', exact=True)).to_be_disabled()
                        after_failure = state(page)
                        assert after_failure['sessions'] == before_failure['sessions']
                        assert meta(after_failure, 'image-reviews') == meta(before_failure, 'image-reviews')
                        nav(page, 'My lessons')
                        play(page, LESSONS[1])
                        fallback(page, items['head']['question']['question'])
                        assert any(r['mode'] == 'decode-error' for r in fault_requests)
                        page.locator('#listen').click()
                        saved(page, lambda s: any(e['kind'] == 'listen' for e in
                              session(s, LESSONS[1])['questions'][0]['support']), 'fallback Listen request')
                        assert page.evaluate('__speech.at(-1).text') == items['head']['question']['question']
                        question = session(state(page), LESSONS[1])['questions'][0]
                        assert question['attempts'] == [] and question['firstCorrect'] is None
                        ok('a broken SVG disables approval without changing reviews/history and falls back to Listen without scoring')
                        context.close()

                        # Return a decodable SVG with HTTP 200 but the wrong digest. Observe the
                        # real install reaching redundant before checking for a readiness marker.
                        Handler.svg_fault = 'wrong-hash'
                        context = profile('wrong-hash')
                        context.add_init_script(INSTALL_STATES)
                        page = context.pages[0]
                        open_home(page)
                        page.wait_for_function("window.__illustrationInstallStates.includes('redundant')", timeout=45000)
                        assert any(r['mode'] == 'wrong-hash' for r in fault_requests)
                        assert not page.evaluate(HAS_READY_MARKER)
                        expect(page.locator('#offline-label')).not_to_contain_text('offline ready')
                        ok('a required SVG with an incorrect hash prevents real precache readiness')
                        assert not errors, errors
                        assert not external_requests, external_requests
                        ok('all illustration flows have no uncaught page errors or external network requests')
                    except Exception:
                        if page is not None and not page.is_closed():
                            try:
                                page.screenshot(path=str(report.parent / 'illustrations-failure.png'), full_page=True)
                            except Exception:
                                pass
                        raise
                    finally:
                        if context is not None:
                            context.close()
            finally:
                server.shutdown()
                server.server_close()

        result = {'status': 'PASS', 'checks': checks, 'version': build['version'],
                  'svgRecords': len(pictures), 'svgAssets': len(asset_paths),
                  'scope': 'Real Chromium, IndexedDB, local SVG responses and service workers; fixture voices only'}
        report.write_text(json.dumps(result, indent=2) + '\n')
        return result
    except Exception as exc:
        report.write_text(json.dumps({'status': 'FAIL', 'checks': checks, 'error': str(exc)}, indent=2) + '\n')
        raise


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--report', default='test-results/illustrations.json')
    run(parser.parse_args().report)

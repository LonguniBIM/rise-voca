import test from 'node:test';
import assert from 'node:assert/strict';
import {fileURLToPath} from 'node:url';
import {loadCatalog} from '../scripts/catalog.mjs';
import * as D from '../src/core.js';
const root=fileURLToPath(new URL('../',import.meta.url));
const {library,registry}=loadCatalog(root);
const expected=[
 [6,'pk2-2606-t6-l1',['Eyes','Nose','Mouth','Left','Right','Smell','Talk']],
 [7,'pk2-2606-t6-l2',['Ears','Face','Hair','Big','Small','Long','Short','Comb']],
 [8,'pk2-2606-study-unit-8-weather',['Sunshine','Cloud','Clouds','Rain','Snow','Storm','Thunder','Lightning','Heavy','Light','Flood','Drought','Snowstorm','Shall','May','Might','Could',"Couldn't",'Should',"Shouldn't"]]
];
test('study Units 6–8 retain all requested targets, four options and exact lesson identity',()=>{
 for(const [unit,id,words] of expected){
  const lesson=library.lessons.find(l=>l.id===id);
  assert.equal(lesson.studyUnit,unit);
  assert.equal(D.lessonReadiness(library,lesson).ready,true);
  const session=D.createSession(library,[id]);
  assert.deepEqual(session.questions.map(r=>r.question.word),words);
  for(const row of session.questions){
   D.validateQuestion(row.question);
   assert.deepEqual(row.question.lessonIds,[id]);
   assert.equal(row.question.options.find(o=>o.id===row.question.correctOptionId).label,row.question.word);
  }
  while(session.status==='in-progress'){
   if(session.phase==='break'){D.continueRound(session);continue;}
   D.submitAnswer(session,D.activeQuestion(session).question.correctOptionId);
   D.advance(session);
  }
  D.validateSession(session);
  assert(session.questions.every(q=>q.firstCorrect));
 }
});
test('Unit 8 reuses prior weather senses, keeps intensity distinct and teaches every modal',()=>{
 const lesson=library.lessons.find(l=>l.studyUnit===8);
 assert(lesson.targets.some(t=>t.itemId==='rain'));
 assert(lesson.targets.some(t=>t.itemId==='snow'));
 assert.equal(lesson.targets.filter(t=>t.role==='core').length,13);
 assert.equal(lesson.targets.filter(t=>t.role==='key').length,7);
 for(const id of ['u8-heavy','u8-light'])assert.equal(registry.records.find(r=>r.itemId===id).kind,'rain');
 for(const label of ['Shall','May','Might','Could','Should'])assert(lesson.grammarNotes.some(n=>n.startsWith(label)));
 assert.equal(library.sources.find(s=>s.id===lesson.sourceId).type,'parent-supplied text');
});

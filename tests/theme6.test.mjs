import test from 'node:test';
import assert from 'node:assert/strict';
import {fileURLToPath} from 'node:url';
import {loadCatalog} from '../scripts/catalog.mjs';
import {currentLessonProgress} from '../src/lesson-coverage.js';
import * as D from '../src/core.js';

const root=fileURLToPath(new URL('../',import.meta.url));
const {library,registry}=loadCatalog(root);
const core1=['eyes','nose','mouth'], key1=['left','right','smell','talk'];
const core2=['ears','face','hair'], key2=['big','small','long','short','comb'];
const expected=[
 ['pk2-2606-t6-l1','2026-12-12','Eyes, Nose and Mouth',core1,key1],
 ['pk2-2606-t6-l2','2026-12-13','Ears, Face and Hair',core2,key2],
 ['pk2-2606-t6-l3','2026-12-19','Exploration: Eyes, Nose, Mouth, Ears, Face and Hair',[...core1,...core2],[...key1,...key2]]
];
test('all three Theme 6 lessons have exact source targets, dates and independent completion',()=>{
 const completed=[];
 for(const [id,date,title,core,key] of expected){
  const lesson=library.lessons.find(l=>l.id===id);
  assert.equal(lesson.date,date);assert.equal(lesson.title,title);
  assert.equal(lesson.classId,'PK2_2606');assert.equal(lesson.topicId,'all-about-me');
  assert.equal(lesson.song,'Head Shoulders Knees and Toes');
  assert.deepEqual(lesson.targets,[...core.map(itemId=>({itemId,role:'core'})),...key.map(itemId=>({itemId,role:'key'}))]);
  assert.equal(currentLessonProgress(completed,lesson).solved.length,0);
  const session=D.createSession(library,[id]);
  assert.deepEqual(session.questions.map(q=>q.question.itemId),[...core,...key]);
  for(const {question} of session.questions){
   D.validateQuestion(question);assert.equal(question.options.length,4);
   assert.deepEqual(question.lessonIds,[id]);
  }
  while(session.status==='in-progress'){
   if(session.phase==='break'){D.continueRound(session);continue;}
   D.submitAnswer(session,D.activeQuestion(session).question.correctOptionId);D.advance(session);
  }
  D.validateSession(session);assert(session.questions.every(q=>q.firstCorrect));
  completed.push(session);
 }
 assert.deepEqual(D.validateBackup(JSON.stringify(D.makeBackup(completed,library))).sessions,completed);
});
test('the Theme 6 release preserves historical lessons, question definitions, illustration identities and backup snapshots',()=>{
 const {library:before,registry:oldArt}=loadCatalog(root,{throughFile:'data/lesson-packs/2026-12-06-toy-factory.json'});
 assert.equal(library.libraryId,before.libraryId);
 for(const lesson of before.lessons)assert.deepEqual(library.lessons.find(l=>l.id===lesson.id),lesson);
 for(const source of before.sources)assert.deepEqual(library.sources.find(s=>s.id===source.id),source);
 for(const item of before.items){
  const next=library.items.find(i=>i.id===item.id);
  const semantic=({sourceRefs,topicIds,...fields})=>fields;
  assert.deepEqual(semantic(next),semantic(item));
  assert(item.sourceRefs.every(ref=>next.sourceRefs.includes(ref)));
  assert(item.topicIds.every(topic=>next.topicIds.includes(topic)));
 }
 for(const record of oldArt.records)assert.deepEqual(registry.records.find(r=>r.itemId===record.itemId),record);
 assert.deepEqual(library.archivedItems,before.archivedItems);
 assert.deepEqual(library.correctionHistory,before.correctionHistory);
 const session=D.createSession(before,['pk2-2606-t5-l12']);
 D.submitAnswer(session,D.activeQuestion(session).question.correctOptionId);D.pause(session);
 assert.deepEqual(D.validateBackup(JSON.stringify(D.makeBackup([session],library))).sessions,[session]);
});

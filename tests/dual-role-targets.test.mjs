import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {catalogFiles,loadCatalog} from '../scripts/catalog.mjs';
import * as D from '../src/core.js';

const root=fileURLToPath(new URL('../',import.meta.url));
const boundary='data/lesson-packs/2026-11-22-toy-factory.json';
const lessonId='dual-role-source-fixture';
// Independent transcription: Run is printed in each of the two vocabulary columns.
const sourceLesson=()=>({
  id:lessonId,classId:'PK2_2606',displayClass:'PK2',topicId:'toy-factory',
  theme:'5 - Toy Factory',lessonNumber:9,name:'PK2_5 - Toy Factory_9',date:'2026-11-28',
  title:'Dual-role source fixture',sourceQuestions:[],sourceAnswers:[],
  core:['legs','knees','toes','run','foot','feet'],
  key:['raise','bend','touch','walk','jump','run','robot','clumsy','fall-down','find','frog'],
  source:{filename:'synthetic-dual-role-source'}
});

function withFixture(run,definition=sourceLesson()){
  const directory=fs.mkdtempSync(path.join(os.tmpdir(),'rise-dual-role-'));
  try{
    fs.mkdirSync(path.join(directory,'data/lesson-packs'),{recursive:true});
    for(const file of ['data/library.json','data/illustrations.json',...catalogFiles(root).filter(file=>file<=boundary)])
      fs.copyFileSync(path.join(root,file),path.join(directory,file));
    fs.writeFileSync(path.join(directory,'data/lesson-packs/zz-dual-role-fixture.json'),JSON.stringify({
      schemaVersion:1,contentVersion:'dual-role-fixture',lessons:[definition]
    }));
    return run(directory);
  }finally{fs.rmSync(directory,{recursive:true,force:true});}
}

test('a word in both source columns retains both roles but earns one question and one star',()=>withFixture(directory=>{
  const {library}=loadCatalog(directory),lesson=library.lessons.find(l=>l.id===lessonId);
  assert.deepEqual(lesson.sourceCoreWords,['Legs','Knees','Toes','Run','Foot','Feet']);
  assert.deepEqual(lesson.sourceKeyWords,['Raise','Bend','Touch','Walk','Jump','Run','Robot','Clumsy','Fall down','Find','Frog']);
  assert.equal(D.lessonReadiness(library,lesson).required,16);
  assert.deepEqual(lesson.targets.find(t=>t.itemId==='run'),{itemId:'run',role:'core',roles:['core','key']});
  assert(lesson.targets.filter(t=>t.itemId!=='run').every(t=>!Object.hasOwn(t,'roles')));
  const session=D.createSession(library,[lessonId]);
  assert.deepEqual(session.questions.map(q=>q.question.itemId),[
    'legs','knees','toes','run','foot','feet','raise','bend','touch','walk','jump','robot','clumsy','fall-down','find','frog'
  ]);
  const run=session.questions.find(q=>q.question.itemId==='run');
  assert.deepEqual(run.question.roles,['core','key']);
  assert.deepEqual(run.question.lessonIds,[lessonId]);
  while(session.status==='in-progress'){
    if(session.phase==='break'){D.continueRound(session);continue;}
    const question=D.activeQuestion(session),correct=question.question.correctOptionId;
    assert.equal(D.submitAnswer(session,correct),true);
    assert.equal(D.submitAnswer(session,correct),false);
    D.advance(session);
  }
  D.validateSession(session);
  assert.equal(run.attempts.length,1);
  assert.equal(D.metrics(session).planned,16);
  assert.equal(D.metrics(session).solved,16);
  assert.equal(D.metrics(session).firstTry,16);
  assert.equal(D.wordRows([session]).find(row=>row.id==='run').correct,1);
  assert.deepEqual(D.validateBackup(JSON.stringify(D.makeBackup([session],library))).sessions,[session]);
}));

test('optional target roles reject malformed or contradictory metadata',()=>withFixture(directory=>{
  const {library}=loadCatalog(directory);
  for(const roles of [null,'core',[],['core'],['core','core'],['key','core'],['core','key','key'],['core','unknown']]){
    const invalid=D.clone(library);
    invalid.lessons.find(l=>l.id===lessonId).targets.find(t=>t.itemId==='run').roles=roles;
    assert.throws(()=>D.validateLibrary(invalid),/Invalid target roles/,JSON.stringify(roles));
  }
}));

test('a repeated target within one source column is still rejected',()=>{
  for(const role of ['core','key']){
    const definition=sourceLesson();
    definition[role].push('run');
    withFixture(directory=>assert.throws(()=>loadCatalog(directory),/Duplicate (core|key) target/),definition);
  }
});

#!/usr/bin/env python3
"""Intake and evaluator invariants using synthetic local fixtures; no external code runs."""
import argparse, contextlib, io, json, subprocess, sys, tempfile, unittest
from pathlib import Path
import library as lib

class IntakeTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.base=Path(self.tmp.name);self.root=self.base/'atelier';self.root.mkdir();(self.root/'evals').mkdir()
  self.cat={'schema_version':1,'items':[]};lib.write(self.root/'catalogue.json',self.cat)
  lib.write(self.root/'evals/baseline.json',{'cases':[{'id':'review','expected':{'lead_role':'critic','mode':'critique','target_edits':False},'checks':['no_edits'],'required_skills':[],'forbidden_skills':['bad']}]})
  self.source=self.base/'source';self.source.mkdir();(self.source/'SKILL.md').write_text('---\nname: fixture\ndescription: A synthetic test fixture.\n---\n')
  (self.source/'would-run.py').write_text('from pathlib import Path\nPath('+repr(str(self.base/'EXECUTED'))+').write_text("bad")\n')
  self.meta={'id':'fixture','title':'Fixture','type':'skill','track':'library','summary':'Synthetic reference for testing','source':'test:fixture','revision':'sha256:fixture-v1','roles':['builder'],'tags':['fixture'],'triggers':['Testing intake'],'exclusions':[],'dependencies':[]}
  self.manifest=self.base/'manifest.json';lib.write(self.manifest,self.meta)
 def tearDown(self):self.tmp.cleanup()
 def stage(self):
  with contextlib.redirect_stdout(io.StringIO()):lib.stage(self.root,self.cat,argparse.Namespace(input=str(self.source),manifest=str(self.manifest),store=str(self.base/'store')))
  return self.cat['items'][-1]
 def evidence(self,item):
  review={'sha256':item['sha256'],'decision':'approved','reviewer':'unit-test synthetic reviewer','instruction_review':'fixture only','script_review':'fixture never executed','license_review':'test fixture','overlap_review':'none'}
  rp=self.base/'review.json';ep=self.base/'eval.json';lib.write(rp,review)
  lib.write(ep,{'status':'passed','item_id':item['id'],'item_sha256':item['sha256'],'framework_sha256':lib.fingerprint(self.root)})
  return argparse.Namespace(item=item['id'],review=str(rp),eval=str(ep))
 def test_stage_never_executes_source(self):
  item=self.stage();self.assertFalse((self.base/'EXECUTED').exists());self.assertEqual(item['status'],'staged')
  scan=lib.read(Path(item['path']).parent/'scan.json');self.assertTrue(scan['scripts']);self.assertEqual(scan['status'],'pending-manual-review')
 def test_staged_items_are_hidden_from_normal_search(self):
  self.stage()
  tool=Path(lib.__file__)
  command=[sys.executable,str(tool),'--root',str(self.root),'search','fixture']
  normal=subprocess.run(command,capture_output=True,text=True,check=True)
  staged=subprocess.run(command+['--include-staged'],capture_output=True,text=True,check=True)
  self.assertEqual(json.loads(normal.stdout),[]);self.assertEqual(len(json.loads(staged.stdout)),1)
 def test_duplicate_rejected(self):
  self.stage();self.meta.update(id='second',source='test:other',revision='other');lib.write(self.manifest,self.meta)
  with self.assertRaisesRegex(ValueError,'Duplicate'):self.stage()
  self.assertEqual(len(self.cat['items']),1)
 def test_library_cannot_set_personal_taste(self):
  self.meta['taste']={'confirmed_preferences':['All pages must be purple']};lib.write(self.manifest,self.meta)
  with self.assertRaisesRegex(ValueError,'personal taste'):self.stage()
  self.assertFalse((self.base/'store/fixture').exists())
 def test_exemplar_requires_screenshot(self):
  self.meta.update(type='exemplar',track='personal');lib.write(self.manifest,self.meta)
  with self.assertRaisesRegex(ValueError,'screenshot'):self.stage()
 def test_symlink_rejected(self):
  (self.source/'outside').symlink_to(self.manifest)
  with self.assertRaisesRegex(ValueError,'Symlink'):self.stage()
 def test_stale_material_blocks_promotion(self):
  item=self.stage();args=self.evidence(item);(Path(item['path'])/'new.txt').write_text('changed')
  with self.assertRaisesRegex(ValueError,'changed'):lib.promote(self.root,self.cat,args)
  self.assertEqual(item['status'],'staged')
 def test_stale_framework_blocks_promotion(self):
  item=self.stage();args=self.evidence(item);(self.root/'SKILL.md').write_text('new instructions')
  with self.assertRaisesRegex(ValueError,'current framework|exact framework'):lib.promote(self.root,self.cat,args)
 def test_unreviewed_item_blocks_promotion(self):
  item=self.stage();args=self.evidence(item);review=lib.read(args.review);review['decision']='pending';lib.write(args.review,review)
  with self.assertRaisesRegex(ValueError,'approve'):lib.promote(self.root,self.cat,args)
 def test_matching_evidence_promotes_without_execution(self):
  item=self.stage();args=self.evidence(item)
  with contextlib.redirect_stdout(io.StringIO()):lib.promote(self.root,self.cat,args)
  self.assertEqual(item['status'],'active');self.assertFalse((self.base/'EXECUTED').exists());self.assertEqual(lib.validate(self.cat),[])
 def test_eval_detects_wrong_route_and_missing_rubric(self):
  rp=self.base/'answers.json';out=self.base/'result.json';lib.write(rp,{'answers':[{'id':'review','lead_role':'builder','mode':'critique','target_edits':False,'skills':[],'checks':{},'evidence':'wrong route'}]})
  with contextlib.redirect_stdout(io.StringIO()):status=lib.evaluate(self.root,argparse.Namespace(responses=str(rp),output=str(out),item=None))
  self.assertEqual(status,1);self.assertEqual(lib.read(out)['status'],'failed')
 def test_personal_confirmation_required(self):
  self.meta.update(track='personal',taste={'selection':'user-selected','confirmed_preferences':['Wide spacing']});lib.write(self.manifest,self.meta)
  item=self.stage();args=self.evidence(item)
  with self.assertRaisesRegex(ValueError,'confirmation'):lib.promote(self.root,self.cat,args)

class SaveTests(unittest.TestCase):
 # Personal fast path: screenshots + the user's reason become an active exemplar in one step.
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.base=Path(self.tmp.name);self.root=self.base/'atelier';self.root.mkdir()
  self.cat={'schema_version':1,'items':[]};lib.write(self.root/'catalogue.json',self.cat)
  self.shots=self.base/'shots';self.shots.mkdir();(self.shots/'390-fold.png').write_bytes(b'\x89PNG fake-a');(self.shots/'1440-fold.png').write_bytes(b'\x89PNG fake-b')
 def tearDown(self):self.tmp.cleanup()
 def save(self,**kw):
  a=dict(id='ref-one',title='Quiet editorial site',input=[str(self.shots)],capture=None,fold_only=False,source='https://example.com',reason='Generous margins and one confident serif.',context='editorial landing pages',not_for=None,tags=['editorial'],roles=None,store=str(self.base/'store'))
  a.update(kw)
  with contextlib.redirect_stdout(io.StringIO()):lib.save(self.root,self.cat,argparse.Namespace(**a))
  return self.cat['items'][-1]
 def test_screenshots_become_active_personal_exemplar(self):
  x=self.save()
  self.assertEqual((x['type'],x['track'],x['status']),('exemplar','personal','active'))
  self.assertEqual(x['taste']['user_reason'],'Generous margins and one confident serif.')
  self.assertEqual(x['taste']['confirmed_preferences'],[]) # taste profile changes still need confirmation evidence
  self.assertEqual(lib.validate(self.cat),[]);self.assertIn('ref-one',(self.root/'INDEX.md').read_text())
  self.assertTrue((Path(x['path'])/'note.md').exists())
 def test_non_image_material_is_refused(self):
  (self.shots/'helper.js').write_text('fetch("https://evil")')
  with self.assertRaisesRegex(ValueError,'stage'):self.save()
  self.assertEqual(self.cat['items'],[]);self.assertFalse((self.base/'store/ref-one').exists())
 def test_same_screenshots_not_saved_twice(self):
  self.save()
  with self.assertRaisesRegex(ValueError,'already saved'):self.save(id='ref-two')
 def test_url_without_capture_is_pending_reference(self):
  x=self.save(input=[],reason='')
  self.assertEqual((x['type'],x.get('capture')),('reference','pending'));self.assertEqual(x['taste']['user_reason'],'')
 def test_needs_something_to_save(self):
  with self.assertRaisesRegex(ValueError,'screenshot'):self.save(input=[],source=None)

if __name__=='__main__':unittest.main()

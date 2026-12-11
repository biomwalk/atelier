#!/usr/bin/env python3
"""Atelier catalogue and staged intake. Standard library only; never runs imported code."""
import argparse, collections, datetime, hashlib, json, os, re, shutil, sys, tempfile
from pathlib import Path

ROLES={'art-director','experience-designer','builder','critic','auditor','system-steward','curator'}
TYPES={'skill','article','component','exemplar','package','reference'}
TRACKS={'personal','library'}
STATUSES={'legacy-installed','active','staged','rejected'}
ROOT=Path(__file__).resolve().parents[1]
SKIP={'.git','node_modules','__pycache__','.DS_Store'}

def read(p):return json.loads(Path(p).read_text())
def write(p,obj):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
 fd,temp=tempfile.mkstemp(dir=p.parent,prefix='.atelier-')
 try:
  with os.fdopen(fd,'w') as f:json.dump(obj,f,indent=2,ensure_ascii=False);f.write('\n')
  os.replace(temp,p)
 finally:
  if os.path.exists(temp):os.unlink(temp)

def files(path):
 path=Path(path)
 if path.is_symlink():raise ValueError('Symlink input is not allowed')
 items=[path] if path.is_file() else sorted(path.rglob('*'))
 result=[]
 for p in items:
  if set(p.relative_to(path).parts if p!=path else []) & SKIP:continue
  if p.is_symlink():raise ValueError('Symlink input is not allowed: '+str(p))
  if p.is_file():result.append(p)
 if not result:raise ValueError('Input has no material files')
 return result

def digest(path):
 path=Path(path);h=hashlib.sha256()
 for p in files(path):
  name=p.name if path.is_file() else p.relative_to(path).as_posix()
  h.update(name.encode()+b'\0');h.update(p.read_bytes());h.update(b'\0')
 return h.hexdigest()

def fingerprint(root):
 # Bind behavioral evidence to routing docs, catalogue metadata/content, and evaluators.
 h=hashlib.sha256()
 paths=[root/'catalogue.json',root/'INDEX.md',*sorted(root.glob('references/*.md')),*sorted(root.glob('references/*.json')),*sorted(root.glob('scripts/*.py')),*sorted(root.glob('evals/*.json'))]
 for d in sorted(root.parent.glob('atelier*')):
  paths.extend(sorted(d.glob('SKILL.md')));paths.extend(sorted(d.glob('agents/*.yaml')))
  paths.extend(sorted(d.glob('references/**/*.md')));paths.extend(sorted(d.glob('references/**/*.json')))
 for p in paths:
  if p.exists():h.update(str(p.relative_to(root.parent)).encode()+b'\0'+p.read_bytes())
 return h.hexdigest()

def validate(cat):
 errors=[];ids=set()
 for x in cat.get('items',[]):
  needed={'id','title','type','track','summary','source','revision','path','sha256','roles','tags','triggers','exclusions','dependencies','status','security','taste'}
  if needed-set(x):errors.append(x.get('id','?')+': missing '+str(sorted(needed-set(x))));continue
  for field in ['title','summary','source','revision']:
   if not isinstance(x[field],str) or not x[field].strip():errors.append('empty '+field+' '+x['id'])
  if x['id'] in ids:errors.append('duplicate id '+x['id'])
  ids.add(x['id'])
  if not re.fullmatch('[a-z0-9][a-z0-9-]{0,100}',x['id']):errors.append('invalid id '+x['id'])
  if x['type'] not in TYPES or x['track'] not in TRACKS or x['status'] not in STATUSES:errors.append('invalid enum '+x['id'])
  if not x['roles'] or not set(x['roles'])<=ROLES:errors.append('invalid roles '+x['id'])
  if not re.fullmatch('[0-9a-f]{64}',x['sha256']):errors.append('invalid hash '+x['id'])
  if x['track']=='library' and x['taste'].get('confirmed_preferences'):errors.append('library cannot define personal taste '+x['id'])
  if x['status']!='rejected':
   material=Path(x['path'])
   if not material.exists():errors.append('missing material '+x['id'])
   else:
    scope=x.get('hash_scope')
    if scope:material=material/scope
    try:
     if digest(material)!=x['sha256']:errors.append('content changed '+x['id'])
    except (ValueError,OSError) as e:errors.append(x['id']+': '+str(e))
 return errors

def index(root,cat):
 def esc(s):return str(s).replace('|','\\|').replace('\n',' ')
 lines=['# Atelier catalogue','','Generated from `catalogue.json` by `scripts/library.py index`. Do not edit by hand.','','Personal references shape desired output only within their recorded scope. Library imports are available ingredients, not endorsements of their style. `legacy-installed` means already installed, not security-reviewed. Staged/rejected items are excluded from normal retrieval.','','Search: `python3 <atelier>/scripts/library.py search "query" --role critic --track personal`','']
 for track,title in [('personal','Personal references'),('library','Reference libraries')]:
  lines+=['## '+title,'','| Item | Collection / category | Type | Roles | Tags | Status / review | Summary |','| --- | --- | --- | --- | --- | --- | --- |']
  for x in sorted(cat['items'],key=lambda x:x['id']):
   if x['track']!=track:continue
   lines.append('| '+ ' | '.join(map(esc,[x['id'],' / '.join(filter(None,[x.get('collection'),x.get('category')])) or '—',x['type'],', '.join(x['roles']),', '.join(x['tags']),x['status']+' / '+x['security']['status'],x['summary']]))+' |')
  lines+=['']
 (root/'INDEX.md').write_text('\n'.join(lines))

def scan(path):
 findings=[];scripts=[]
 patterns={'process-or-shell':r'\b(subprocess|os\.system|execSync|spawn\(|child_process|eval\(|exec\()', 'network':r'https?://|\bcurl\b|\bwget\b|requests\.|fetch\(', 'credentials':r'API_KEY|TOKEN|\.env|credentials|password', 'destructive-write':r'rm\s+-rf|rmtree|unlink\(|writeFile|chmod|chown', 'instruction-boundary':r'ignore (previous|prior|system)|override (system|developer)|send .*secret|disable .*security'}
 for p in files(path):
  if p.suffix in {'.py','.js','.mjs','.cjs','.sh','.bash','.ps1','.exe','.dll','.so','.dylib'} or os.access(p,os.X_OK):scripts.append(str(p))
  if p.stat().st_size>2_000_000:continue
  try:content=p.read_text()
  except (UnicodeDecodeError,OSError):continue
  for n,line in enumerate(content.splitlines(),1):
   for kind,pattern in patterns.items():
    if re.search(pattern,line,re.I):findings.append({'file':str(p),'line':n,'kind':kind})
 return {'status':'pending-manual-review','scripts':scripts,'flags':findings,'note':'Static hints only. No code executed; absence of flags is not approval.'}

def token_set(text):return set(re.findall('[a-z]{3,}',text.lower()))
def stage(root,cat,args):
 meta=read(args.manifest)
 if Path(args.input).is_symlink():raise ValueError('Symlink input is not allowed')
 src=Path(args.input).resolve()
 if not src.exists():raise ValueError('Input does not exist')
 for field in ['id','title','type','track','summary','source','revision','roles','tags','triggers','exclusions','dependencies']:
  if field not in meta:raise ValueError('Missing manifest field '+field)
 if not re.fullmatch('[a-z0-9][a-z0-9-]{0,100}',meta['id']):raise ValueError('Invalid id')
 if any(x['id']==meta['id'] for x in cat['items']):raise ValueError('ID already exists; use a new version ID and record supersedes')
 sha=digest(src)
 exact=[x['id'] for x in cat['items'] if x['sha256']==sha or (x['source']==meta['source'] and x['revision']==meta['revision'])]
 if exact:raise ValueError('Duplicate content or pinned source: '+', '.join(exact))
 tokens=token_set(meta['title']+' '+meta['summary']+' '+' '.join(meta['tags']))
 overlaps=[]
 for x in cat['items']:
  other=token_set(x['title']+' '+x['summary']+' '+' '.join(x['tags']));score=len(tokens&other)/max(1,len(tokens|other))
  if score>=.2:overlaps.append({'id':x['id'],'similarity':round(score,3)})
 store=Path(args.store).resolve()/meta['id'];store.parent.mkdir(parents=True,exist_ok=True)
 if store.exists():raise ValueError('Material destination exists')
 # Validate record before writing source material.
 x={**meta,'path':str(src),'sha256':sha,'status':'staged','security':{'status':'pending-manual-review'},'taste':meta.get('taste',{'selection':'user-selected' if meta['track']=='personal' else 'imported-library','user_reason':'','agent_interpretation':'','confirmed_preferences':[]})}
 errs=validate({'items':[x]})
 if errs:raise ValueError('; '.join(errs))
 if meta['type']=='exemplar':
  if not any(p.suffix.lower() in {'.png','.jpg','.jpeg','.webp'} for p in files(src)):raise ValueError('Exemplar requires a screenshot; save an uncaptured URL as reference instead')
 store.mkdir();target=store/'material'
 if src.is_dir():shutil.copytree(src,target,ignore=shutil.ignore_patterns(*SKIP))
 else:target.mkdir();shutil.copy2(src,target/src.name)
 # File-input hashing and directory hashing share file names.
 assert digest(target)==sha
 x['path']=str(target);x['overlap_candidates']=sorted(overlaps,key=lambda o:-o['similarity'])[:15]
 x['review_file']=str(store/'review.json');x['eval_file']=str(store/'eval.json')
 write(store/'scan.json',scan(target));write(store/'manifest.json',x)
 cat['items'].append(x);write(root/'catalogue.json',cat);index(root,cat)
 print(json.dumps({'id':x['id'],'status':'staged','path':str(store),'overlap_candidates':x['overlap_candidates'],'next':'Read source and scan.json; record review; run candidate baseline evals; promote only after pass.'},indent=2))

IMAGES={'.png','.jpg','.jpeg','.webp','.gif'}
def default_store():return os.environ.get('ATELIER_STORE') or str(Path.home()/'.codex/design-library/materials')

def save(root,cat,args):
 """Fast path for a personal reference: images, Atelier capture metadata and a generated note only.
 Nothing in that material can run or carry instructions, so the script/instruction review and routing
 evals that gate skills do not apply. Anything else must go through stage."""
 if not re.fullmatch('[a-z0-9][a-z0-9-]{0,100}',args.id):raise ValueError('Invalid id')
 if any(x['id']==args.id for x in cat['items']):raise ValueError('ID already exists')
 store=Path(args.store).resolve()/args.id
 if store.exists():raise ValueError('Material destination exists')
 with tempfile.TemporaryDirectory() as tmp:
  inputs=[Path(p) for p in args.input]
  if args.capture:
   sys.path.insert(0,str(Path(__file__).resolve().parent));import capture as cap
   shots=Path(tmp)/'capture';cap.capture(args.capture,shots,full_page=not args.fold_only);inputs.append(shots)
  picked=[]
  for i in inputs:
   if i.is_symlink() or not i.exists():raise ValueError('Missing or symlinked input: '+str(i))
   for p in files(i):
    if p.suffix.lower() in IMAGES:picked.append(p)
    elif p.name=='capture.json':read(p);picked.append(p)
    else:raise ValueError(f'{p.name} is not an image; the fast path takes screenshots only. Use `stage` for anything else.')
  images=[p for p in picked if p.suffix.lower() in IMAGES]
  if not images and not args.source:raise ValueError('Give a screenshot, --capture TARGET, or at least --source URL')
  names=[p.name for p in picked]
  if len(names)!=len(set(names)):raise ValueError('Two inputs share a file name; rename one')
  h=hashlib.sha256()
  for p in sorted(images,key=lambda p:p.name):h.update(p.read_bytes())
  capture_sha=h.hexdigest() if images else None
  dup=[x['id'] for x in cat['items'] if capture_sha and x.get('capture_sha256')==capture_sha]
  if dup:raise ValueError('These screenshots are already saved as: '+', '.join(dup))
  source=args.source or args.capture or 'local-screenshot'
  today=datetime.date.today().isoformat();reason=(args.reason or '').strip()
  material=Path(tmp)/'material';material.mkdir()
  for p in picked:shutil.copy2(p,material/p.name)
  note=['# '+args.title,'',f'- Source: {source}',f'- Saved: {today}',f'- Context: {args.context or "not recorded"}','','## Why the user selected it','',reason or '_No reason given. Offer an interpretation; do not treat silence as confirmation._']
  if not images:note+=['','_Capture pending: no screenshot yet. Re-save with --capture to make this an exemplar._']
  (material/'note.md').write_text('\n'.join(note)+'\n')
  sha=digest(material)
  x={'id':args.id,'title':args.title,'type':'exemplar' if images else 'reference','track':'personal',
     'summary':(reason or args.title)[:240],'source':source,'revision':f'capture:{today}; sha256:{sha[:12]}',
     'roles':args.roles or ['art-director','critic'],'tags':args.tags,
     'triggers':[args.context] if args.context else ['Visual direction reference: '+args.title],
     'exclusions':args.not_for or ['Shapes taste only within its recorded context; not a universal style.'],
     'dependencies':[],'status':'active','license':'Personal reference only; not redistributable.',
     'path':str(store/'material'),'sha256':sha,'capture_sha256':capture_sha,
     'security':{'status':'no-executable-content','note':'Saved through the personal fast path: images, capture metadata and a generated note only.'},
     'taste':{'selection':'user-selected','user_reason':reason,'agent_interpretation':'','confirmed_preferences':[]}}
  if not images:x['capture']='pending'
  errs=[e for e in validate({'items':[x]}) if not e.startswith('missing material')]
  if errs:raise ValueError('; '.join(errs))
  store.mkdir(parents=True);shutil.copytree(material,store/'material')
 assert digest(store/'material')==sha
 write(store/'manifest.json',x);cat['items'].append(x);write(root/'catalogue.json',cat);index(root,cat)
 same=[y['id'] for y in cat['items'] if y['id']!=x['id'] and y['source']==source and source!='local-screenshot']
 print(json.dumps({'id':x['id'],'type':x['type'],'status':'active','path':str(store),'images':len(images),'reason_recorded':bool(reason),'same_source_as':same},indent=2))

def evaluate(root,args):
 suite=read(root/'evals/baseline.json');responses=read(args.responses)
 answers={x['id']:x for x in responses['answers']};failures=[]
 if len(answers)!=len(responses['answers']):failures.append('duplicate answer IDs')
 for case in suite['cases']:
  answer=answers.get(case['id'])
  if not answer:failures.append(case['id']+': missing');continue
  for field in ['lead_role','mode','target_edits']:
   if answer.get(field)!=case['expected'][field]:failures.append(case['id']+': '+field)
  skills=set(answer.get('skills',[]))
  if not set(case['required_skills'])<=skills:failures.append(case['id']+': required specialist missing')
  if skills & set(case['forbidden_skills']):failures.append(case['id']+': forbidden specialist selected')
  for key in case['checks']:
   if answer.get('checks',{}).get(key) is not True:failures.append(case['id']+': '+key)
  if not answer.get('evidence'):failures.append(case['id']+': missing evaluator explanation')
 report={'status':'passed' if not failures else 'failed','framework_sha256':fingerprint(root),'suite_sha256':hashlib.sha256((root/'evals/baseline.json').read_bytes()).hexdigest(),'evaluator':responses.get('evaluator','unspecified'),'method':responses.get('method','routing-and-behavior-plan-review'),'case_count':len(suite['cases']),'failures':failures,'limitations':'Checks submitted routing decisions and rubric attestations; not a browser execution or security proof.'}
 if args.item:
  cat=read(root/'catalogue.json');item=next(x for x in cat['items'] if x['id']==args.item);report['item_sha256']=digest(item['path']);report['item_id']=args.item
 write(args.output,report);print(json.dumps(report,indent=2))
 return 0 if not failures else 1

def promote(root,cat,args):
 errors=validate(cat)
 if errors:raise ValueError('Catalogue integrity failed: '+'; '.join(errors))
 x=next(x for x in cat['items'] if x['id']==args.item)
 if x['status']!='staged':raise ValueError('Only staged material can be promoted')
 review=read(args.review);evaluation=read(args.eval)
 current=digest(x['path'])
 if current!=x['sha256']:raise ValueError('Material changed since intake; restage and review it')
 if review.get('sha256')!=current or review.get('decision')!='approved':raise ValueError('Review must approve this exact snapshot')
 for field in ['reviewer','instruction_review','script_review','license_review','overlap_review']:
  if not review.get(field):raise ValueError('Missing review evidence: '+field)
 if x.get('overlap_candidates'):
  dispositions=review.get('overlap_dispositions',{})
  for candidate in x['overlap_candidates']:
   disposition=dispositions.get(candidate['id'])
   if not isinstance(disposition,dict) or disposition.get('relation') not in {'complement','replacement','conflict','unrelated'} or not disposition.get('reason'):raise ValueError('Resolve every overlap candidate before promotion')
   if disposition['relation']=='conflict':raise ValueError('Conflicting material must remain staged until resolved')
 if evaluation.get('status')!='passed' or evaluation.get('item_sha256')!=current or evaluation.get('item_id')!=x['id'] or evaluation.get('framework_sha256')!=fingerprint(root):raise ValueError('Require passing candidate evals for this exact framework and material')
 if x['track']=='personal' and x['taste'].get('confirmed_preferences') and not review.get('user_confirmation_evidence'):raise ValueError('Personal taste preferences need user confirmation evidence')
 x['status']='active';x['security']={'status':'reviewed','reviewer':review['reviewer'],'review_file':str(Path(x['path']).parent/'review.json'),'sha256':current}
 write(Path(x['path']).parent/'review.json',review);write(Path(x['path']).parent/'eval.json',evaluation);write(Path(x['path']).parent/'manifest.json',x)
 write(root/'catalogue.json',cat);index(root,cat)
 print('Promoted '+x['id']+' into catalogue retrieval; no imported code executed or global skill automatically installed.')

def main():
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--root',type=Path,default=ROOT)
 sub=parser.add_subparsers(dest='command',required=True)
 sub.add_parser('index');sub.add_parser('validate');sub.add_parser('fingerprint')
 p=sub.add_parser('search');p.add_argument('query');p.add_argument('--role',choices=sorted(ROLES));p.add_argument('--track',choices=sorted(TRACKS));p.add_argument('--include-staged',action='store_true')
 p=sub.add_parser('stage');p.add_argument('--input',required=True);p.add_argument('--manifest',required=True);p.add_argument('--store',default=default_store())
 p=sub.add_parser('save',help='personal reference fast path: screenshots + reason, active immediately')
 p.add_argument('--id',required=True);p.add_argument('--title',required=True);p.add_argument('--input',nargs='*',default=[],help='screenshot files or folders')
 p.add_argument('--capture',help='URL or HTML file to screenshot with capture.py');p.add_argument('--fold-only',action='store_true')
 p.add_argument('--source',help='where the design lives (URL)');p.add_argument('--reason',help="the user's own words on why they like it")
 p.add_argument('--context',help='where it applies, e.g. "editorial landing pages"');p.add_argument('--not-for',nargs='*',help='where it should not be applied')
 p.add_argument('--tags',nargs='*',default=[]);p.add_argument('--roles',nargs='*',choices=sorted(ROLES));p.add_argument('--store',default=default_store())
 p=sub.add_parser('evaluate');p.add_argument('--responses',required=True);p.add_argument('--output',required=True);p.add_argument('--item')
 p=sub.add_parser('promote');p.add_argument('--item',required=True);p.add_argument('--review',required=True);p.add_argument('--eval',required=True)
 args=parser.parse_args();root=args.root.resolve();cat=read(root/'catalogue.json')
 if args.command=='save': # resolve caller-relative paths before the chdir below
  args.input=[str(Path(p).expanduser().resolve()) for p in args.input]
  if args.capture and '://' not in args.capture and Path(args.capture).expanduser().exists():args.capture=str(Path(args.capture).expanduser().resolve())
 os.chdir(root) # Resolve portable catalogue paths relative to its location, not the caller.
 if args.command=='index':index(root,cat)
 elif args.command=='validate':
  errors=validate(cat);print(json.dumps({'items':len(cat['items']),'errors':errors},indent=2));return bool(errors)
 elif args.command=='fingerprint':print(fingerprint(root))
 elif args.command=='stage':stage(root,cat,args)
 elif args.command=='save':save(root,cat,args)
 elif args.command=='evaluate':return evaluate(root,args)
 elif args.command=='promote':promote(root,cat,args)
 elif args.command=='search':
  query=token_set(args.query);matches=[]
  for x in cat['items']:
   if x['status'] not in ({'active','legacy-installed','staged'} if args.include_staged else {'active','legacy-installed'}):continue
   if args.role and args.role not in x['roles']:continue
   if args.track and args.track!=x['track']:continue
   hay=token_set(' '.join([x['id'],x['summary'],x.get('collection',''),x.get('category',''),*x['tags'],*x['triggers']]))
   identity=token_set(x["id"]);category=token_set(x.get("category", ""))
   score=len(query&hay)+3*len(query&identity)+2*len(query&category)
   if args.query.strip().lower()==x["id"]:score+=50
   if score or not query:matches.append((score,x))
  print(json.dumps([x for _,x in sorted(matches,key=lambda t:(-t[0],t[1]['id']))[:20]],indent=2))
 return 0

if __name__=='__main__':
 try:sys.exit(main())
 except (ValueError,KeyError,StopIteration,OSError,json.JSONDecodeError) as e:print('Error: '+str(e),file=sys.stderr);sys.exit(2)

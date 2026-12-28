from __future__ import annotations
import hashlib, json
from pathlib import Path
from datetime import datetime, timezone
from typing import Any
try: import fcntl
except ImportError: fcntl = None      # Windows: one process at a time

def now(): return datetime.now(timezone.utc).isoformat()

def _hash(event): return hashlib.sha256(json.dumps({k:v for k,v in event.items() if k!='event_hash'},sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()

def append_event(path:str|Path, event:dict[str,Any]):
    p=Path(path); p.parent.mkdir(parents=True, exist_ok=True)
    e=dict(event); e.setdefault('ts', now())
    with p.open('a+',encoding='utf-8') as f:
        if fcntl: fcntl.flock(f, fcntl.LOCK_EX)
        f.seek(0); last=None
        for line in f:
            if line.strip(): last=line
        e['prev_event_hash']=json.loads(last).get('event_hash') if last else None
        e['event_hash']=_hash(e)
        f.write(json.dumps(e,ensure_ascii=False)+'\n')
    return e

def load_events(path:str|Path):
    p=Path(path)
    if not p.exists(): return []
    return [json.loads(l) for l in p.read_text(encoding='utf-8').splitlines() if l.strip()]

def verify_events(events:list[dict[str,Any]], expected_head:str|None=None, allow_unchained:bool=False):
    """Finds edited, moved, removed or added events. Nothing is signed: someone who can write the file can build a new
    history, and events cut from the end leave a valid chain. Only a head kept elsewhere shows those two.
    Events without a hash are refused, because anyone can put invented events in front of a chain. Recordings started
    before the chain existed need allow_unchained=True; then those events are counted but not checked."""
    issues=[]; last=None; chained=False; unchained=0
    for n,e in enumerate(events,1):
        if 'event_hash' not in e:
            unchained+=1                                        # written before the chain existed
            if chained or not allow_unchained: issues.append({'event':n,'message':'event without a hash'})
            continue
        chained=True
        if e['event_hash']!=_hash(e): issues.append({'event':n,'message':'event hash mismatch'})
        if e.get('prev_event_hash')!=last: issues.append({'event':n,'message':'does not follow the event before it'})
        last=e['event_hash']
    if expected_head is not None and expected_head!=last: issues.append({'event':None,'message':'the recording does not end with the expected head'})
    return {'ok':not issues,'count':len(events),'unchained':unchained,'head':last,'issues':issues}

def summarize(events:list[dict[str,Any]]):
    tools={}; decisions={}; errors=0
    for e in events:
        t=e.get('tool') or e.get('action') or 'unknown'; tools[t]=tools.get(t,0)+1
        d=e.get('decision'); 
        if d: decisions[d]=decisions.get(d,0)+1
        if e.get('error') or e.get('status')=='error': errors+=1
    return {'count':len(events),'tools':tools,'decisions':decisions,'errors':errors}

def diff_runs(a:list[dict[str,Any]], b:list[dict[str,Any]]):
    sa=summarize(a); sb=summarize(b)
    return {'a':sa,'b':sb,'delta':{'count':sb['count']-sa['count'],'errors':sb['errors']-sa['errors']}}

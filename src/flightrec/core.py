from __future__ import annotations
import json
from pathlib import Path
from datetime import datetime, timezone
from typing import Any

def now(): return datetime.now(timezone.utc).isoformat()

def append_event(path:str|Path, event:dict[str,Any]):
    p=Path(path); p.parent.mkdir(parents=True, exist_ok=True)
    e=dict(event); e.setdefault('ts', now())
    with p.open('a',encoding='utf-8') as f: f.write(json.dumps(e,ensure_ascii=False)+'\n')
    return e

def load_events(path:str|Path):
    p=Path(path)
    if not p.exists(): return []
    return [json.loads(l) for l in p.read_text().splitlines() if l.strip()]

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

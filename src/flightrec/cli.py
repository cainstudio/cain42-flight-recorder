from __future__ import annotations
import argparse, json
from .core import append_event, load_events, summarize, diff_runs, verify_events

def main(argv=None):
    p=argparse.ArgumentParser(prog='flightrec', description='CAIN-42 Agent Flight Recorder')
    sub=p.add_subparsers(dest='cmd',required=True)
    r=sub.add_parser('record'); r.add_argument('--log',required=True); r.add_argument('--event',required=True,help='JSON object')
    s=sub.add_parser('summary'); s.add_argument('log')
    d=sub.add_parser('diff'); d.add_argument('a'); d.add_argument('b')
    v=sub.add_parser('verify'); v.add_argument('log'); v.add_argument('--head',help='hash of the last event, kept elsewhere'); v.add_argument('--allow-unchained',action='store_true',help='accept events without a hash at the start, from before the chain existed')
    a=p.parse_args(argv)
    if a.cmd=='record':
        e=append_event(a.log,json.loads(a.event)); print(json.dumps(e,ensure_ascii=False)); return 0
    if a.cmd=='verify':
        r=verify_events(load_events(a.log),a.head,a.allow_unchained); print(json.dumps(r,indent=2)); return 0 if r['ok'] else 2
    if a.cmd=='summary':
        print(json.dumps(summarize(load_events(a.log)),indent=2,ensure_ascii=False)); return 0
    if a.cmd=='diff':
        print(json.dumps(diff_runs(load_events(a.a),load_events(a.b)),indent=2,ensure_ascii=False)); return 0
if __name__=='__main__': raise SystemExit(main())

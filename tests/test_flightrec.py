from flightrec.core import append_event, load_events, summarize, diff_runs

def test_record_and_summary(tmp_path):
    log=tmp_path/'r.jsonl'
    append_event(log,{'tool':'read_file','decision':'allow'})
    append_event(log,{'tool':'shell','decision':'deny'})
    s=summarize(load_events(log))
    assert s['count']==2 and s['decisions']['deny']==1

def test_diff():
    a=[{'tool':'a'},{'tool':'a'}]; b=[{'tool':'a'}]
    d=diff_runs(a,b); assert d['delta']['count']==-1

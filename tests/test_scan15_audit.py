"""Findings of the Scan 15 audit."""
import json
from flightrec.cli import main
from flightrec.core import append_event, load_events, verify_events

def test_changes_are_found(tmp_path):
    log=tmp_path/"r.jsonl"
    for i in range(4): append_event(log,{"tool":f"t{i}"})
    e=load_events(log); head=verify_events(e)["head"]
    assert verify_events(e,head)["ok"]
    for bad in ([e[1],e[0],*e[2:]],[e[0],*e[2:]],e[1:],[*e,{"tool":"x"}],[e[0],{**e[1],"tool":"x"},*e[2:]],[e[0],e[0],*e[1:]]): assert not verify_events(bad)["ok"]
    assert verify_events(e[:-1])["ok"] and not verify_events(e[:-1],head)["ok"]      # a cut end needs the head

def test_old_recordings_and_cli(tmp_path,capsys):
    log=tmp_path/"r.jsonl"; log.write_text('{"tool":"old"}\n'); append_event(log,{"tool":"new"})
    assert main(["verify",str(log)])==2                                      # an event without a hash is refused
    capsys.readouterr()
    assert main(["verify",str(log),"--allow-unchained"])==0 and json.loads(capsys.readouterr().out)["unchained"]==1
    log.write_text(log.read_text().replace("new","bad")); assert main(["verify",str(log),"--allow-unchained"])==2

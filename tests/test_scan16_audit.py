"""Finding of the Scan 16 audit: invented events in front of a chain were accepted."""
import json
from flightrec.cli import main
from flightrec.core import append_event, load_events, verify_events

def test_events_without_a_hash_are_refused(tmp_path):
    log = tmp_path / "r.jsonl"
    for i in range(3): append_event(log, {"tool": f"t{i}"})
    good = load_events(log)
    assert verify_events(good)["ok"]
    planted = [{"tool": "invented", "decision": "allow"}, *good]
    assert not verify_events(planted)["ok"]
    assert verify_events(planted, allow_unchained=True)["unchained"] == 1

def test_old_recordings_need_the_flag(tmp_path, capsys):
    log = tmp_path / "r.jsonl"; log.write_text('{"tool":"old"}\n'); append_event(log, {"tool": "new"})
    assert main(["verify", str(log)]) == 2
    assert main(["verify", str(log), "--allow-unchained"]) == 0

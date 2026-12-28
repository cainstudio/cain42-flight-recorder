# CAIN-42 Agent Flight Recorder (Open Core)

**Record, summarize, and diff agent/tool-call runs.**

Lightweight JSONL flight recorder for agent systems: capture tool calls/decisions, get quick summaries, and diff runs during debugging.

Open Core #9 in the CAIN-42 open-core series.

## Quickstart
```bash
pip install -e .
flightrec record --log run.jsonl --event '{"tool":"read_file","decision":"allow","actor":"agent:1"}'
flightrec record --log run.jsonl --event '{"tool":"shell","decision":"deny","actor":"agent:1"}'
flightrec summary run.jsonl
flightrec diff run-a.jsonl run-b.jsonl
```

## Role, tests and limits

- **Added after the Scan 15 audit:** each new event carries the hash of the one before; `flightrec verify LOG --head HASH` finds edited, moved, removed or added events. **Limit:** nothing is signed. Keep the head somewhere else; without it, events cut from the end or a wholly new history are not noticed.

- **Role:** a simple log of agent and tool calls for finding mistakes. It works on its own.
- **Tests:** 4. Run `pip install -e . pytest && pytest`.
- **Not evidence:** lines are not hashed, linked or signed. Anyone who can write the file can change, remove or add lines, and nothing shows it. It records what it is told and does not stop any action.

**Independent checks: none.** All tests are our own. What FIRME AI claims about CAIN-42, with evidence and failures, is kept in one place: [status](https://github.com/cainstudio/cain-42-public-evidence/blob/main/README.md). This repository holds no result of the CAIN-42 research.

## License
Apache-2.0 © 2026 FIRME AI CORPORATION.

## What the audits changed
- **Changed after the Scan 15 audit:** every event now names the one before it, so an edited, moved or removed event is found.
- **Changed after the Scan 16 audit:** events with no hash were accepted at the start of a recording, so anyone could put invented events in front of a real chain and `verify` still said `ok`. They are now refused. A recording made before the chain existed needs `--allow-unchained`; its unhashed events are then counted, not checked.
- **Still open:** nothing is signed. Someone who can write the file can build a whole new history, and events cut from the end leave a valid chain. Keep the `head` that `verify` prints somewhere else and pass it with `--head`.

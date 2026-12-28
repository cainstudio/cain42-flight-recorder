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

- **Role:** a simple log of agent and tool calls for finding mistakes. It works on its own.
- **Tests:** 2. Run `pip install -e . pytest && pytest`.
- **Not evidence:** lines are not hashed, linked or signed. Anyone who can write the file can change, remove or add lines, and nothing shows it. It records what it is told and does not stop any action.

**Independent checks: none.** All tests are our own. What FIRME AI claims about CAIN-42, with evidence and failures, is kept in one place: [status](https://github.com/cainstudio/cain-42-public-evidence/blob/main/README.md). This repository holds no result of the CAIN-42 research.

## License
Apache-2.0 © 2026 FIRME AI CORPORATION.

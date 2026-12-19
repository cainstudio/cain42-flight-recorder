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

## License
Apache-2.0 © 2026 FIRME AI CORPORATION.

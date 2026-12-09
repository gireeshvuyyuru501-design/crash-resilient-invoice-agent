# Crash-Resilient Invoice Agent

A small, local demonstration of durable invoice processing with explicit human approval and idempotent ledger writes.

## Tech stack

- Python 3.10+
- SQLite through Python's standard-library `sqlite3` module

## Run

From this project folder:

```powershell
python demo.py
```

## Verified result

The demo simulates a worker exiting after committing a ledger row but before completing its job. A restart completes the approved job without duplicating that row. The run passed, as did `python -m compileall -q demo.py`.

Actual captured terminal output: [demo/demo-output.txt](demo/demo-output.txt).

## Scope

Uses synthetic invoice data and a simulated SQLite ledger. No payment provider or funds are involved. This is a demonstration, not a production accounting system.

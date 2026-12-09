# Crash-Resilient Invoice Agent

Durable SQLite jobs, human approval, and idempotent simulated ledger writes.

## Run and verify

Use Python 3.10 or newer. From this folder run:

```powershell
python demo.py
```

The default run uses the Python standard library and synthetic data. It raises an error if a check fails.

## Verified demo output

```text
Human approval recorded for INV-201
Worker exited after ledger commit, before completing the job
PASS: restart completed the job with exactly one simulated ledger entry
```

## Scope

The simulated ledger uses SQLite. No payment provider or funds are involved.

## Publish

Follow [COPILOT_HANDOFF.md](COPILOT_HANDOFF.md).

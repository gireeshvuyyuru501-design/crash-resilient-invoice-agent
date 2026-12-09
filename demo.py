import os
import gc
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

def worker(db, crash):
    with sqlite3.connect(db) as conn:
        pending = conn.execute("SELECT id FROM jobs WHERE status='approved'").fetchall()
        for (invoice,) in pending:
            conn.execute("INSERT OR IGNORE INTO ledger VALUES (?)", (invoice,))
            conn.commit()
            if crash:
                os._exit(42)
            conn.execute("UPDATE jobs SET status='complete' WHERE id=?", (invoice,))

def demo():
    tmp = tempfile.mkdtemp()
    try:
        db = Path(tmp) / 'demo.sqlite'
        with sqlite3.connect(db) as conn:
            conn.executescript("""
            CREATE TABLE jobs(id TEXT PRIMARY KEY, status TEXT);
            CREATE TABLE ledger(id TEXT PRIMARY KEY);
            INSERT INTO jobs VALUES ('INV-201', 'review');
            """)
        command = [sys.executable, __file__, 'worker', str(db)]
        subprocess.run(command, check=True)
        with sqlite3.connect(db) as conn:
            assert conn.execute("SELECT count(*) FROM ledger").fetchone()[0] == 0
            conn.execute("UPDATE jobs SET status='approved' WHERE id='INV-201'")
        print("Human approval recorded for INV-201")
        assert subprocess.run(command + ['crash']).returncode == 42
        with sqlite3.connect(db) as conn:
            assert conn.execute("SELECT status FROM jobs").fetchone()[0] == 'approved'
        print("Worker exited after ledger commit, before completing the job")
        for _ in range(2):
            subprocess.run(command, check=True)
        with sqlite3.connect(db) as conn:
            assert conn.execute("SELECT count(*) FROM ledger").fetchone()[0] == 1
            assert conn.execute("SELECT status FROM jobs").fetchone()[0] == 'complete'
        print("PASS: restart completed the job with exactly one simulated ledger entry")
    finally:
        gc.collect()
        shutil.rmtree(tmp, ignore_errors=True)

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'worker':
        worker(sys.argv[2], 'crash' in sys.argv[3:])
    else:
        demo()

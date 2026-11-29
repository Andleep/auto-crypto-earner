"""SQLite persistence for opportunities, activity and verifiable payout evidence."""

import sqlite3
from pathlib import Path

SCHEMA = """
PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS opportunities (
 id INTEGER PRIMARY KEY,
 name TEXT NOT NULL,
 url TEXT NOT NULL UNIQUE,
 terms_url TEXT,
 country_eligible INTEGER,
 requires_deposit INTEGER NOT NULL DEFAULT 0,
 requires_purchase INTEGER NOT NULL DEFAULT 0,
 requires_subscription INTEGER NOT NULL DEFAULT 0,
 requires_human_action INTEGER NOT NULL DEFAULT 0,
 official_api INTEGER NOT NULL DEFAULT 0,
 payout_method TEXT,
 minimum_withdrawal TEXT,
 status TEXT NOT NULL DEFAULT 'discovered',
 notes TEXT NOT NULL DEFAULT '',
 created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
 updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS activity (
 id INTEGER PRIMARY KEY,
 opportunity_id INTEGER NOT NULL REFERENCES opportunities(id),
 action TEXT NOT NULL,
 details TEXT NOT NULL DEFAULT '',
 created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS payout_evidence (
 id INTEGER PRIMARY KEY,
 opportunity_id INTEGER NOT NULL REFERENCES opportunities(id),
 asset TEXT NOT NULL,
 amount TEXT NOT NULL,
 network TEXT,
 transaction_id TEXT NOT NULL UNIQUE,
 explorer_url TEXT,
 verified INTEGER NOT NULL DEFAULT 0,
 created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
"""

def connect(path: str = "data/ace.sqlite3") -> sqlite3.Connection:
    db_path = Path(path)
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn

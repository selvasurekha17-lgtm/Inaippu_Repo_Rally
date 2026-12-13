"""
SQLite database layer for INAIPPU.
Stores government schemes (seeded from scheme_data.py) and provides
clean query helpers for the Flask application.
"""

import json
import os
import sqlite3
from scheme_data import SCHEMES

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "inaippu.db")


def get_connection(db_path=None):
    """Return a SQLite connection with row_factory enabled."""
    conn = sqlite3.connect(db_path or DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(db_path=None):
    """Create tables if they do not exist and seed/update scheme data."""
    conn = get_connection(db_path)
    try:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS schemes (
                id TEXT PRIMARY KEY,
                level TEXT NOT NULL,
                state TEXT NOT NULL,
                category TEXT NOT NULL,
                official_url TEXT NOT NULL,
                source TEXT NOT NULL,
                last_verified TEXT NOT NULL,
                verified INTEGER NOT NULL DEFAULT 1,
                payload_json TEXT NOT NULL
            )
            """
        )
        for scheme in SCHEMES:
            conn.execute(
                """
                INSERT INTO schemes (id, level, state, category, official_url, source, last_verified, verified, payload_json)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(id) DO UPDATE SET
                    level = excluded.level,
                    state = excluded.state,
                    category = excluded.category,
                    official_url = excluded.official_url,
                    source = excluded.source,
                    last_verified = excluded.last_verified,
                    verified = excluded.verified,
                    payload_json = excluded.payload_json
                """,
                (
                    scheme["id"],
                    scheme["level"],
                    scheme["state"],
                    scheme["category"],
                    scheme["official_url"],
                    scheme["source"],
                    scheme["last_verified"],
                    1 if scheme.get("verified", True) else 0,
                    json.dumps(scheme, ensure_ascii=False),
                ),
            )
        conn.commit()
    finally:
        conn.close()


def get_schemes(level="all", state="All", db_path=None):
    """
    Fetch schemes filtered by government level ('central', 'state', 'all')
    and state ('Tamil Nadu', 'All', etc.).
    """
    conn = get_connection(db_path)
    try:
        query = "SELECT payload_json FROM schemes WHERE 1=1"
        params = []

        if level == "central":
            query += " AND level = 'central'"
        elif level == "state":
            query += " AND level = 'state'"
            if state and state != "All":
                query += " AND state = ?"
                params.append(state)
        elif level == "all":
            if state and state != "All":
                query += " AND (level = 'central' OR state = ?)"
                params.append(state)

        rows = conn.execute(query, params).fetchall()
        return [json.loads(row["payload_json"]) for row in rows]
    finally:
        conn.close()


def get_scheme_by_id(scheme_id, db_path=None):
    """Fetch a single scheme by its ID, or None if not found."""
    conn = get_connection(db_path)
    try:
        row = conn.execute(
            "SELECT payload_json FROM schemes WHERE id = ?", (scheme_id,)
        ).fetchone()
        return json.loads(row["payload_json"]) if row else None
    finally:
        conn.close()

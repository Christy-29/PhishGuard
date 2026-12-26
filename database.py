
import sqlite3
import json
from datetime import datetime


DATABASE = "phishguard.db"


def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS scan_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT NOT NULL,
            hostname TEXT,
            risk_score INTEGER,
            risk_level TEXT,
            reasons TEXT,
            scan_time TEXT
        )
    """)

    connection.commit()
    connection.close()


def save_scan(result):
    connection = get_connection()

    connection.execute("""
        INSERT INTO scan_history
        (url, hostname, risk_score, risk_level, reasons, scan_time)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        result["url"],
        result["hostname"],
        result["risk_score"],
        result["risk_level"],
        json.dumps(result["reasons"]),
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    connection.commit()
    connection.close()


def get_history():
    connection = get_connection()

    records = connection.execute("""
        SELECT * FROM scan_history
        ORDER BY id DESC
    """).fetchall()

    connection.close()

    history = []

    for record in records:
        item = dict(record)
        item["reasons"] = json.loads(item["reasons"])
        history.append(item)

    return history


def get_dashboard_stats():
    connection = get_connection()

    total = connection.execute(
        "SELECT COUNT(*) FROM scan_history"
    ).fetchone()[0]

    low_risk = connection.execute(
        "SELECT COUNT(*) FROM scan_history WHERE risk_level = 'Low Risk'"
    ).fetchone()[0]

    flagged = connection.execute(
        "SELECT COUNT(*) FROM scan_history WHERE risk_level != 'Low Risk'"
    ).fetchone()[0]

    connection.close()

    return {
        "total_scans": total,
        "low_risk": low_risk,
        "flagged": flagged
    }


initialize_database()

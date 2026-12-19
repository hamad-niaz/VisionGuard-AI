
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "visionguard.db"


def test_database_exists():
    assert DB_PATH.exists()


def test_events_table():
    connection = sqlite3.connect(DB_PATH)

    result = connection.execute("""
        SELECT name FROM sqlite_master
        WHERE type='table' AND name='events'
    """).fetchone()

    connection.close()

    assert result is not None


def test_event_records():
    connection = sqlite3.connect(DB_PATH)

    count = connection.execute(
        "SELECT COUNT(*) FROM events"
    ).fetchone()[0]

    connection.close()

    assert count > 0

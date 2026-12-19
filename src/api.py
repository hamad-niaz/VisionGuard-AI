
import sqlite3
from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "visionguard.db"

app = FastAPI(
    title="VisionGuard AI API",
    description="Real-time restricted zone monitoring system"
)


def get_events():

    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    events = connection.execute("""
        SELECT id, tracking_id, event_type, event_time
        FROM events
        ORDER BY id DESC
    """).fetchall()

    connection.close()

    return [dict(event) for event in events]


@app.get("/")
def dashboard():

    events = get_events()

    entries = sum(
        event["event_type"] == "ZONE_ENTRY"
        for event in events
    )

    exits = sum(
        event["event_type"] == "ZONE_EXIT"
        for event in events
    )

    rows = ""

    for event in events[:20]:

        rows += f"""
        <tr>
            <td>{event['id']}</td>
            <td>Person {event['tracking_id']}</td>
            <td>{event['event_type']}</td>
            <td>{event['event_time']}</td>
        </tr>
        """

    if not rows:
        rows = """
        <tr>
            <td colspan="4">No events recorded yet.</td>
        </tr>
        """

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>VisionGuard AI Dashboard</title>

        <meta http-equiv="refresh" content="5">

        <style>
            body {{
                font-family: Arial, sans-serif;
                background: #111827;
                color: white;
                padding: 30px;
            }}

            h1 {{
                color: #38bdf8;
            }}

            .cards {{
                display: flex;
                gap: 20px;
                flex-wrap: wrap;
                margin: 25px 0;
            }}

            .card {{
                background: #1f2937;
                padding: 25px;
                border-radius: 10px;
                min-width: 180px;
            }}

            .card h2 {{
                font-size: 32px;
                margin: 10px 0;
            }}

            table {{
                width: 100%;
                border-collapse: collapse;
                background: #1f2937;
            }}

            th, td {{
                padding: 14px;
                border-bottom: 1px solid #374151;
                text-align: left;
            }}

            th {{
                color: #38bdf8;
            }}

            .entry {{
                color: #f87171;
            }}

            .exit {{
                color: #4ade80;
            }}
        </style>
    </head>

    <body>

        <h1>VisionGuard AI</h1>
        <p>Restricted Zone Monitoring Dashboard</p>

        <div class="cards">

            <div class="card">
                <p>Total Events</p>
                <h2>{len(events)}</h2>
            </div>

            <div class="card">
                <p>Zone Entries</p>
                <h2>{entries}</h2>
            </div>

            <div class="card">
                <p>Zone Exits</p>
                <h2>{exits}</h2>
            </div>

        </div>

        <h2>Recent Event History</h2>

        <table>
            <tr>
                <th>ID</th>
                <th>Person</th>
                <th>Event</th>
                <th>Timestamp</th>
            </tr>

            {rows}

        </table>

        <p style="color:#9ca3af; margin-top:20px;">
            Dashboard refreshes every 5 seconds.
        </p>

    </body>
    </html>
    """

    return HTMLResponse(content=html)


@app.get("/api/events")
def events_api():

    return get_events()


@app.get("/api/stats")
def stats_api():

    events = get_events()

    entries = sum(
        event["event_type"] == "ZONE_ENTRY"
        for event in events
    )

    exits = sum(
        event["event_type"] == "ZONE_EXIT"
        for event in events
    )

    return {
        "total_events": len(events),
        "zone_entries": entries,
        "zone_exits": exits
    }


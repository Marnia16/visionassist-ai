import sqlite3
import datetime

DB_NAME = "memory.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("""CREATE TABLE IF NOT EXISTS memory
        (object TEXT, location TEXT, nearby TEXT, timestamp TEXT)""")
    conn.commit()
    return conn

def store_object(object_name: str, location: str, nearby_objects: list) -> dict:
    conn = init_db()
    conn.execute(
        "INSERT INTO memory VALUES (?,?,?,?)",
        (object_name.lower(), location, ",".join(nearby_objects), datetime.datetime.now().isoformat())
    )
    conn.commit()
    conn.close()
    return {"stored": True, "object": object_name}

def recall_object(object_name: str) -> dict:
    conn = init_db()
    row = conn.execute(
        "SELECT location, nearby, timestamp FROM memory WHERE object=? ORDER BY timestamp DESC LIMIT 1",
        (object_name.lower(),)
    ).fetchone()
    conn.close()

    if not row:
        return {"found": False, "spoken_response": f"I haven't seen your {object_name} yet."}

    location, nearby, ts = row
    nearby_str = f" beside your {nearby.split(',')[0]}" if nearby else ""
    return {
        "found": True,
        "spoken_response": f"Your {object_name} was last seen on the {location}{nearby_str}.",
        "location": location,
        "nearby": nearby.split(",") if nearby else [],
        "timestamp": ts
    }

def clear_db():
    """Utility for testing — wipes all memory."""
    conn = init_db()
    conn.execute("DELETE FROM memory")
    conn.commit()
    conn.close()
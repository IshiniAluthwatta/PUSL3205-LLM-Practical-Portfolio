import re
import sqlite3
from contextlib import closing
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "sandbox" / "agent_memory.sqlite3"


def get_connection() -> sqlite3.Connection:
    """Ensure sandbox exists and return a SQLite connection."""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH, timeout=10)


def initialize_database() -> str:
    """Create the SQLite database and memories table if absent."""
    with closing(get_connection()) as conn, conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS memories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                memory_key TEXT NOT NULL UNIQUE,
                memory_value TEXT NOT NULL,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );
            """
        )
    return f"Database initialized at {DB_PATH}."


def normalize_key(key: str) -> str:
    """Normalize memory key spelling and word separators."""
    key = re.sub(r"[\s_-]+", "_", key.strip().lower()).strip("_")
    key = re.sub(r"^my_", "", key).replace("favorite", "favourite")
    aliases = {"user_name": "name", "full_name": "name", "subject_preference": "favourite_subject",
               "place_of_residence": "location", "where_i_live": "location",
               "registration_number": "student_registration_number", "student_id": "student_registration_number"}
    return aliases.get(key, key)


def save_memory(key: str, value: str) -> str:
    """Store or update explicitly supplied information using parameterised SQL."""
    clean_key = normalize_key(key)
    clean_value = value.strip()
    if not clean_key or not clean_value:
        raise ValueError("Memory key and value cannot be empty.")
    initialize_database()
    with closing(get_connection()) as conn, conn:
        conn.execute(
            """
            INSERT INTO memories (memory_key, memory_value, updated_at)
            VALUES (?, ?, CURRENT_TIMESTAMP)
            ON CONFLICT(memory_key) DO UPDATE SET
                memory_value = excluded.memory_value,
                updated_at = CURRENT_TIMESTAMP;
            """,
            (clean_key, clean_value),
        )
    return f"Saved memory '{clean_key}': {clean_value}"


def search_memory(query: str | None) -> str:
    """Retrieve a stored fact by key, or search by literal value text."""
    if not isinstance(query, str) or not query.strip():
        return "Search query cannot be empty."
    clean_query = query.strip().lower().replace("’", "'").rstrip("? .")
    # Convert common natural-language requests to their memory keys.
    question = re.fullmatch(r"(?:what is|what's|do you remember|tell me)\s+my\s+(.+)", clean_query)
    exact_only = bool(question) or clean_query.startswith("my ")
    if question:
        clean_query = question.group(1)
    elif clean_query in {"where do i live", "where i live"}:
        clean_query = "location"
        exact_only = True
    key = normalize_key(clean_query)
    initialize_database()
    with closing(get_connection()) as conn:
        rows = conn.execute(
            "SELECT memory_key, memory_value, updated_at FROM memories WHERE memory_key = ?",
            (key,),
        ).fetchall()
        # Preserve literal value search for short non-question queries. Do not
        # allow LIKE wildcards or return unrelated records for a missing fact.
        if not rows and not exact_only and not re.search(r"\b(?:what|where|who|which|why|how)\b", clean_query):
            rows = conn.execute(
                "SELECT memory_key, memory_value, updated_at FROM memories "
                "WHERE instr(lower(memory_value), ?) > 0 ORDER BY updated_at DESC, id DESC LIMIT 10",
                (clean_query,),
            ).fetchall()
    if not rows:
        return f"No matching memories found for '{key}'."
    return "\n".join(f"- {k}: {v} (updated UTC: {t})" for k, v, t in rows)


if __name__ == "__main__":
    print(initialize_database())

import sqlite3

conn = sqlite3.connect(
    "memories.db"
)

cursor = conn.cursor()

cursor.execute("""

CREATE TABLE IF NOT EXISTS memories (

id INTEGER PRIMARY KEY,

memory TEXT,

importance REAL,

reason TEXT

)

""")

conn.commit()


def save_memory(memory):

    cursor.execute(

        """
        INSERT INTO memories
        (memory, importance, reason)

        VALUES (?, ?, ?)
        """,

        (
            memory["memory"],
            memory["importance"],
            memory["reason"]
        )
    )

    conn.commit()
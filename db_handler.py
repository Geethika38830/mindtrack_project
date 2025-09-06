import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "mindtrack.db")
DB_PATH = os.path.abspath(DB_PATH)

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute(
        """
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT,
            sentiment TEXT,
            sentiment_score REAL,
            toxicity REAL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    conn.commit()
    conn.close()

def save_analysis(text: str, sentiment: str, score: float, toxicity: float):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute(
        "INSERT INTO history (text, sentiment, sentiment_score, toxicity) VALUES (?, ?, ?, ?)",
        (text, sentiment, float(score), float(toxicity if toxicity is not None else -1)),
    )
    conn.commit()
    conn.close()

def get_history():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT sentiment_score, toxicity, timestamp FROM history ORDER BY timestamp ASC")
    rows = c.fetchall()
    conn.close()
    return rows

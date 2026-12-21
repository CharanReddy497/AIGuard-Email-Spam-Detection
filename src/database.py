
import sqlite3
from pathlib import Path

# Database location
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "prediction_history.db"


# Create database and table
def init_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT NOT NULL,
            prediction TEXT NOT NULL,
            confidence REAL,
            spam_probability REAL,
            ham_probability REAL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


# Save prediction
def save_prediction(email, prediction, confidence,
                    spam_probability, ham_probability):

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO predictions
        (email, prediction, confidence,
         spam_probability, ham_probability)
        VALUES (?, ?, ?, ?, ?)
    """, (
        email,
        prediction,
        confidence,
        spam_probability,
        ham_probability
    ))

    connection.commit()
    connection.close()


# Get prediction history
def get_history():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM predictions
        ORDER BY id DESC
    """)

    records = [dict(row) for row in cursor.fetchall()]

    connection.close()
    return records

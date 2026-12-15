import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(__file__), "expenses.db")

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                amount INTEGER NOT NULL,
                tx_type TEXT NOT NULL
            )
            """
        )
def get_all_transactions():
    with get_connection() as conn:
        return conn.execute(
            " SELECT id , title, amount , tx_type FROM transactions ORDER BY id DESC"
        ).fetchall()

def insert_transaction(title, amount, tx_type):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO transactions (title, amount, tx_type) VALUES (?, ?, ?)",
            (title, amount, tx_type),
        )
        conn.commit()
def delete_transaction_by_id(tx_id):
    with get_connection() as conn:
        conn.execute("DELETE FROM transactions WHERE id = ?", (tx_id,))
        conn.commit()
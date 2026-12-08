
def get_conversations():

    connection = sqlite3.connect(DATABASE_FILE)

    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, customer_question, ai_answer, status, created_at
        FROM conversations
        ORDER BY id DESC
    """)

    conversations = cursor.fetchall()

    connection.close()

    return conversations

import sqlite3
from datetime import datetime

from config import BASE_DIR

DATABASE_FILE = BASE_DIR + "/techstore.db"


def create_database():

    connection = sqlite3.connect(DATABASE_FILE)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS conversations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_question TEXT NOT NULL,
            ai_answer TEXT NOT NULL,
            status TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def save_conversation(question, answer, status):

    connection = sqlite3.connect(DATABASE_FILE)

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO conversations
        (customer_question, ai_answer, status, created_at)
        VALUES (?, ?, ?, ?)
    """, (
        question,
        answer,
        status,
        datetime.now().isoformat(timespec="seconds")
    ))

    connection.commit()
    connection.close()

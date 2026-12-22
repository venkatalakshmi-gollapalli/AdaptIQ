"""SQLite database helpers for AdaptIQ."""
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "adaptiq.db"

def get_db_connection():
    connection = sqlite3.connect(str(DATABASE_PATH))
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection

def create_tables():
    """Create or safely extend application tables without deleting existing questions."""
    with get_db_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS questions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                topic TEXT NOT NULL,
                question TEXT NOT NULL,
                option_a TEXT, option_b TEXT, option_c TEXT, option_d TEXT,
                correct_answer TEXT, difficulty TEXT,
                question_type TEXT DEFAULT 'MCQ',
                sample_answer TEXT,
                concept_tag TEXT,
                misconception_tag TEXT
            )
        """)
        columns = {row["name"] for row in connection.execute("PRAGMA table_info(questions)")}
        additions = {
            "question_type": "TEXT DEFAULT 'MCQ'",
            "sample_answer": "TEXT",
            "concept_tag": "TEXT",
            "misconception_tag": "TEXT",
        }
        for column, definition in additions.items():
            if column not in columns:
                connection.execute(f"ALTER TABLE questions ADD COLUMN {column} {definition}")

        connection.execute("""
            CREATE TABLE IF NOT EXISTS assessment_attempts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_name TEXT NOT NULL DEFAULT 'Learner',
                user_id INTEGER,
                topic TEXT NOT NULL,
                score REAL NOT NULL DEFAULT 0,
                total_questions INTEGER NOT NULL DEFAULT 10,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)
        attempt_columns = {row["name"] for row in connection.execute("PRAGMA table_info(assessment_attempts)")}
        if "user_id" not in attempt_columns:
            connection.execute("ALTER TABLE assessment_attempts ADD COLUMN user_id INTEGER")

        connection.execute("""
            CREATE TABLE IF NOT EXISTS assessment_responses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                attempt_id INTEGER NOT NULL,
                question_id INTEGER NOT NULL,
                answer TEXT,
                is_correct INTEGER,
                awarded_score REAL DEFAULT 0,
                feedback TEXT,
                FOREIGN KEY(attempt_id) REFERENCES assessment_attempts(id) ON DELETE CASCADE,
                FOREIGN KEY(question_id) REFERENCES questions(id)
            )
        """)
        # Keep compatibility with the original responses table.
        connection.execute("""
            CREATE TABLE IF NOT EXISTS responses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_name TEXT,
                question_id INTEGER,
                selected_answer TEXT,
                is_correct INTEGER,
                FOREIGN KEY (question_id) REFERENCES questions(id)
            )
        """)
        connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE COLLATE NOCASE,
                password_hash TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)
        connection.execute("CREATE INDEX IF NOT EXISTS idx_questions_topic ON questions(topic)")
        connection.execute("CREATE INDEX IF NOT EXISTS idx_attempts_topic ON assessment_attempts(topic)")

def get_topics():
    with get_db_connection() as connection:
        rows = connection.execute(
            "SELECT topic, COUNT(*) AS question_count FROM questions GROUP BY topic ORDER BY topic"
        ).fetchall()
    return [dict(row) for row in rows]

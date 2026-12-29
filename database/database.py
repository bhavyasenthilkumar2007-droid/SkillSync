
import sqlite3
from config import Config


def get_connection():
    connection = sqlite3.connect(Config.DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS analyses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            job_role TEXT NOT NULL,
            match_score REAL NOT NULL,
            extracted_skills TEXT,
            missing_skills TEXT,
            suggestions TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    connection.commit()
    connection.close()


def create_user(name, email, password):
    connection = get_connection()

    try:
        connection.execute(
            "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
            (name, email, password)
        )
        connection.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        connection.close()


def get_user_by_email(email):
    connection = get_connection()

    user = connection.execute(
        "SELECT * FROM users WHERE email = ?",
        (email,)
    ).fetchone()

    connection.close()
    return user


def save_analysis(user_id, job_role, score,
                  extracted_skills, missing_skills, suggestions):

    connection = get_connection()

    connection.execute("""
        INSERT INTO analyses
        (user_id, job_role, match_score,
         extracted_skills, missing_skills, suggestions)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        user_id,
        job_role,
        score,
        extracted_skills,
        missing_skills,
        suggestions
    ))

    connection.commit()
    connection.close()


def get_user_analyses(user_id):
    connection = get_connection()

    results = connection.execute("""
        SELECT * FROM analyses
        WHERE user_id = ?
        ORDER BY created_at DESC
    """, (user_id,)).fetchall()

    connection.close()
    return results


def get_analysis_by_id(analysis_id, user_id):
    connection = get_connection()

    result = connection.execute("""
        SELECT * FROM analyses
        WHERE id = ? AND user_id = ?
    """, (analysis_id, user_id)).fetchone()

    connection.close()
    return result

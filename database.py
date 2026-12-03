import os
import sqlite3
from pathlib import Path
import mysql.connector

BASE_DIR = Path(__file__).resolve().parent
SQLITE_DB_PATH = BASE_DIR / "career_guidance.db"

# MySQL Configuration (defaults to environment or standard local settings)
MYSQL_CONFIG = {
    "host": os.environ.get("MYSQL_HOST", "127.0.0.1"),
    "user": os.environ.get("MYSQL_USER", "root"),
    "password": os.environ.get("MYSQL_PASSWORD", ""),
    "database": os.environ.get("MYSQL_DATABASE", "career_guidance"),
}

_db_type = None


def test_mysql_connection():
    """Test if MySQL server is reachable and credentials are valid."""
    if os.environ.get("USE_SQLITE", "").lower() in ("1", "true", "yes"):
        return False
    try:
        # Try connecting to MySQL server directly
        cfg = MYSQL_CONFIG.copy()
        db_name = cfg.pop("database", "career_guidance")
        conn = mysql.connector.connect(**cfg)
        cursor = conn.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{db_name}`")
        conn.commit()
        cursor.close()
        conn.close()
        return True
    except Exception:
        return False


def get_db_type():
    global _db_type
    if _db_type is None:
        if test_mysql_connection():
            _db_type = "mysql"
            print("[Database] Connected successfully to MySQL database.")
        else:
            _db_type = "sqlite"
            print(f"[Database] Using SQLite database at {SQLITE_DB_PATH} (Zero-config mode).")
    return _db_type


def get_connection():
    """Returns an active database connection based on active engine."""
    db_type = get_db_type()
    if db_type == "mysql":
        return mysql.connector.connect(**MYSQL_CONFIG)
    else:
        conn = sqlite3.connect(str(SQLITE_DB_PATH))
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        return conn


def init_db():
    """Create all required tables if they don't already exist."""
    db_type = get_db_type()

    if db_type == "mysql":
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(120) NOT NULL,
                    email VARCHAR(120) UNIQUE NOT NULL,
                    password VARCHAR(255) NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS profiles (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    user_id INT UNIQUE NOT NULL,
                    age INT,
                    education VARCHAR(100),
                    degree VARCHAR(100),
                    branch VARCHAR(100),
                    cgpa DECIMAL(4, 2),
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                );
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS assessments (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    user_id INT NOT NULL,
                    programming INT NOT NULL,
                    mathematics INT NOT NULL,
                    communication INT NOT NULL,
                    ai_interest INT NOT NULL,
                    data_analysis INT NOT NULL,
                    creativity INT NOT NULL,
                    problem_solving INT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                );
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS recommendations (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    user_id INT NOT NULL,
                    career VARCHAR(120) NOT NULL,
                    match_percentage DECIMAL(5, 2),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                );
            """)
            conn.commit()
        finally:
            cursor.close()
            conn.close()

    else:
        # SQLite
        conn = get_connection()
        try:
            conn.executescript("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    password TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );

                CREATE TABLE IF NOT EXISTS profiles (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER UNIQUE NOT NULL,
                    age INTEGER,
                    education TEXT,
                    degree TEXT,
                    branch TEXT,
                    cgpa REAL,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                );

                CREATE TABLE IF NOT EXISTS assessments (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    programming INTEGER NOT NULL,
                    mathematics INTEGER NOT NULL,
                    communication INTEGER NOT NULL,
                    ai_interest INTEGER NOT NULL,
                    data_analysis INTEGER NOT NULL,
                    creativity INTEGER NOT NULL,
                    problem_solving INTEGER NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                );

                CREATE TABLE IF NOT EXISTS recommendations (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    career TEXT NOT NULL,
                    match_percentage REAL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                );
            """)
            conn.commit()
        finally:
            conn.close()


def create_user(name, email, password_hash):
    """Inserts a new user. Raises IntegrityError if email already exists."""
    db_type = get_db_type()
    conn = get_connection()

    if db_type == "mysql":
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)",
                (name.strip(), email.strip().lower(), password_hash)
            )
            conn.commit()
            return cursor.lastrowid
        finally:
            cursor.close()
            conn.close()
    else:
        try:
            cursor = conn.execute(
                "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
                (name.strip(), email.strip().lower(), password_hash)
            )
            conn.commit()
            return cursor.lastrowid
        except sqlite3.IntegrityError as e:
            raise e
        finally:
            conn.close()


def get_user_by_email(email):
    """Retrieves a user record by email."""
    db_type = get_db_type()
    conn = get_connection()

    if db_type == "mysql":
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                "SELECT id, name, email, password FROM users WHERE email = %s",
                (email.strip().lower(),)
            )
            return cursor.fetchone()
        finally:
            cursor.close()
            conn.close()
    else:
        try:
            row = conn.execute(
                "SELECT id, name, email, password FROM users WHERE email = ?",
                (email.strip().lower(),)
            )
            row = row.fetchone()
            return dict(row) if row else None
        finally:
            conn.close()


def get_user_by_id(user_id):
    """Retrieves a user record by id."""
    db_type = get_db_type()
    conn = get_connection()

    if db_type == "mysql":
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                "SELECT id, name, email FROM users WHERE id = %s",
                (user_id,)
            )
            return cursor.fetchone()
        finally:
            cursor.close()
            conn.close()
    else:
        try:
            row = conn.execute(
                "SELECT id, name, email FROM users WHERE id = ?",
                (user_id,)
            ).fetchone()
            return dict(row) if row else None
        finally:
            conn.close()


def update_user_password(user_id, password_hash):
    """Upgrades or updates a user's password hash."""
    db_type = get_db_type()
    conn = get_connection()

    if db_type == "mysql":
        cursor = conn.cursor()
        try:
            cursor.execute(
                "UPDATE users SET password = %s WHERE id = %s",
                (password_hash, user_id)
            )
            conn.commit()
        finally:
            cursor.close()
            conn.close()
    else:
        try:
            conn.execute(
                "UPDATE users SET password = ? WHERE id = ?",
                (password_hash, user_id)
            )
            conn.commit()
        finally:
            conn.close()


def save_profile(user_id, age, education, degree, branch, cgpa):
    """Inserts or updates a student's academic profile."""
    db_type = get_db_type()
    conn = get_connection()

    if db_type == "mysql":
        cursor = conn.cursor()
        try:
            cursor.execute(
                """
                INSERT INTO profiles (user_id, age, education, degree, branch, cgpa)
                VALUES (%s, %s, %s, %s, %s, %s)
                ON DUPLICATE KEY UPDATE
                    age = VALUES(age),
                    education = VALUES(education),
                    degree = VALUES(degree),
                    branch = VALUES(branch),
                    cgpa = VALUES(cgpa)
                """,
                (user_id, age, education, degree, branch, cgpa)
            )
            conn.commit()
        finally:
            cursor.close()
            conn.close()
    else:
        try:
            conn.execute(
                """
                INSERT INTO profiles (user_id, age, education, degree, branch, cgpa)
                VALUES (?, ?, ?, ?, ?, ?)
                ON CONFLICT(user_id) DO UPDATE SET
                    age = excluded.age,
                    education = excluded.education,
                    degree = excluded.degree,
                    branch = excluded.branch,
                    cgpa = excluded.cgpa
                """,
                (user_id, age, education, degree, branch, cgpa)
            )
            conn.commit()
        finally:
            conn.close()


def get_profile(user_id):
    """Retrieves a student's academic profile."""
    db_type = get_db_type()
    conn = get_connection()

    if db_type == "mysql":
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                "SELECT age, education, degree, branch, cgpa FROM profiles WHERE user_id = %s",
                (user_id,)
            )
            return cursor.fetchone() or {}
        finally:
            cursor.close()
            conn.close()
    else:
        try:
            row = conn.execute(
                "SELECT age, education, degree, branch, cgpa FROM profiles WHERE user_id = ?",
                (user_id,)
            ).fetchone()
            return dict(row) if row else {}
        finally:
            conn.close()


def save_assessment(user_id, scores):
    """Saves 7 assessment scores."""
    db_type = get_db_type()
    conn = get_connection()

    if db_type == "mysql":
        cursor = conn.cursor()
        try:
            cursor.execute(
                """
                INSERT INTO assessments (
                    user_id, programming, mathematics, communication,
                    ai_interest, data_analysis, creativity, problem_solving
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                """,
                (user_id, *scores)
            )
            conn.commit()
            return cursor.lastrowid
        finally:
            cursor.close()
            conn.close()
    else:
        try:
            cursor = conn.execute(
                """
                INSERT INTO assessments (
                    user_id, programming, mathematics, communication,
                    ai_interest, data_analysis, creativity, problem_solving
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (user_id, *scores)
            )
            conn.commit()
            return cursor.lastrowid
        finally:
            conn.close()


def save_recommendation(user_id, career, match_percentage):
    """Saves a career recommendation linked to user."""
    db_type = get_db_type()
    conn = get_connection()

    if db_type == "mysql":
        cursor = conn.cursor()
        try:
            cursor.execute(
                """
                INSERT INTO recommendations (user_id, career, match_percentage)
                VALUES (%s, %s, %s)
                """,
                (user_id, career, match_percentage)
            )
            conn.commit()
            return cursor.lastrowid
        finally:
            cursor.close()
            conn.close()
    else:
        try:
            cursor = conn.execute(
                """
                INSERT INTO recommendations (user_id, career, match_percentage)
                VALUES (?, ?, ?)
                """,
                (user_id, career, match_percentage)
            )
            conn.commit()
            return cursor.lastrowid
        finally:
            conn.close()


def get_recommendations(user_id):
    """Retrieves all past recommendations for a student."""
    db_type = get_db_type()
    conn = get_connection()

    if db_type == "mysql":
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                """
                SELECT id, career, match_percentage, DATE_FORMAT(created_at, '%%Y-%%m-%%d %%H:%%i') as created_at
                FROM recommendations
                WHERE user_id = %s
                ORDER BY id DESC
                """,
                (user_id,)
            )
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()
    else:
        try:
            rows = conn.execute(
                """
                SELECT id, career, match_percentage, created_at
                FROM recommendations
                WHERE user_id = ?
                ORDER BY id DESC
                """,
                (user_id,)
            ).fetchall()
            return [dict(r) for r in rows]
        finally:
            conn.close()


def get_assessment_count(user_id):
    """Returns total count of assessments taken by student."""
    db_type = get_db_type()
    conn = get_connection()

    if db_type == "mysql":
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                "SELECT COUNT(*) as total FROM assessments WHERE user_id = %s",
                (user_id,)
            )
            res = cursor.fetchone()
            return res["total"] if res else 0
        finally:
            cursor.close()
            conn.close()
    else:
        try:
            row = conn.execute(
                "SELECT COUNT(*) as total FROM assessments WHERE user_id = ?",
                (user_id,)
            ).fetchone()
            return row["total"] if row else 0
        finally:
            conn.close()

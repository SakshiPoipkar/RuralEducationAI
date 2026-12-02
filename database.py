
import sqlite3
import hashlib
import secrets
import hmac

# Database file
DB_NAME = "rural_education.db"


# Create database and table
def create_database():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            salt TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Hash password
def hash_password(password, salt):

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt.encode(),
        100000
    )

    return password_hash.hex()


# Register student
def register_student(full_name, username, password):

    salt = secrets.token_hex(16)

    password_hash = hash_password(
        password,
        salt
    )

    try:

        conn = sqlite3.connect(DB_NAME)

        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO students
            (full_name, username, password_hash, salt)
            VALUES (?, ?, ?, ?)
        """, (
            full_name,
            username,
            password_hash,
            salt
        ))

        conn.commit()
        conn.close()

        return True

    except sqlite3.IntegrityError:

        return False


# Login student
def login_student(username, password):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        SELECT full_name, password_hash, salt
        FROM students
        WHERE username = ?
    """, (username,))

    student = cursor.fetchone()

    conn.close()

    if student:

        full_name = student[0]
        stored_hash = student[1]
        salt = student[2]

        entered_hash = hash_password(
            password,
            salt
        )

        if hmac.compare_digest(
            entered_hash,
            stored_hash
        ):

            return full_name

    return None

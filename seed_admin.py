import sqlite3
from database import get_connection

def create_admin():
    conn = get_connection()
    c = conn.cursor()

    c.execute("""
    INSERT OR IGNORE INTO users (username, password, role, kelas)
    VALUES (?, ?, ?, ?)
    """, ("admin", "admin123", "admin", None))

    conn.commit()
    conn.close()
    print("Admin berhasil dibuat")

if __name__ == "__main__":
    create_admin()

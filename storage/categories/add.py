from storage.scheme.connection import get_connection
import sqlite3

def add_category(user_id, category):
    cnn = get_connection()
    try:
        cursor = cnn.execute(
            """
            INSERT INTO categories(user_id, category)
            VALUES (?, ?)
            """,
            (user_id, category),
        )
        cnn.commit()
        return cursor.lastrowid
    except sqlite3.IntegrityError:
        return None
    finally:
        cnn.close()

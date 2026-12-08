from storage.scheme.connection import get_connection

def get_category(user_id, category_id):
    cnn = get_connection()
    try:
        cursor = cnn.execute(
            """
            SELECT * FROM categories
            WHERE id = ? AND user_id = ?
            """,
            (category_id, user_id),
        )
        return cursor.fetchone()
    finally:
        cnn.close()

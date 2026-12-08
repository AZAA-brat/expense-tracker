from storage.scheme.connection import get_connection

def get_one_category(user_id, category_id):
    cnn = get_connection()
    try:
        cursor = cnn.execute(
            """
            SELECT category FROM categories
            WHERE id = ? AND user_id = ?
            """,
            (category_id, user_id),
        )
        row = cursor.fetchone()
        if row is None:
            return None
        return row["category"]
    finally:
        cnn.close()
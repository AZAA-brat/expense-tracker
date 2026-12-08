from storage.scheme.connection import get_connection

def count_category_expenses(user_id, category_id):
    cnn = get_connection()
    try:
        cursor = cnn.execute(
            """
            SELECT COUNT(*) FROM expenses
            WHERE category_id = ? AND user_id = ?
            """,
            (category_id, user_id),
        )
        return cursor.fetchone()[0]
    finally:
        cnn.close()
from storage.scheme.connection import get_connection

def delete_category(user_id, category_id):
    cnn = get_connection()
    try:
        cursor = cnn.execute(
            """
            DELETE FROM categories 
            WHERE id = ? AND user_id = ?
            """,
            (category_id, user_id),
        )
        cnn.commit()
        return cursor.rowcount > 0
    finally:
        cnn.close()
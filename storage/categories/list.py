from storage.scheme.connection import get_connection

def list_categories(user_id):
    cnn = get_connection()
    try:
        cursor = cnn.execute(
            """
            SELECT * 
            FROM categories
            WHERE user_id = ?
            ORDER BY id
            """,
            (user_id,),
        )
        return cursor.fetchall()
    finally:
        cnn.close()

from storage.scheme.connection import get_connection

def add_expense(user_id, category_id, expense, rate, name):
    if rate > 0:
        usd = expense / rate
        usd_amount = round(usd, 6)
    else:
        raise ValueError ("rate is invalid")
    cnn = get_connection()
    try:
        cursor = cnn.execute(
            """
            INSERT INTO expenses(user_id, category_id, expense, usd_amount, rate, name)
            SELECT user_id, id, ?, ?, ?, ?
            FROM categories
            WHERE id = ? AND user_id = ?
            """,
            (expense, usd_amount, rate, name, category_id, user_id),
        )
        cnn.commit()
        return cursor.lastrowid if cursor.rowcount > 0 else None
    finally:
        cnn.close()

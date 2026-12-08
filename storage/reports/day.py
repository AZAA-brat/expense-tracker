from storage.scheme.connection import get_connection

def totals_by_day(user_id, start, end):
    cnn = get_connection()
    try:
        rows = cnn.execute(
            """
            SELECT
                date(created_at, '+5 hours') AS day,
                SUM(expense) AS total_expense,
                ROUND(SUM(usd_amount), 2) AS total_usd
            FROM expenses
            WHERE user_id = ? AND created_at >= ? AND created_at < ?
            GROUP BY date(created_at, '+5 hours')
            ORDER BY day
            """,
            (user_id, start, end),
        ).fetchall()
    finally:
        cnn.close()
    return rows
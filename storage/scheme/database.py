from storage.scheme.connection import get_connection

SCHEMA = """
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        telegram_id INTEGER NOT NULL UNIQUE,
        username TEXT,
        created_at TEXT NOT NULL DEFAULT (datetime('now'))
    );

    CREATE TABLE IF NOT EXISTS categories(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        category TEXT NOT NULL COLLATE NOCASE,
        created_at TEXT NOT NULL DEFAULT (datetime('now')),
        UNIQUE (user_id, category)
    );

    CREATE TABLE IF NOT EXISTS expenses(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        category_id INTEGER NOT NULL,
        expense REAL NOT NULL CHECK (expense > 0),
        usd_amount REAL NOT NULL CHECK (usd_amount > 0),
        rate REAL NOT NULL CHECK (rate > 0),
        name TEXT NOT NULL,
        created_at TEXT NOT NULL DEFAULT (datetime('now')),
        FOREIGN KEY (category_id) REFERENCES categories(id) ON DELETE CASCADE
    );

    CREATE INDEX IF NOT EXISTS idx_expenses_user_created_at ON expenses(user_id, created_at);
"""

def _migrate_to_per_user(cnn):
    columns = [row["name"] for row in cnn.execute("PRAGMA table_info(categories)")]
    if not columns or "user_id" in columns:
        return
    owner = cnn.execute("SELECT telegram_id FROM users ORDER BY id LIMIT 1").fetchone()
    has_data = cnn.execute(
        "SELECT EXISTS(SELECT 1 FROM categories) OR EXISTS(SELECT 1 FROM expenses)"
    ).fetchone()[0]
    if owner is None and has_data:
        raise RuntimeError("Cannot migrate: categories/expenses exist but no user to own them")
    owner_id = owner[0] if owner else 0
    cnn.execute("PRAGMA foreign_keys = OFF;")
    try:
        cnn.executescript(f"""
            BEGIN;
            CREATE TABLE categories_new(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                category TEXT NOT NULL COLLATE NOCASE,
                created_at TEXT NOT NULL DEFAULT (datetime('now')),
                UNIQUE (user_id, category)
            );
            INSERT INTO categories_new(id, user_id, category, created_at)
                SELECT id, {int(owner_id)}, category, created_at FROM categories;
            CREATE TABLE expenses_new(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                category_id INTEGER NOT NULL,
                expense REAL NOT NULL CHECK (expense > 0),
                usd_amount REAL NOT NULL CHECK (usd_amount > 0),
                rate REAL NOT NULL CHECK (rate > 0),
                name TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT (datetime('now')),
                FOREIGN KEY (category_id) REFERENCES categories(id) ON DELETE CASCADE
            );
            INSERT INTO expenses_new(id, user_id, category_id, expense, usd_amount, rate, name, created_at)
                SELECT id, {int(owner_id)}, category_id, expense, usd_amount, rate, name, created_at FROM expenses;
            DROP TABLE expenses;
            DROP TABLE categories;
            ALTER TABLE categories_new RENAME TO categories;
            ALTER TABLE expenses_new RENAME TO expenses;
            COMMIT;
        """)
        if cnn.execute("PRAGMA foreign_key_check").fetchall():
            raise RuntimeError("Foreign key check failed after migration")
    except Exception:
        if cnn.in_transaction:
            cnn.rollback()
        raise
    finally:
        cnn.execute("PRAGMA foreign_keys = ON;")


def init_db():
    cnn = get_connection()
    try:
        _migrate_to_per_user(cnn)
        cnn.executescript(SCHEMA)
        cnn.commit()
    finally:
        cnn.close()

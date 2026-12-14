import sqlite3

def get_connection():
    conn = sqlite3.connect("shop.db")
    conn.execute("CREATE TABLE IF NOT EXISTS products (id INTEGER PRIMARY KEY, name TEXT, price REAL)")
    cur = conn.execute("SELECT COUNT(*) FROM products")
    if cur.fetchone()[0] == 0:
        conn.executemany("INSERT INTO products (name, price) VALUES (?, ?)", [
            ("Laptop", 999.0),
            ("Mechanical Keyboard", 75.0),
            ("USB-C Hub", 35.0),
        ])
        conn.commit()
    return conn

import sqlite3

def create_tables():
    conn = sqlite3.connect("bookstore.db")
    cursor = conn.cursor()

    # Таблица книг
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author TEXT,
        genre TEXT,
        year INTEGER,
        price REAL
    )
    ''')

    # Таблица покупателей
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS customers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE
    )
    ''')

    # Таблица продаж
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS sales (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        book_id INTEGER,
        customer_id INTEGER,
        sale_date TEXT,
        FOREIGN KEY (book_id) REFERENCES books(id),
        FOREIGN KEY (customer_id) REFERENCES customers(id)
    )
    ''')

    conn.commit()
    conn.close()
    print("Таблицы успешно созданы.")

if __name__ == "__main__":
    create_tables()

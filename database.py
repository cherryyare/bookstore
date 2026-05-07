import sqlite3
from datetime import datetime

DB_NAME = "bookstore.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

# ---------- КНИГИ ----------
def add_book(title, author, genre, year, price):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO books (title, author, genre, year, price)
            VALUES (?, ?, ?, ?, ?)
        ''', (title, author, genre, year, price))
        print(f"Книга '{title}' добавлена.")

def get_all_books():
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, title, author, price FROM books")
        return cursor.fetchall()

def update_book(book_id, title, author, genre, year, price):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE books
            SET title = ?, author = ?, genre = ?, year = ?, price = ?
            WHERE id = ?
        ''', (title, author, genre, year, price, book_id))
        print(f"Книга ID {book_id} обновлена.")

def delete_book(book_id):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM books WHERE id = ?", (book_id,))
        print(f"Книга ID {book_id} удалена.")

def get_books_expensive(min_price):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT title, author, price FROM books WHERE price > ?", (min_price,))
        return cursor.fetchall()

# ---------- ПОКУПАТЕЛИ ----------
def add_customer(name, email):
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO customers (name, email) VALUES (?, ?)", (name, email))
            print(f"Покупатель {name} добавлен.")
    except sqlite3.IntegrityError:
        print("Ошибка: email уже существует.")

def get_all_customers():
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, email FROM customers")
        return cursor.fetchall()

# ---------- ПРОДАЖИ ----------
def add_sale(book_id, customer_id):
    sale_date = datetime.now().isoformat()
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO sales (book_id, customer_id, sale_date)
            VALUES (?, ?, ?)
        ''', (book_id, customer_id, sale_date))
        print(f"Продажа оформлена: книга ID {book_id} -> покупатель ID {customer_id}")

def get_sales_report():
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('''
            SELECT books.title, COUNT(sales.id) as sold_count
            FROM sales
            JOIN books ON sales.book_id = books.id
            GROUP BY books.id
            ORDER BY sold_count DESC
        ''')
        return cursor.fetchall()

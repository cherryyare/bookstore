from database import (
    add_book, get_all_books, update_book, delete_book, get_books_expensive,
    add_customer, get_all_customers,
    add_sale, get_sales_report
)

def show_books():
    books = get_all_books()
    if not books:
        print("Книг пока нет.")
    else:
        print("\nСписок книг:")
        for book in books:
            print(f"ID: {book[0]}, Название: {book[1]}, Автор: {book[2]}, Цена: {book[3]} ₽")
    print()

def show_customers():
    customers = get_all_customers()
    if not customers:
        print("Покупателей пока нет.")
    else:
        print("\nСписок покупателей:")
        for c in customers:
            print(f"ID: {c[0]}, Имя: {c[1]}, Email: {c[2]}")
    print()

def menu():
    while True:
        print("\n=== CRM Книжный магазин ===")
        print("1. Показать все книги")
        print("2. Добавить книгу")
        print("3. Обновить книгу")
        print("4. Удалить книгу")
        print("5. Найти книги дороже (руб)")
        print("6. Добавить покупателя")
        print("7. Показать покупателей")
        print("8. Оформить продажу")
        print("9. Отчёт по продажам")
        print("0. Выход")

        choice = input("Выберите действие: ")

        if choice == "1":
            show_books()

        elif choice == "2":
            title = input("Название: ")
            author = input("Автор: ")
            genre = input("Жанр: ")
            year = input("Год издания: ")
            price = float(input("Цена: "))
            add_book(title, author, genre, year, price)

        elif choice == "3":
            book_id = int(input("ID книги для обновления: "))
            title = input("Новое название: ")
            author = input("Новый автор: ")
            genre = input("Новый жанр: ")
            year = input("Новый год: ")
            price = float(input("Новая цена: "))
            update_book(book_id, title, author, genre, year, price)

        elif choice == "4":
            book_id = int(input("ID книги для удаления: "))
            delete_book(book_id)

        elif choice == "5":
            min_price = float(input("Минимальная цена: "))
            books = get_books_expensive(min_price)
            if books:
                for title, author, price in books:
                    print(f"{title} - {author} - {price} ₽")
            else:
                print("Нет книг дороже указанной цены.")

        elif choice == "6":
            name = input("Имя покупателя: ")
            email = input("Email: ")
            add_customer(name, email)

        elif choice == "7":
            show_customers()

        elif choice == "8":
            show_books()
            book_id = int(input("ID книги: "))
            show_customers()
            customer_id = int(input("ID покупателя: "))
            add_sale(book_id, customer_id)

        elif choice == "9":
            report = get_sales_report()
            if report:
                print("\nОтчёт по продажам:")
                for title, sold in report:
                    print(f"{title} — продано {sold} шт.")
            else:
                print("Продаж пока нет.")

        elif choice == "0":
            print("До свидания!")
            break
        else:
            print("Неверный ввод, попробуйте снова.")

if __name__ == "__main__":
    menu()

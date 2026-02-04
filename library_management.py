"""
Домашнее задание к лекции «Функции»
Система управления библиотекой
Автор: Шефер Э.А.
Дата: 04.02.2026
"""

# Исходные данные
books = [
    {'genre': 'поэзия', 'number': '978-5-1000-1234-7', 'title': 'Евгений Онегин', 'author': 'Александр Пушкин'},
    {'genre': 'фэнтези', 'number': '88006', 'title': 'Властелин колец', 'author': 'Джон Р. Р. Толкин'},
    {'genre': 'детектив', 'number': 'D-1122', 'title': 'Безмолвный свидетель', 'author': 'Агата Кристи'}
]

directories = {
    '1': ['978-5-1000-1234-7', '88006'],
    '2': ['D-1122'],
    '3': []
}


# ============================================================================
# ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ
# ============================================================================

def find_book_by_number(book_number, books_list):
    """
    Находит книгу по номеру.
    
    Args:
        book_number (str): Номер книги
        books_list (list): Список книг
        
    Returns:
        dict или None: Найденная книга или None
    """
    for book in books_list:
        if book['number'] == book_number:
            return book
    return None


def find_book_by_title(book_title, books_list):
    """
    Находит книгу по названию.
    
    Args:
        book_title (str): Название книги
        books_list (list): Список книг
        
    Returns:
        dict или None: Найденная книга или None
    """
    for book in books_list:
        if book['title'] == book_title:
            return book
    return None


def find_shelf_by_book_number(book_number, dirs):
    """
    Находит полку, на которой хранится книга.
    
    Args:
        book_number (str): Номер книги
        dirs (dict): Словарь полок
        
    Returns:
        str или None: Номер полки или None
    """
    for shelf, book_numbers in dirs.items():
        if book_number in book_numbers:
            return shelf
    return None


def get_shelf_list(dirs):
    """
    Возвращает отформатированный список полок.
    
    Args:
        dirs (dict): Словарь полок
        
    Returns:
        str: Строка с перечнем полок через запятую
    """
    return ', '.join(sorted(dirs.keys()))


def print_all_books(books_list, dirs):
    """
    Выводит полную информацию обо всех книгах.
    
    Args:
        books_list (list): Список книг
        dirs (dict): Словарь полок
    """
    for book in books_list:
        shelf = find_shelf_by_book_number(book['number'], dirs)
        print(f"№: {book['number']}, жанр: {book['genre']}, "
              f"название: {book['title']}, автор: {book['author']}, "
              f"полка хранения: {shelf}")


# ============================================================================
# КОМАНДЫ - ЗАДАНИЕ 1
# ============================================================================

def command_book_info(books_list):
    """
    Команда book_info: выводит название книги и автора по номеру.
    
    Args:
        books_list (list): Список книг
    """
    book_number = input("\nВведите номер книги:\n")
    book = find_book_by_number(book_number, books_list)
    
    if book:
        print(f"\nНазвание книги: {book['title']}")
        print(f"Автор: {book['author']}")
    else:
        print("\nКнига не найдена в базе")


def command_shelf(books_list, dirs):
    """
    Команда shelf: выводит номер полки, на которой хранится книга.
    
    Args:
        books_list (list): Список книг
        dirs (dict): Словарь полок
    """
    book_title = input("\nВведите название книги:\n")
    book = find_book_by_title(book_title, books_list)
    
    if book:
        shelf = find_shelf_by_book_number(book['number'], dirs)
        print(f"\nКнига хранится на полке: {shelf}")
    else:
        print("\nКнига не найдена в базе")


def command_all(books_list, dirs):
    """
    Команда all: выводит полную информацию по всем книгам.
    
    Args:
        books_list (list): Список книг
        dirs (dict): Словарь полок
    """
    print()
    print_all_books(books_list, dirs)


def command_add_shelf(dirs):
    """
    Команда add_shelf: добавляет новую полку.
    
    Args:
        dirs (dict): Словарь полок
    """
    shelf_number = input("\nВведите номер полки:\n")
    
    # Используем setdefault для добавления полки
    if shelf_number in dirs:
        print(f"\nТакая полка уже существует. Текущий перечень полок: {get_shelf_list(dirs)}.")
    else:
        dirs.setdefault(shelf_number, [])
        print(f"\nПолка добавлена. Текущий перечень полок: {get_shelf_list(dirs)}.")


def command_del_shelf(dirs):
    """
    Команда del_shelf: удаляет пустую полку.
    
    Args:
        dirs (dict): Словарь полок
    """
    shelf_number = input("\nВведите номер полки:\n")
    
    if shelf_number not in dirs:
        print(f"\nТакой полки не существует. Текущий перечень полок: {get_shelf_list(dirs)}.")
    elif dirs[shelf_number]:
        print(f"\nНа полке есть книги, удалите их перед удалением полки. "
              f"Текущий перечень полок: {get_shelf_list(dirs)}.")
    else:
        del dirs[shelf_number]
        print(f"\nПолка удалена. Текущий перечень полок: {get_shelf_list(dirs)}.")


# ============================================================================
# КОМАНДЫ - ЗАДАНИЕ 2 (НЕОБЯЗАТЕЛЬНОЕ)
# ============================================================================

def command_add_book(books_list, dirs):
    """
    Команда add_book: добавляет новую книгу в базу.
    
    Args:
        books_list (list): Список книг
        dirs (dict): Словарь полок
    """
    book_number = input("\nВведите номер книги:\n")
    genre = input("Введите жанр книги:\n")
    title = input("Введите название книги:\n")
    author = input("Введите автора книги:\n")
    shelf = input("Введите полку для хранения:\n")
    
    if shelf not in dirs:
        print(f"\nТакой полки не существует. Добавьте полку командой add_shelf.")
        print("Текущий список книг:")
        print_all_books(books_list, dirs)
    else:
        # Добавляем книгу в список
        new_book = {
            'genre': genre,
            'number': book_number,
            'title': title,
            'author': author
        }
        books_list.append(new_book)
        
        # Добавляем номер книги на полку
        dirs[shelf].append(book_number)
        
        print("\nКнига добавлена. Текущий список книг:")
        print_all_books(books_list, dirs)


def command_del_book(books_list, dirs):
    """
    Команда del_book: удаляет книгу из базы.
    
    Args:
        books_list (list): Список книг
        dirs (dict): Словарь полок
    """
    book_number = input("\nВведите номер книги:\n")
    book = find_book_by_number(book_number, books_list)
    
    if not book:
        print("\nКнига не найдена в базе.")
    else:
        # Удаляем книгу из списка
        books_list.remove(book)
        
        # Удаляем номер книги с полки
        shelf = find_shelf_by_book_number(book_number, dirs)
        if shelf:
            dirs[shelf].remove(book_number)
        
        print("\nКнига удалена.")
    
    print("Текущий список книг:")
    print_all_books(books_list, dirs)


def command_move(books_list, dirs):
    """
    Команда move: перемещает книгу с одной полки на другую.
    
    Args:
        books_list (list): Список книг
        dirs (dict): Словарь полок
    """
    book_number = input("\nВведите номер книги:\n")
    new_shelf = input("Введите номер полки:\n")
    
    book = find_book_by_number(book_number, books_list)
    
    if not book:
        print("\nКнига не найдена в базе.")
        print("Текущий список книг:")
        print_all_books(books_list, dirs)
        return
    
    if new_shelf not in dirs:
        print(f"\nТакой полки не существует. Текущий перечень полок: {get_shelf_list(dirs)}.")
        return
    
    # Находим текущую полку
    current_shelf = find_shelf_by_book_number(book_number, dirs)
    
    # Удаляем книгу с текущей полки
    if current_shelf:
        dirs[current_shelf].remove(book_number)
    
    # Добавляем книгу на новую полку
    dirs[new_shelf].append(book_number)
    
    print("\nКнига перемещена.")
    print("Текущий список документов:")
    print_all_books(books_list, dirs)


# ============================================================================
# ГЛАВНАЯ ФУНКЦИЯ
# ============================================================================

def main():
    """
    Главная функция программы. Обрабатывает пользовательские команды в цикле.
    """
    print("=" * 80)
    print("СИСТЕМА УПРАВЛЕНИЯ БИБЛИОТЕКОЙ")
    print("=" * 80)
    print("\nДоступные команды:")
    print("  book_info - информация о книге по номеру")
    print("  shelf     - найти полку с книгой по названию")
    print("  all       - показать все книги")
    print("  add_shelf - добавить новую полку")
    print("  del_shelf - удалить пустую полку")
    print("  add_book  - добавить новую книгу")
    print("  del_book  - удалить книгу")
    print("  move      - переместить книгу на другую полку")
    print("  q         - выход из программы")
    print("=" * 80)
    
    while True:
        command = input("\nВведите команду:\n").strip().lower()
        
        match command:
            case "book_info":
                command_book_info(books)
            
            case "shelf":
                command_shelf(books, directories)
            
            case "all":
                command_all(books, directories)
            
            case "add_shelf":
                command_add_shelf(directories)
            
            case "del_shelf":
                command_del_shelf(directories)
            
            case "add_book":
                command_add_book(books, directories)
            
            case "del_book":
                command_del_book(books, directories)
            
            case "move":
                command_move(books, directories)
            
            case "q":
                print("\nЗавершение работы программы. До свидания!")
                break
            
            case _:
                print("\nНеизвестная команда. Попробуйте еще раз.")


# ============================================================================
# ЗАПУСК ПРОГРАММЫ
# ============================================================================

if __name__ == "__main__":
    main()

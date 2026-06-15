import unittest
import sys
import io

from contacts import (
    add_contact,
    list_contacts,
    search_contact,
    edit_contact,
    delete_contact
)
from storage import load_contacts, save_contacts

MENU = """
╔══════════════════════════════╗
║     МЕНЕДЖЕР КОНТАКТІВ       ║
╠══════════════════════════════╣
║  1. Додати контакт           ║
║  2. Переглянути всі          ║
║  3. Переглянути (за ім'ям)   ║
║  4. Пошук за ім'ям           ║
║  5. Редагувати контакт       ║
║  6. Видалити контакт         ║
║  7. Запустити автотести      ║
║  0. Вийти                    ║
╚══════════════════════════════╝
"""

def run_tests():
    """Запускає автотести прямо з меню програми."""
    print("\n--- Запуск автотестів ---")
    # Завантажуємо тести з файлу
    loader = unittest.TestLoader()
    try:
        suite = loader.discover(start_dir=".", pattern="test_contacts.py")
    except Exception as e:
        print(f"[!] Не вдалося знайти тести: {e}")
        return

    # Запускаємо і виводимо результат
    runner = unittest.TextTestRunner(verbosity=2, stream=sys.stdout)
    result = runner.run(suite)

    # Підсумок
    total = result.testsRun
    failed = len(result.failures) + len(result.errors)
    passed = total - failed
    print(f"\n{'='*40}")
    print(f"  Всього тестів : {total}")
    print(f"  Пройдено      : {passed} ✓")
    print(f"  Провалено     : {failed} {'✗' if failed else '✓'}")
    print(f"{'='*40}")

def main():
    contacts = load_contacts()
    print("[✓] Дані завантажено.")

    while True:
        print(MENU)
        choice = input("Оберіть дію: ").strip()

        if choice == "1":
            contacts = add_contact(contacts)
            save_contacts(contacts)

        elif choice == "2":
            list_contacts(contacts, sorted_by_name=False)

        elif choice == "3":
            list_contacts(contacts, sorted_by_name=True)

        elif choice == "4":
            search_contact(contacts)

        elif choice == "5":
            contacts = edit_contact(contacts)
            save_contacts(contacts)

        elif choice == "6":
            contacts = delete_contact(contacts)
            save_contacts(contacts)

        elif choice == "7":
            run_tests()

        elif choice == "0":
            print("До побачення!")
            break

        else:
            print("[!] Невідома команда. Введіть число від 0 до 7.")

if __name__ == "__main__":
    main()
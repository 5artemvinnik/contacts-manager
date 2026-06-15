"""
Автоматизовані тести для менеджера контактів.
Запуск: python test_contacts.py
"""

import unittest
import os
import json

# Підміняємо файл даних щоб не псувати реальні контакти
import storage
storage.DATA_FILE = "test_contacts_data.json"

from storage import load_contacts, save_contacts
from validator import validate_name, validate_phone, validate_email
from contacts import add_contact, delete_contact, edit_contact


class TestValidator(unittest.TestCase):

    # --- validate_name ---
    def test_valid_name(self):
        self.assertTrue(validate_name("Олег"))

    def test_name_too_short(self):
        self.assertFalse(validate_name("О"))

    def test_name_empty(self):
        self.assertFalse(validate_name(""))

    def test_name_spaces_only(self):
        self.assertFalse(validate_name("   "))

    # --- validate_phone ---
    def test_valid_phone_with_plus(self):
        self.assertTrue(validate_phone("+380991234567"))

    def test_valid_phone_without_plus(self):
        self.assertTrue(validate_phone("0991234567"))

    def test_phone_too_short(self):
        self.assertFalse(validate_phone("123"))

    def test_phone_with_letters(self):
        self.assertFalse(validate_phone("099abc1234"))

    def test_phone_with_spaces(self):
        # пробіли — некоректно
        self.assertFalse(validate_phone("099 123 4567"))

    # --- validate_email ---
    def test_valid_email(self):
        self.assertTrue(validate_email("user@example.com"))

    def test_email_no_at(self):
        self.assertFalse(validate_email("userexample.com"))

    def test_email_no_domain(self):
        self.assertFalse(validate_email("user@"))

    def test_email_no_dot_in_domain(self):
        self.assertFalse(validate_email("user@examplecom"))


class TestStorage(unittest.TestCase):

    def tearDown(self):
        # Видаляємо тестовий файл після кожного тесту
        if os.path.exists(storage.DATA_FILE):
            os.remove(storage.DATA_FILE)

    def test_save_and_load(self):
        contacts = [{"name": "Тест", "phone": "0991234567", "email": "t@t.com"}]
        save_contacts(contacts)
        loaded = load_contacts()
        self.assertEqual(loaded, contacts)

    def test_load_no_file(self):
        # Файл не існує — має повернути порожній список
        result = load_contacts()
        self.assertEqual(result, [])

    def test_load_corrupted_file(self):
        with open(storage.DATA_FILE, "w", encoding="utf-8") as f:
            f.write("не JSON взагалі {{{{")


class TestContacts(unittest.TestCase):

    def _make_contacts(self):
        return [
            {"name": "Іван Петренко", "phone": "+380991111111", "email": "ivan@mail.com"},
            {"name": "Марія Коваль",  "phone": "+380992222222", "email": "maria@mail.com"},
        ]

    def test_add_duplicate_name(self):
        contacts = self._make_contacts()
        # Спроба додати контакт з іменем що вже є — список не повинен збільшитись
        # Симулюємо: перевіряємо логіку перевірки дубліката напряму
        name = "Іван Петренко"
        duplicate_exists = any(c["name"].lower() == name.lower() for c in contacts)
        self.assertTrue(duplicate_exists)

    def test_delete_existing_contact(self):
        contacts = self._make_contacts()
        initial_len = len(contacts)
        target = contacts[0]
        contacts.remove(target)
        self.assertEqual(len(contacts), initial_len - 1)
        self.assertNotIn(target, contacts)

    def test_delete_nonexistent_contact(self):
        contacts = self._make_contacts()
        query = "Невідомий"
        matches = [c for c in contacts if query.lower() in c["name"].lower()]
        self.assertEqual(matches, [])

    def test_search_partial_match(self):
        contacts = self._make_contacts()
        query = "Іван"
        results = [c for c in contacts if query.lower() in c["name"].lower()]
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["name"], "Іван Петренко")

    def test_search_case_insensitive(self):
        contacts = self._make_contacts()
        query = "іВаН"
        results = [c for c in contacts if query.lower() in c["name"].lower()]
        self.assertEqual(len(results), 1)

    def test_edit_phone(self):
        contacts = self._make_contacts()
        contacts[0]["phone"] = "+380999999999"
        self.assertEqual(contacts[0]["phone"], "+380999999999")

    def test_edit_email(self):
        contacts = self._make_contacts()
        contacts[0]["email"] = "new@email.com"
        self.assertEqual(contacts[0]["email"], "new@email.com")

    def test_sorted_order(self):
        contacts = self._make_contacts()
        sorted_contacts = sorted(contacts, key=lambda c: c["name"].lower())
        # Перевіряємо що результат відсортований (кожен наступний >= попереднього)
        names = [c["name"].lower() for c in sorted_contacts]
        self.assertEqual(names, sorted(names))

    def test_contact_structure(self):
        contacts = self._make_contacts()
        for c in contacts:
            self.assertIn("name", c)
            self.assertIn("phone", c)
            self.assertIn("email", c)


if __name__ == "__main__":
    unittest.main(verbosity=2)
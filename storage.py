import json
import os

DATA_FILE = "contacts.json"

def load_contacts() -> list:
    """Завантажує контакти з JSON-файлу. Якщо файл не існує — повертає порожній список."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list):
                return data
            return []
    except (json.JSONDecodeError, IOError):
        print("[!] Помилка читання файлу даних. Починаємо з порожнього списку.")
        return []

def save_contacts(contacts: list) -> None:
    """Зберігає контакти у JSON-файл."""
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(contacts, f, ensure_ascii=False, indent=2)
    except IOError as e:
        print(f"[!] Помилка збереження даних: {e}")
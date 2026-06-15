from validator import validate_name, validate_phone, validate_email

def add_contact(contacts: list) -> list:
    """Додає новий контакт до списку."""
    print("\n--- Додавання контакту ---")

    while True:
        name = input("Ім'я: ").strip()
        if validate_name(name):
            break
        print("[!] Ім'я має містити щонайменше 2 символи.")

    # Перевірка на дублікат
    if any(c["name"].lower() == name.lower() for c in contacts):
        print(f"[!] Контакт з ім'ям '{name}' вже існує.")
        return contacts

    while True:
        phone = input("Телефон (наприклад +380991234567): ").strip()
        if validate_phone(phone):
            break
        print("[!] Некоректний номер телефону. Тільки цифри, можна з +, від 7 до 15 знаків.")

    while True:
        email = input("Email: ").strip()
        if validate_email(email):
            break
        print("[!] Некоректний email.")

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }
    contacts.append(contact)
    print(f"[✓] Контакт '{name}' додано.")
    return contacts


def list_contacts(contacts: list, sorted_by_name: bool = False) -> None:
    """Виводить усі контакти. За бажанням — відсортованих за ім'ям."""
    if not contacts:
        print("\n[i] Список контактів порожній.")
        return

    display = sorted(contacts, key=lambda c: c["name"].lower()) if sorted_by_name else contacts

    print(f"\n--- Усі контакти {'(відсортовано)' if sorted_by_name else ''} ---")
    for i, c in enumerate(display, 1):
        print(f"{i:>3}. {c['name']:<25} {c['phone']:<18} {c['email']}")
    print(f"     Всього: {len(contacts)}")


def search_contact(contacts: list) -> None:
    """Пошук контакту за ім'ям (часткове співпадіння, без урахування регістру)."""
    print("\n--- Пошук контакту ---")
    query = input("Введіть ім'я (або частину): ").strip()
    if not query:
        print("[!] Пошуковий запит не може бути порожнім.")
        return

    results = [c for c in contacts if query.lower() in c["name"].lower()]
    if not results:
        print(f"[i] Контактів з ім'ям '{query}' не знайдено.")
        return

    print(f"Знайдено {len(results)} контакт(ів):")
    for c in results:
        print(f"  Ім'я:    {c['name']}")
        print(f"  Телефон: {c['phone']}")
        print(f"  Email:   {c['email']}")
        print()


def edit_contact(contacts: list) -> list:
    """Редагування телефону та/або email контакту за ім'ям."""
    print("\n--- Редагування контакту ---")
    query = input("Введіть ім'я контакту для редагування: ").strip()
    if not query:
        print("[!] Ім'я не може бути порожнім.")
        return contacts

    matches = [c for c in contacts if query.lower() in c["name"].lower()]
    if not matches:
        print(f"[i] Контакт '{query}' не знайдено.")
        return contacts

    # Якщо знайдено кілька — дати вибір
    if len(matches) > 1:
        print("Знайдено кілька контактів:")
        for i, c in enumerate(matches, 1):
            print(f"  {i}. {c['name']}")
        while True:
            choice = input("Введіть номер: ").strip()
            if choice.isdigit() and 1 <= int(choice) <= len(matches):
                target = matches[int(choice) - 1]
                break
            print("[!] Некоректний вибір.")
    else:
        target = matches[0]

    print(f"\nРедагуємо: {target['name']}")
    print(f"  Поточний телефон: {target['phone']}")
    print(f"  Поточний email:   {target['email']}")

    # Редагування телефону
    new_phone = input("Новий телефон (Enter — залишити без змін): ").strip()
    if new_phone:
        if validate_phone(new_phone):
            target["phone"] = new_phone
            print("[✓] Телефон оновлено.")
        else:
            print("[!] Некоректний телефон. Телефон не змінено.")

    # Редагування email
    new_email = input("Новий email (Enter — залишити без змін): ").strip()
    if new_email:
        if validate_email(new_email):
            target["email"] = new_email
            print("[✓] Email оновлено.")
        else:
            print("[!] Некоректний email. Email не змінено.")

    return contacts


def delete_contact(contacts: list) -> list:
    """Видалення контакту за ім'ям."""
    print("\n--- Видалення контакту ---")
    query = input("Введіть ім'я контакту для видалення: ").strip()
    if not query:
        print("[!] Ім'я не може бути порожнім.")
        return contacts

    matches = [c for c in contacts if query.lower() in c["name"].lower()]
    if not matches:
        print(f"[i] Контакт '{query}' не знайдено.")
        return contacts

    if len(matches) > 1:
        print("Знайдено кілька контактів:")
        for i, c in enumerate(matches, 1):
            print(f"  {i}. {c['name']}")
        while True:
            choice = input("Введіть номер: ").strip()
            if choice.isdigit() and 1 <= int(choice) <= len(matches):
                target = matches[int(choice) - 1]
                break
            print("[!] Некоректний вибір.")
    else:
        target = matches[0]

    confirm = input(f"Видалити '{target['name']}'? (так/ні): ").strip().lower()
    if confirm in ("так", "т", "yes", "y"):
        contacts.remove(target)
        print(f"[✓] Контакт '{target['name']}' видалено.")
    else:
        print("[i] Видалення скасовано.")

    return contacts
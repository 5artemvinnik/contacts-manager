import re

def validate_phone(phone: str) -> bool:
    """
    Телефон: від 7 до 15 цифр, може починатись з +
    Приклади: +380991234567, 0991234567
    """
    pattern = r"^\+?\d{7,15}$"
    return bool(re.match(pattern, phone.strip()))

def validate_email(email: str) -> bool:
    """
    Базова перевірка email
    """
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w{2,}$"
    return bool(re.match(pattern, email.strip()))

def validate_name(name: str) -> bool:
    """
    Ім'я: не порожнє, не коротше 2 символів
    """
    return len(name.strip()) >= 2
import re
from datetime import datetime

def normalize_phone(phone: str) -> str:
    # Видаляємо пробіли, дужки та дефіси для уніфікації формату
    cleaned = re.sub(r"[()\s\-]", "", phone)
    return cleaned

def is_valid_args_count(args, expected_count):
    return len(args) == expected_count

def parse_input(user_input):
    # Розділяє введення користувача на команду та аргументи.#
    # Якщо пуста строка, кидае ValueError
    parts = user_input.split()
    if not parts:
        raise ValueError()
    cmd, *args = parts
    return cmd.strip().lower(), *args

def parse_birthday_date(date):
    return datetime.strptime(date, "%d.%m.%Y").date()
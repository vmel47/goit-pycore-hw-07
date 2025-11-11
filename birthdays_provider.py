from datetime import datetime, date, timedelta

def get_upcoming_birthdays(address_book) -> list[dict]:
    """
    Повертає список користувачів, у яких день народження
    відбудеться протягом наступних 7 днів (включно з сьогоднішнім).
    Якщо дата припадає на вихідний — переносить привітання на понеділок.
    """
    users_data = address_book.data
    today_date = datetime.today().date()                 # поточна дата
    target_date = today_date + timedelta(days=6)         # межа 7 днів наперед
    result_dates = []                                    # майбутні привітання

    for name, record in users_data.items():
        if record.birthday is None:
            continue

        birthday_date = record.birthday.value
        birthday_this_year = __safe_replace_year(birthday_date, today_date.year)

        # якщо день нар. вже минув — переносимо на наступний рік
        if birthday_this_year < today_date:
            birthday_this_year = __safe_replace_year(birthday_date, today_date.year + 1)

        # якщо не входить у діапазон 7 днів — пропускаємо
        if birthday_this_year > target_date:
            continue

        congratulation_date = birthday_this_year
        congratulation_date += timedelta(days=__get_birthday_shift(congratulation_date.weekday()))

        # додаємо користувача до списку результатів
        result_dates.append({
            "name": name, 
            "congratulation_date": congratulation_date.strftime("%d.%m.%Y")
        })
        
    return result_dates

# безпечна заміна року (29.02 → 28.02)
def __safe_replace_year(d: date, y: int) -> date:
    try:
        return d.replace(year=y)
    except ValueError:
        return date(y, 2, 28)
        
# визначаємо зсув для вихідних (Сб→+2, Нд→+1)
def __get_birthday_shift(weekday: int) -> int:
    return 7 - weekday if weekday >= 5 else 0
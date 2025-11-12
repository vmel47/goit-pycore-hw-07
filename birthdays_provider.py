from datetime import datetime, date, timedelta


def get_upcoming_birthdays(address_book) -> list[dict]:
    users_data = address_book.data
    today_date = datetime.today().date()
    target_date = today_date + timedelta(days=6)
    result_dates = []

    for name, record in users_data.items():
        if record.birthday is None:
            continue

        birthday_date = record.birthday.value
        birthday_this_year = __safe_replace_year(
            birthday_date, today_date.year
        )

        if birthday_this_year < today_date:
            birthday_this_year = __safe_replace_year(
                birthday_date, today_date.year + 1
            )

        if birthday_this_year > target_date:
            continue

        congratulation_date = birthday_this_year
        congratulation_date += timedelta(
            days=__get_birthday_shift(congratulation_date.weekday())
        )

        date_str = congratulation_date.strftime("%d.%m.%Y")
        result_dates.append({"name": name, "congratulation_date": date_str})

    return result_dates


def __safe_replace_year(d: date, y: int) -> date:
    """Replace year, handling 29th Feb by falling back to 28th Feb."""
    try:
        return d.replace(year=y)
    except ValueError:
        return date(y, 2, 28)


def __get_birthday_shift(weekday: int) -> int:
    """Return days to add when birthday falls on weekend (Sat/Sun)."""
    return 7 - weekday if weekday >= 5 else 0